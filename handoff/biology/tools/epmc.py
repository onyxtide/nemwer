"""Search Europe PMC: python3 -I epmc.py "query" [n] [abs]"""
import json, sys, urllib.parse, subprocess
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 5; show = len(sys.argv) > 3
url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({"query": q, "resultType": "core", "format": "json", "pageSize": n})
out = subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0", "--max-time", "60", url], capture_output=True, text=True).stdout
d = json.loads(out)
print("hits", d.get("hitCount"))
for r in d["resultList"]["result"]:
    j = (r.get("journalInfo") or {})
    print("-", r.get("title"), "|", (r.get("authorString") or "")[:80], "|", (j.get("journal") or {}).get("title"), j.get("volume"), j.get("issue"), r.get("pageInfo"), r.get("pubYear"), "| doi", r.get("doi"), "|", r.get("pmcid"), "| OA", r.get("isOpenAccess"), "| lic", r.get("license"), "| cited", r.get("citedByCount"))
    if show: print("   ABS:", (r.get("abstractText") or "")[:2500])
