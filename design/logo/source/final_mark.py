"""The chosen mark, "Bull and sun", as clean symmetrical outlines on a 1000 grid (centre line x = 500)."""
import re
from geom import fmt
def _pts(d): return [(c,[float(v) for v in re.findall(r'-?\d+\.?\d*',a)]) for c,a in re.findall(r'([MLCZ])([^MLCZ]*)',d)]
def sym(right):
    """close a shape from its right half, given as cubic points running from the top centre to the bottom centre"""
    f=lambda x:fmt(round(x,1)); P=right; L=[(1000-x,y) for x,y in P[::-1]]
    seg=lambda Q:''.join('C'+' '.join(f(v) for p in Q[i:i+3] for v in p) for i in range(1,len(Q),3))
    return f'M{f(P[0][0])} {f(P[0][1])}'+seg(P)+seg(L)+'Z'
def mirror(d):
    out=''
    for c,a in _pts(d):
        out+=c+' '.join(fmt(round(1000-v,1) if i%2==0 else v) for i,v in enumerate(a))
    return out
HORNS=sym([(500,464),(548.8,464),(598.4,456),(644.3,439.7),(752.8,401.2),(760.6,339),(768.7,274.4),(772.9,240.5),(777.2,205.9),(796.3,173.6),(805.3,158.3),(817.4,144.2),(832,134),
  (822.6,153.6),(815.7,173.5),(814.4,195.3),(813,219.1),(817,242.7),(820.9,266.2),(823.3,280.1),(825.6,294.1),(826.8,308.1),(835.5,407.8),(786.1,482.6),(699.4,528.5),(639.1,560.4),(569.5,576),(500,576)])
FACE=sym([(500,616.3),(534.8,616.3),(569.6,612.2),(604,604),(606.9,645.9),(588.4,663.2),(578,708),(568.6,748.9),(562,812),(500,812)])
EAR='M624 622C677.1 586.2 742.2 599.1 804 632C757.2 684 685.4 690.9 616 660C618 646.1 621 631 624 622Z'
SUN=(500,296,118)
def paths(): return dict(horns=HORNS,ear_r=EAR,ear_l=mirror(EAR),face=FACE)
if __name__=='__main__':
    for k,v in paths().items(): print(k,v)
