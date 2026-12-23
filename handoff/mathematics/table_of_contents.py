import sys,os,re,subprocess,html
B=sys.argv[1]
for d in sorted(os.listdir(B)):
    p=os.path.join(B,d)
    if not os.path.isdir(p): continue
    lines=[]
    pdf=os.path.join(p,'b.pdf')
    if os.path.exists(pdf) and open(pdf,'rb').read(4)==b'%PDF':
        subprocess.run(['pdftotext','-layout',pdf,os.path.join(p,'full.txt')],stderr=subprocess.DEVNULL)
        t=open(os.path.join(p,'full.txt'),errors='replace').read()
        head='\f'.join(t.split('\f')[:32])
        for l in head.split('\n'):
            m=re.match(r'\s*((?:Chapter |Part )?[\dA-Z]{0,3}[\d.]*\s*.{3,90}?)[ .·]{3,}\s*(\d{1,4}|[ivxl]+)\s*$',l)
            if m: lines.append(re.sub(r'\s+',' ',m.group(1)).strip(' .'))
    for f in os.listdir(p):
        if f.endswith('.html'):
            s=open(os.path.join(p,f),errors='replace').read()
            if 'libretexts' in s[:20000].lower():
                for m in re.finditer(r'<a[^>]*href="[^"]*libretexts\.org/Bookshelves/[^"]*"[^>]*>(.*?)</a>',s,re.S):
                    x=html.unescape(re.sub(r'<[^>]+>','',m.group(1))); x=re.sub(r'\s+',' ',x).strip()
                    if 3<len(x)<120: lines.append(x)
            else:
                for m in re.finditer(r'<a[^>]*>(.*?)</a>',s,re.S):
                    x=html.unescape(re.sub(r'<[^>]+>',' ',m.group(1))); x=re.sub(r'\s+',' ',x).strip()
                    if 3<len(x)<120: lines.append(x)
    seen=[]; [seen.append(l) for l in lines if l not in seen]
    open(os.path.join(p,'toc.txt'),'w').write('\n'.join(seen)+'\n')
    print(len(seen),d)
