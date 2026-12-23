"""For records given by file name: what Crossref, Europe PMC and the article in PubMed Central say about the licence, and any notice of a retraction."""
import json, re, sys, time, urllib.request, urllib.parse
from pathlib import Path
R = Path(__file__).resolve().parents[2] / 'sources/records'
def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'nemwer-sources'}), timeout=40) as a: return a.read().decode('utf-8', 'replace')
        except Exception as e: last = e; time.sleep(2 * (i + 1))
    return f'ERROR {last}'
for name in sys.argv[1:]:
    rec = {}
    for line in (R / f'{name}.yaml').read_text().splitlines():
        k, v = line.split(': ', 1); rec[k] = json.loads(v)
    doi = rec['doi']
    c = get('https://api.crossref.org/works/' + urllib.parse.quote(doi))
    try: m = json.loads(c)['message']; lic = sorted({(l['URL'], l['content-version']) for l in m.get('license', [])}); upd = [u.get('type') for u in m.get('update-to', [])] + [f"updated-by {u.get('type')}" for u in m.get('updated-by', [])]; au = [f"{a.get('given', '')} {a.get('family', a.get('name', ''))}" for a in m.get('author', [])]
    except Exception as e: lic, upd, au = c[:80], [], []
    e = get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=' + urllib.parse.quote(f'DOI:"{doi}"'))
    try: h = json.loads(e)['resultList']['result'][0]
    except Exception: h = {}
    pmc = h.get('pmcid'); text = ''
    if pmc:
        x = get(f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc[3:]}&retmode=xml')
        w = re.search(r'<license.*?</license>', x, re.S); text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', w.group(0)))[:170] + ' | ' + ' '.join(sorted(set(re.findall(r'creativecommons\.org/[a-z]+/[a-z-]+/[0-9.]+', w.group(0))))) if w else 'no licence element'
    print(f"{name}\n  record {rec['licence']} | {rec['title'][:70]} | {rec['year']}\n  crossref {lic} notices {upd}\n  authors {au[:4]} ({len(au)})\n  epmc {h.get('license')} {pmc} {h.get('pubTypeList', {}).get('pubType')}\n  pmc text {text}")
