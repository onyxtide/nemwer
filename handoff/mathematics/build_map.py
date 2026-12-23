"""Joins skeleton.txt, text-*.txt, sources.txt (if there is one) and animals/ into curriculum/mathematics/. Run with --write."""
import glob, os, re, sys, collections, textwrap
import yaml
S=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(S,'..','..','curriculum','mathematics')
LV={'F':'foundations','C':'core','A':'advanced','E':'expert'}; RANK='FCAE'
units=[]; con={}; names={}
for line in open(f'{S}/skeleton.txt'):
    line=line.strip()
    if not line or line.startswith('#'): continue
    if line.startswith('=='): cur=line[2:].strip(); units.append((cur,[])); continue
    i,lv,al,ne=[p.strip() for p in line.split('|')]
    sp=lambda s:[a.strip() for a in s.split(',') if a.strip()]
    con[i]=dict(level=lv,aliases=sp(al),needs=sp(ne),unit=cur); units[-1][1].append(i)
    for n in [i]+sp(al): names[n]=i
def anc(i):
    s=set(); st=list(con[i]['needs'])
    while st:
        x=names[st.pop()]
        if x not in s: s.add(x); st+=con[x]['needs']
    return s
for i,c in con.items():   # only direct needs
    c['direct']=[n for n in c['needs'] if not any(m!=n and n in anc(m) for m in c['needs'])]
text={}
for f in sorted(glob.glob(f'{S}/text-*.txt')):
    for line in open(f):
        line=line.rstrip('\n')
        if not line: continue
        if line.startswith('=='): u=line[2:].strip(); text[u]=dict(c={},L=[]); continue
        p=line.split('|')
        if p[0] in 'TQS' and len(p)==2: text[u][p[0]]=p[1]
        elif p[0]=='C' and len(p)==3: text[u]['C']=p[1:]
        elif p[0]=='L' and len(p)==6: text[u]['L'].append(dict(id=p[1],title=p[2],short=p[3],goal=p[4],teaches=[x.strip() for x in p[5].split(',')]))
        elif p[0] in con and len(p)==4: text[u]['c'][p[0]]=dict(title=p[1],summary=p[2],related=[x.strip() for x in p[3].split(',') if x.strip()])
        else: print('BAD LINE',f,line[:90],len(p))
src={}
if os.path.exists(f'{S}/sources.txt'):
    for line in open(f'{S}/sources.txt'):
        if '|' in line:
            a,b=line.strip().split('|'); src[a.strip()]=[x.strip() for x in b.split(',') if x.strip()]
animals={}
for f in sorted(glob.glob(f'{S}/animals/batch-*.yaml'))+[f'{S}/animals/final.yaml']:
    if os.path.exists(f):
        for e in yaml.safe_load(open(f)) or []:
            if f.endswith('final.yaml') or e['unit'] not in animals: animals[e['unit']]=e
for t in text.values():   # related only where no need links the two already
    for i,c in t['c'].items(): c['related']=[r for r in c['related'] if not(r in con and (names[r] in {names[n] for n in con[i]['needs']} or i in {names[n] for n in con[r]['needs']}))]
w=lambda s:len(s.split())
def warn(*a): print('!',*a)
lessons=set(); ltitles=collections.Counter()
order={}
for u,cs in units:
    t=text.get(u)
    if not t: warn('no text',u); continue
    if list(t['c'])!=cs: warn('concepts differ',u,set(cs)^set(t['c']))
    if len(t['T'])>60 or w(t['T'])>8: warn('unit title',u)
    if w(t['Q'])>25: warn('question',u,w(t['Q']))
    if w(t['S'])>42: warn('unit summary',u,w(t['S']))
    if not 2<=len(t['L'])<=6: warn('lessons',u,len(t['L']))
    taught=[c for l in t['L'] for c in l['teaches']]
    if sorted(taught)!=sorted(cs): warn('taught',u,collections.Counter(taught)-collections.Counter(cs),set(cs)-set(taught))
    for i,c in t['c'].items():
        if w(c['summary'])>30: warn('summary long',i,w(c['summary']))
        if len(c['title'])>60 or w(c['title'])>8: warn('concept title',i,c['title'])
        for r in c['related']:
            if r not in con and '/' not in r: warn('related?',i,r)
        for s in re.split(r'(?<=[.?!:]) ',c['summary']):
            if w(s)>30: warn('long sentence',i,w(s))
    for l in t['L']:
        if l['id'] in lessons: warn('lesson twice',l['id'])
        lessons.add(l['id']); ltitles[l['title']]+=1
        if len(l['short'])>28: warn('short',l['id'],len(l['short']))
        if len(l['title'])>60 or w(l['title'])>8: warn('lesson title',l['title'])
        if w(l['goal'])>25: warn('goal',l['id'],w(l['goal']))
        for c in l['teaches']: order[c]=len(order)
        same=set(l['teaches'])
for i,c in con.items():
    for n in c['needs']:
        if i in order and n in order and order[n]>order[i]: warn('order',i,'before its need',n)
for t,n in ltitles.items():
    if n>1: warn('lesson title twice',t)
def q(s):
    s=str(s)
    if re.search(r': | #|^[\'"\[{&*!|>%@`-]|:$',s) or s.lower() in ('yes','no','true','false','null') or re.fullmatch(r'[\d.]+',s): return '"'+s.replace('\\','\\\\').replace('"','\\"')+'"'
    return s
def block(key,s,ind):
    pad=' '*ind; return f'{pad}{key}: >-\n'+textwrap.fill(' '.join(s.split()),width=108-ind,initial_indent=pad+'  ',subsequent_indent=pad+'  ',break_long_words=False,break_on_hyphens=False)+'\n'
def field(key,s,ind):
    line=' '*ind+f'{key}: {q(s)}\n'
    return line if len(line)<=112 else block(key,s,ind)
lst=lambda xs:'['+', '.join(xs)+']'
if '--write' in sys.argv:
    os.makedirs(OUT,exist_ok=True)
    open(f'{OUT}/map.yaml','w').write('format: map/1\nsubject: mathematics\ncomplete: true\nunits:\n'+''.join(f'  - {u}\n' for u,_ in units))
    for u,cs in units:
        t=text[u]; a=animals.get(u)
        o=f'format: unit/1\nid: {u}\n'+field('title',t['T'],0)+field('question',t['Q'],0)+field('summary',t['S'],0)+'\n'
        if a:
            an=a['animal']; o+='animal:\n'+f"  model: {an['model']}\n"+field('name',an['name'],2)+block('story',an['story'],2)+f"  source: {an['source']}\n"+field('where',an['where'],2)+f"  link: {an['link']}\n\n"
        else: warn('no animal',u)
        o+='concepts:\n'
        for i in cs:
            c=t['c'][i]; k=con[i]
            o+=f'  - id: {i}\n'+field('title',c['title'],4)+field('summary',c['summary'],4)+f"    level: {LV[k['level']]}\n    needs: {lst(k['direct'])}\n"
            if c['related']: o+=f"    related: {lst(c['related'])}\n"
            if k['aliases']: o+=(lambda s: s if len(s)<=112 else '    aliases:\n'+''.join(f'      - {x}\n' for x in k['aliases']))(f"    aliases: {lst(k['aliases'])}\n")
            if src.get(i): o+=(lambda s: s if len(s)<=112 else '    sources:\n'+''.join(f'      - {x}\n' for x in src[i]))(f"    sources: {lst(src[i])}\n")
        o+='\nlessons:\n'
        for l in t['L']:
            o+=f"  - id: {l['id']}\n"+field('title',l['title'],4)+field('short',l['short'],4)+field('goal',l['goal'],4)+f"    teaches: {lst(l['teaches'])}\n"
        o+=f'\ncheckpoint:\n  id: {u}-checkpoint\n'+field('title',t['C'][0],2)+'  short: Checkpoint\n'+field('goal',t['C'][1],2)
        open(f'{OUT}/{u}.yaml','w').write(o)
print('units',len(units),'concepts',len(con),'lessons',len(lessons),'animals',len(animals),'needs',sum(len(c['direct']) for c in con.values()))
print('lessons by size',collections.Counter(len(l['teaches']) for t in text.values() for l in t['L']))
