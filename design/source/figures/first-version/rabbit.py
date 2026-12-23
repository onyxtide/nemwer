"""The rabbit of Fibonacci's puzzle."""
import numpy as np
from sdf import *
from creature import *
H=(0,-.16,1.36)
EAR=dict(c=(.175,.10,.80), L=.60, H=.165, lean=9, turn=-14, back=-7, cup=2.1, t0=.075, t1=.030)
def head_solid():
    skull = ellipsoid((0,0,0), (.43,.42,.385)); ch = mirror_x(sphere((.17,-.20,-.11), .225)); muz = mirror_x(ellipsoid((.072,-.385,-.120), (.105,.095,.088))); chin = sphere((0,-.33,-.195), .080)
    e, _ = leaf_ear(**EAR); f = sunion(.14, skull, ch); f = sunion(.06, f, mirror_x(e)); return sunion(.08, f, muz, chin)
def body_solid():
    b = cone((0,-.02,.92), (0,.17,.50), .335, .50); hau = mirror_x(ellipsoid((.315,.10,.40), (.265,.44,.39))); arm = mirror_x(cone((.165,-.24,.82), (.125,-.36,.12), .135, .095))
    paw = mirror_x(ellipsoid((.125,-.42,.080), (.105,.155,.080))); foot = mirror_x(ellipsoid((.360,-.30,.075), (.130,.330,.078))); tail = sphere((0,.68,.34), .175)
    f = sunion(.18, b, hau); f = sunion(.09, f, arm); f = sunion(.05, f, paw, foot); return sunion(.05, f, tail)
def build(S, M, name='rabbit', parent=None, h=.016):
    F = Figure(S, M, name, parent); whole = sunion(.10, body_solid(), at(head_solid(), H))
    F.solid(whole, (-.75,-.82,-.01), (.75,.90,2.82), h, 'blue', 22000, 'body')
    m = eye_marks(.205, .040, L=.108, H=.090, tilt=12, line=.105, pupil=.84)
    _, inn = leaf_ear(**EAR)
    m['nose'] = (almond(0,-.070,.052,.034,0), 'navy', .011)
    m['mouth'] = (union(stroke([(0,-.095),(0,-.140)], .0105), stroke(spline([(0,-.140),(.04,-.168),(.09,-.150)],12), .0105, .007), stroke(spline([(0,-.140),(-.04,-.168),(-.09,-.150)],12), .0105, .007)), 'navy', .007)
    for s in (1,-1):
        k='r' if s>0 else 'l'; m['whisk1_'+k]=(stroke([(.215*s,-.115),(.36*s,-.095)], .010,.005),'navy',.007); m['whisk2_'+k]=(stroke([(.21*s,-.160),(.345*s,-.178)], .010,.005),'navy',.007)
    F.face(whole, m, H, depth=(-.60,-.02))
    for s in (1,-1):
        g = inn if s>0 else flip_x(inn); reg = lambda p, g=g: g(p-V(*H))
        F.mark(whole, reg, (min(.0,.62*s),-.42,1.80), (max(.0,.62*s),.30,2.80), .009, 'sky', .008, 900, f'ear{s}')
        for j,x in enumerate((.095,.155)): F.mark(whole, stroke([(x*s,.022),(x*s,.092)],.009,.006), (x*s-.03,-.62,0), (x*s+.03,-.46,.12), .006, 'navy', .006, 200, f'toe{j}{s}')
        for j,(y0,z0) in enumerate(((.30,.66),(.36,.50),(.34,.34))):
            r = stroke([(y0+.16,z0+.10),(y0,z0+.03),(y0-.13,z0-.05)], .030,.010, plane=(1,2)); reg = lambda p, r=r, s=s: np.maximum(r(p), .15-p[...,0]*s)
            F.mark(whole, reg, (min(.15*s,.70*s),y0-.2,z0-.12), (max(.15*s,.70*s),y0+.22,z0+.18), .010, 'navy', .006, 500, f'str{j}{s}')
    F.solid(at(torus((0,0,0), .352, .034), (0,-.075,1.035), rot('x',-8)), (-.42,-.48,.90), (.42,.34,1.18), .010, 'gold', 2000, 'collar')
    F.solid(at(cyl((0,0,0), .088, .026, .020, 1), (0,-.425,.900), rot('x',-10)), (-.11,-.50,.78), (.11,-.34,1.02), .006, 'gold', 700, 'sun')
    return F.root
