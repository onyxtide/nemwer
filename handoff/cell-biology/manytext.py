"""manytext.py LIST.tsv OUTDIR : download many open full texts at the same time. LIST: name<TAB>PMCID"""
import sys, os, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import epmc
rows=[l.split() for l in open(sys.argv[1]) if l.strip()]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
def one(r):
    k,p=r[0],r[1]
    f=f"{out}/{k}.txt"
    if os.path.exists(f) and os.path.getsize(f)>2600: return k,p,"already here"
    try: t=epmc.text(p)
    except Exception as e: return k,p,f"failed {e}"
    if not t: return k,p,"NO OPEN FULL TEXT"
    open(f,"w").write(t); return k,p,f"{len(t)} characters | "+t.split("LICENCE TEXT: ")[1][:0]+" ".join(t.split("LICENCE TEXT: ")[1].split("\n")[0].split())[-70:]
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(one,rows): print(*r)
