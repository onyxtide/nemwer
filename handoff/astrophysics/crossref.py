"""Crossref data for many DOIs at once, with a generic client name, kept in crossref-cache.json beside it."""
import json, sys, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
STORE = Path(__file__).resolve().with_name("crossref-cache.json")
def get(doi):
    err = ""
    for wait in (0, 2, 5, 10):
        time.sleep(wait)
        try:
            r = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/"), headers={"User-Agent": "python-urllib/3"})
            with urllib.request.urlopen(r, timeout=30) as a:
                return doi, json.load(a)["message"]
        except Exception as e:
            err = str(e)
            if "404" in err: break
    return doi, {"error": err}
def load(dois):
    have = json.loads(STORE.read_text()) if STORE.exists() else {}
    todo = [d for d in dict.fromkeys(x.lower() for x in dois) if d not in have or "error" in have[d]]
    with ThreadPoolExecutor(6) as pool:
        for doi, data in pool.map(get, todo):
            have[doi] = data
    STORE.write_text(json.dumps(have))
    return have
if __name__ == "__main__":
    have = load(sys.argv[1:])
    for d in (x.lower() for x in sys.argv[1:]):
        m = have[d]
        if "error" in m:
            print(d, "ERROR", m["error"]); continue
        y = ((m.get("published-print") or m.get("published") or {}).get("date-parts") or [[None]])[0][0]
        au = [" ".join(filter(None, (a.get("given"), a.get("family")))) or a.get("name", "") for a in m.get("author", [])]
        lic = sorted({x["URL"] for x in m.get("license", [])})
        print(f"{d} | {(m.get('title') or [''])[0]} | {au[:12]} n={len(au)} | {(m.get('container-title') or [''])[0]} {m.get('volume')}({m.get('issue')}) {m.get('page') or m.get('article-number')} {y} | {lic}")
