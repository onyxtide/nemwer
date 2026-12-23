import os,yaml,glob,collections
use=collections.defaultdict(list)
for f in glob.glob('curriculum/quantum-mechanics/*.yaml'):
    d=yaml.safe_load(open(f))
    for c in d.get('concepts',[]) if isinstance(d,dict) else []:
        for s in c['sources']: use[s].append(c['id'])
for s in sorted(use,key=lambda s:-len(use[s])):
    r='record' if os.path.exists(f'sources/records/{s}.yaml') else 'NEW'
    print(s,r,len(use[s]),','.join(use[s])[:200])
