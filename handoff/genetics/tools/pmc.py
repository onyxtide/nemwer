"""Fetch PMC articles as plain text: python3 -I pmc.py <outdir> PMC123 PMC456 ..."""
import html, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
def curl(url):
    r = subprocess.run(["curl","-sL","-m","60","--compressed","-w","\n%{http_code}",url],capture_output=True)
    t = r.stdout.decode("utf8","replace"); body, code = t.rsplit("\n",1); return code, body
def strip(b):
    b = re.sub(r'<(script|style|nav|footer|header)\b[^>]*>.*?</\1>', ' ', b, flags=re.S)
    b = re.sub(r'</?(p|div|h\d|li|tr|br|table|figure|figcaption|section|title|sec|caption|ref|article-title|abstract)\b[^>]*>', '\n', b)
    b = re.sub(r'<[^>]+>', '', b); b = html.unescape(b)
    b = re.sub(r'[ \t\xa0]+', ' ', b); return re.sub(r'\n\s*\n+', '\n', b).strip()
def one(i):
    i = i if i.startswith("PMC") else "PMC"+i
    path = os.path.join(out, i+".txt")
    if os.path.exists(path) and os.path.getsize(path) > 3000: return i, "have", os.path.getsize(path)
    code, body = curl(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={i[3:]}&rettype=xml")
    txt = strip(body)
    how = "efetch"
    if code != "200" or "<body" not in body:
        time.sleep(1); code, body = curl(f"https://pmc.ncbi.nlm.nih.gov/articles/{i}/"); t2 = strip(body); how = "html"
        if len(t2) > len(txt): txt = t2
    open(path,"w").write(f"{i} via {how}\n{txt}")
    return i, how+" "+code, len(txt)
with ThreadPoolExecutor(3) as p:
    for r in p.map(one, sys.argv[2:]): print(*r)
