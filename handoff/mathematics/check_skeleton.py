import re, sys, collections
L={'F':0,'C':1,'A':2,'E':3}
units=[];cur=None;con={};names={}
order={}
for ln,line in enumerate(open('skeleton.txt'),1):
    line=line.strip()
    if not line or line.startswith('#'): continue
    if line.startswith('=='):
        cur=line[2:].strip(); units.append((cur,[])); continue
    parts=line.split('|')
    if len(parts)!=4: print('BAD',ln,line); continue
    i,lv,al,ne=[p.strip() for p in parts]
    al=[a.strip() for a in al.split(',') if a.strip()]
    ne=[a.strip() for a in ne.split(',') if a.strip()]
    for n in [i]+al:
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',n): print('BADID',ln,n)
        if n in names: print('DUP',ln,n,'also',names[n])
        names[n]=i
    con[i]=(lv,al,ne,cur); order[i]=len(order); units[-1][1].append(i)
for i,(lv,al,ne,u) in con.items():
    for n in ne:
        t=names.get(n)
        if not t: print('UNKNOWN',i,n); continue
        if n!=t: print('ALIASNEED',i,n,t)
        if L[con[t][0]]>L[lv]: print('LEVEL',i,lv,'needs',t,con[t][0])
        if con[t][3]!=u and order[t]>order[i]: print('ORDER',i,'needs',t,con[t][3])
        if con[t][3]==u and order[t]>order[i]: print('inner order',i,'needs',t)
        # redundancy: direct need implied by another need
def anc(i,seen=None):
    s=set()
    st=list(con[i][2])
    while st:
        x=names[st.pop()]
        if x in s: continue
        s.add(x); st+=con[x][2]
    return s
red=0
for i,(lv,al,ne,u) in con.items():
    for n in ne:
        for m in ne:
            if m!=n and names[n] in anc(names[m]):
                red+=1
                if '-v' in sys.argv: print('REDUNDANT',i,':',n,'already through',m)
                break
print('units',len(units),'concepts',len(con),'aliases',len(names)-len(con),'redundant',red)
print(collections.Counter(v[0] for v in con.values()))
for u,cs in units:
    if not 3<=len(cs)<=8: print('SIZE',u,len(cs))
