import json, pathlib
for f in sorted((pathlib.Path(__file__).resolve().parents[3] / "build" / "biology" / "crossref").glob("*.json")):
    d = json.loads(f.read_text()); a = d.get("author", [])
    y = ((d.get("published-print") or d.get("published") or {}).get("date-parts") or [[None]])[0][0]
    lic = sorted({l["URL"] + "|" + l.get("content-version", "") for l in d.get("license", [])})
    print(d["DOI"], "|", (d.get("title") or ["?"])[0][:90], "|", (a[0].get("family") if a else None), len(a), "|", (d.get("container-title") or ["?"])[0], d.get("volume"), d.get("issue"), d.get("page") or d.get("article-number"), y, "|", lic, "| upd", [u.get("type") for u in d.get("update-to", [])] + [u.get("type") for u in d.get("updated-by", [])])
