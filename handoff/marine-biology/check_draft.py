"""Check a draft unit list (see the head of map-units-01-10.txt) against the word limits and the source records."""
import re,sys,pathlib
t=pathlib.Path(sys.argv[1]).read_text().splitlines(); recs={p.stem for p in pathlib.Path('sources/records').glob('*.yaml')}
ids={};lv={};used=set();n=lambda s:len(s.split());R={'foundations':0,'core':1,'advanced':2,'expert':3};taught=[];cur=None
for i,l in enumerate(t):
    if not l.strip() or l[0] in ' #': continue
    k,b=l[0],l[2:]; f=[x.strip() for x in b.split('|')]
    if k=='U': cur=f[0]; assert len(f)==3,l
    if k=='U' and (n(f[1])>8 or n(f[2])>25): print('long',l)
    if k=='S' and n(b)>40: print('S',cur,n(b))
    if k=='T' and n(b)>40: print('T',cur,n(b))
    if k=='A':
        used.add(f[2]); 
        if f[2] not in recs: print('no record',cur,f[2])
    if k=='C':
        if len(f)!=7: print('fields',l); continue
        s=t[i+1].strip(); ids[f[0]]=cur; lv[f[0]]=R[f[1]]
        if n(s)>25: print('C',f[0],n(s))
        for r in f[6].split(','):
            r=r.strip(); used.add(r)
            if r not in recs: print('no record',f[0],r)
        for x in filter(None,[y.strip() for y in f[3].split(',')]):
            if '/' in x: continue
            if x not in ids: print('need not earlier',f[0],x)
            elif lv[x]>lv[f[0]]: print('harder need',f[0],x)
    if k=='L':
        taught+= [x.strip() for x in f[3].split(',')]
        if len(f[2])>28: print('short',f[0],len(f[2]))
        if f[0] in ids: print('lesson id = concept id',f[0])
print(len(ids),'concepts; not taught once:',[x for x in ids if taught.count(x)!=1],[x for x in taught if x not in ids]); print('records used',len(used))
