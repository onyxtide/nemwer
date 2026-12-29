"""Europe PMC helper.
  epmc.py find "query" [n]          -> hits: year, title, journal, DOI, PMCID, licence
  epmc.py text PMCxxxx OUTFILE      -> full text with section titles, figure legends and references cut
  epmc.py doi 10.xxx/yyy            -> the record of one paper
"""
import sys,json,re,subprocess,urllib.parse,os,html,time
B="https://www.ebi.ac.uk/europepmc/webservices/rest"
def get(u):
    for n in range(4):
        p=subprocess.run(["curl","-sL","-m","50",u],capture_output=True)
        if p.returncode==0 and p.stdout: return p.stdout.decode("utf-8","replace")
        time.sleep(1+n)
    return ""
def find(q,n=10):
    u=f"{B}/search?query={urllib.parse.quote(q)}&format=json&resultType=core&pageSize={n}"
    d=json.loads(get(u)); return d.get("hitCount"),d["resultList"]["result"]
def line(r):
    return f"{r.get('pubYear')} | {r.get('title','')[:150]} | {r.get('authorString','')[:60]} | {(r.get('journalInfo') or {}).get('journal',{}).get('title','')} | doi {r.get('doi')} | {r.get('pmcid')} pmid {r.get('pmid')} | OA {r.get('isOpenAccess')} | {r.get('license')} | cited {r.get('citedByCount')} | {','.join((r.get('pubTypeList') or {}).get('pubType',[]))[:60]}"
def clean(s):
    s=re.sub(r"<(ref-list|table-wrap-foot|script|style)\b.*?</\1>","",s,flags=re.S)
    s=re.sub(r"<title[^>]*>(.*?)</title>",lambda m:"\n\n## "+re.sub(r"<[^>]+>","",m.group(1))+"\n",s,flags=re.S)
    s=re.sub(r"<h[1-6][^>]*>(.*?)</h[1-6]>",lambda m:"\n\n## "+re.sub(r"<[^>]+>","",m.group(1))+"\n",s,flags=re.S)
    s=re.sub(r"<label[^>]*>(.*?)</label>",r"[\1] ",s,flags=re.S)
    s=re.sub(r"</(p|sec|caption|tr|list-item|li|div)>","\n",s); s=re.sub(r"</t[dh]>"," | ",s)
    s=re.sub(r"<[^>]+>","",s); s=html.unescape(s); s=re.sub(r"[ \t\u00a0]+"," ",s); return re.sub(r"\n\s*\n+","\n\n",s).strip()
def text(pmc):
    n=pmc.replace("PMC","")
    x=get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={n}")
    how="NCBI, open access XML"
    if "<body" in x and "<article" in x:
        lic=" ".join(re.findall(r"<license[^>]*>.*?</license>",x,re.S)); lic=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",lic))[:600]
        lic+=" "+" ".join(sorted(set(re.findall(r'creativecommons\.org/[a-z]+/[a-z\-]+/[0-9.]+',x))))
        t=re.search(r"<article-title[^>]*>(.*?)</article-title>",x,re.S); t=re.sub(r"<[^>]+>","",t.group(1)) if t else ""
        ab=re.search(r"<abstract.*?</abstract>",x,re.S); ab=clean(ab.group(0)) if ab else ""
        body=clean(re.search(r"<body.*</body>",x,re.S).group(0))
    else:
        h=get(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/"); how="PMC page (no open licence in the XML)"
        m=re.search(r'<section class="body main-article-body">(.*?)<section[^>]*class="ref-list"',h,re.S) or re.search(r'<section class="body main-article-body">(.*)</article>',h,re.S) or re.search(r"<article.*?</article>",h,re.S)
        if not m: return None
        t=re.search(r'<meta name="citation_title" content="([^"]*)"',h); t=html.unescape(t.group(1)) if t else ""
        lic=" ".join(sorted(set(re.findall(r'creativecommons\.org/[a-z]+/[a-z\-]+/[0-9.]+',h)))) or "none shown"; ab=""; body=clean(m.group(0))
    if len(body)<1500 and len(ab)<200: return None
    return f"SOURCE: https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/ ({how})\nTITLE: {t}\nLICENCE TEXT: {lic}\n\nABSTRACT\n{ab}\n\nBODY\n{body}\n"
if __name__=="__main__":
    c=sys.argv[1]
    if c=="find":
        n,rs=find(sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 10); print(n,"hits")
        for r in rs: print(line(r))
    elif c=="doi":
        for r in find("DOI:"+sys.argv[2],3)[1]: print(line(r)); print("   ",re.sub(r"<[^>]+>","",r.get("abstractText","") or "")[:1500])
    elif c=="text":
        t=text(sys.argv[2])
        if t is None: print("no open full text here"); sys.exit(1)
        os.makedirs(os.path.dirname(sys.argv[3]) or ".",exist_ok=True); open(sys.argv[3],"w").write(t); print(len(t),t[:400])
