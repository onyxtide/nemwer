import sys,re,glob
C={};order=[];units=[];L=[];P=[];alias={}
for f in sorted(glob.glob(sys.argv[1]+'/[1-4]-*.txt')):
    for n,l in enumerate(open(f),1):
        l=l.rstrip('\n')
        if not l: continue
        p=re.split(r'\s*\|\s*',l[2:]); k=l[0]
        if k=='U': u=p[0]; units.append(dict(id=u,level=p[2],keys={'U'},c=[],l=[]))
        else: units[-1]['keys'].add(k)
        if k=='C':
            d=dict(id=p[0],unit=u,sum=p[2],n=[],a=[])
            for x in p[3:]:
                m=re.match(r'([nras]): (.*)',x)
                if not m: P.append(f'{f}:{n} field {x[:40]}'); continue
                if m[1] in 'na': d[m[1]]=[y.strip() for y in m[2].split(',')]
            if d['id'] in C: P.append('double id '+d['id'])
            C[d['id']]=d; units[-1]['c'].append(d['id'])
            for a in d['a']: alias.setdefault(a,[]).append(d['id'])
            if len(d['sum'].split())>40: P.append(f"{d['id']} summary {len(d['sum'].split())} words")
        if k=='L':
            if len(p)!=5: P.append(f'{f}:{n} lesson has {len(p)} fields: {l[:60]}'); continue
            sh=p[2].strip() or p[1]
            if len(sh)>28: P.append(f'{p[0]} short name {len(sh)} characters')
            units[-1]['l'].append((p[0],[y.strip() for y in p[3].split(',')])); 
taught={}
pos=0
for u in units:
    if u['keys']!=set('UQSATCLK'): P.append(f"{u['id']} lacks {set('UQSATCLK')-u['keys']}")
    if not 3<=len(u['c'])<=8: P.append(f"{u['id']} has {len(u['c'])} concepts")
    if not 2<=len(u['l'])<=6: P.append(f"{u['id']} has {len(u['l'])} lessons")
    for i,t in u['l']:
        pos+=1
        if not 1<=len(t)<=3: P.append(f'{i} teaches {len(t)}')
        for j,x in enumerate(t):
            if x not in C: P.append(f'{i} teaches unknown {x}')
            if x in taught: P.append(f'{x} taught twice')
            taught[x]=(pos,j)
for c,d in C.items():
    if c not in taught: P.append(f'{c} not taught'); continue
    for n in d['n']:
        if '/' in n: continue
        if n not in C: P.append(f'{c} needs unknown {n}')
        elif taught.get(n,(999,0))>=taught[c]: P.append(f'{c} needs {n}, which is taught later')
for a,v in alias.items():
    if len(v)>1 or a in C: P.append(f'alias {a} clashes: {v}')
print(len(units),'units',len(C),'concepts',sum(len(u['l']) for u in units),'lessons'); print('\n'.join(P) or 'no structural problem')
