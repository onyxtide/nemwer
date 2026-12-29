"""Fetch Crossref data for DOIs, a few at a time, with retries: python3 -I cr.py doi doi ..."""
import json, sys, time, urllib.request, urllib.parse, pathlib, concurrent.futures as cf
out = pathlib.Path(__file__).resolve().parents[3] / "build" / "biology" / "crossref"; out.mkdir(parents=True, exist_ok=True)
def get(doi):
    f = out / (doi.lower().replace("/", "_") + ".json")
    if f.exists(): return doi, "cached"
    for wait in (0, 3, 8, 15):
        time.sleep(wait)
        try:
            r = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi), headers={"User-Agent": "source-catalogue"})
            d = json.load(urllib.request.urlopen(r, timeout=40))["message"]; f.write_text(json.dumps(d)); return doi, "ok"
        except Exception as e: err = str(e)[:80]
    return doi, err
with cf.ThreadPoolExecutor(4) as ex:
    for doi, s in ex.map(get, sys.argv[1:]): 
        if s != "cached": print(doi, s)
