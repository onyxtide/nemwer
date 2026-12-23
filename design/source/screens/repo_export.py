"""pictures of the screens and the figures -> design/screens and design/figures"""
from PIL import Image
import pathlib, concurrent.futures as cf, sys
R=pathlib.Path(__file__).resolve().parents[2]; S=pathlib.Path('shots_repo')
def one(p):
    kind,name=p.stem.split('-',1); im=Image.open(p).convert('RGB')
    if kind in('web','boards') or name.startswith('web-'): im=im.resize((1600,round(im.height*1600/im.width)),Image.LANCZOS)
    out=R/'screens'/kind/f'{name}.webp'; out.parent.mkdir(parents=True,exist_ok=True); im.save(out,'WEBP',quality=82,method=6); return out,im.size,out.stat().st_size
FIG={'bull-front':'bull-front','bull-sun':'sun','stone-bull':'bull-side','cat-stone-0':'cat-raw',**{f'cat-stone-{n*125}':f'cat-{n}-of-8' for n in range(1,8)},'cat-stone':'cat-polished','cat-live':'cat-alive','cat-turn':'cat-alive-turn','stone-rabbit-half':'rabbit-5-of-10','stone-rabbit':'rabbit-polished','box-awake':'box-awake','box-asleep':'box-asleep','box-closed':'box-closed','cell':'cell'}
if __name__=='__main__':
    with cf.ProcessPoolExecutor(4) as ex: r=list(ex.map(one,sorted(p for p in S.glob('*.png') if '-' in p.stem)))
    t=0
    for o,s,n in r: t+=n; print(f'{o.relative_to(R)} {s} {n//1024} kB')
    print('screens total',t//1024,'kB'); (R/'figures').mkdir(exist_ok=True); t=0
    for a,b in FIG.items():
        d=(R/'screens/pages/img'/f'{a}.webp').read_bytes(); (R/'figures'/f'{b}.webp').write_bytes(d); t+=len(d)
    print('figures total',t//1024,'kB')
