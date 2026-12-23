"""The Nemwer bull: the logo as a small glazed figure."""
import numpy as np
from sdf import *
from creature import *
HC=(0,-.62,1.62)
def horn_curve(): return spline([(0,.06,.44),(.30,.06,.475),(.60,.05,.62),(.765,.03,.90),(.79,.01,1.17),(.865,-.01,1.42),(.975,-.03,1.60)], 46)
def head_solid():
    top = ellipsoid((0,.02,.10), (.40,.36,.34)); muz = ellipsoid((0,-.30,-.40), (.275,.235,.215)); mid = cone((0,-.02,.02), (0,-.25,-.32), .33, .245)
    brow = mirror_x(sphere((.20,-.20,.10), .17)); poll = ellipsoid((0,.05,.38), (.30,.22,.16))
    e, _ = leaf_ear((.72,.06,.17), .37, .165, 97, -10, 0, cup=1.0, t0=.055, t1=.026); ears = mirror_x(e)
    f = sunion(.12, top, mid, brow); f = sunion(.10, f, muz, poll); f = sunion(.07, f, ears)
    t = horn_curve(); n = len(t); s = np.linspace(0,1,n); r = np.maximum(.185*(1-s**2.2)**.85, .020)
    horns = mirror_x(tube(t, r)); return sunion(.05, f, horns)
def body_solid():
    trunk = cone((0,-.02,1.02), (0,1.02,.96), .52, .50); belly = ellipsoid((0,.52,.86), (.53,.78,.46)); hump = ellipsoid((0,.02,1.32), (.33,.40,.30))
    neck = cone((0,.02,1.20), (0,-.48,1.60), .42, .32); dew = ellipsoid((0,-.36,1.10), (.15,.24,.40))
    fl = mirror_x(cone((.27,-.06,.80), (.265,-.10,.16), .235, .150)); bl = mirror_x(cone((.28,1.05,.82), (.275,1.10,.16), .27, .150)); hf = mirror_x(union(cone((.265,-.12,.13),(.265,-.13,.06),.158,.17), cone((.275,1.08,.13),(.275,1.07,.06),.158,.17)))
    f = sunion(.20, trunk, belly, hump, neck); f = sunion(.12, f, dew); f = sunion(.13, f, fl, bl); return sunion(.03, f, inter(hf, lambda p: -p[...,2]))
TAIL=[(.0,1.50,1.12),(.10,1.68,.98),(.20,1.70,.70),(.22,1.62,.46)]
def build(S, M, name='bull', parent=None, h=.018):
    F = Figure(S, M, name, parent); hd = at(head_solid(), HC); t = spline(TAIL, 24)
    whole = sunion(.12, body_solid(), hd); whole = sunion(.05, whole, tube(t, np.linspace(.075,.045,len(t))))
    F.solid(whole, (-1.16,-1.22,-.01), (1.16,1.84,3.32), h, 'blue', 26000, 'body')
    m = eye_marks(.205, .055, L=.120, H=.088, tilt=16, line=.125, pupil=.82)
    m['mark'] = (lambda p: np.maximum(vesica(p[...,0], p[...,2]-.29, .135, .072), -9*np.ones(p.shape[:-1])), 'sky', .008)
    for s in (1,-1):
        k = 'r' if s > 0 else 'l'
        m['nostril_'+k] = (almond(.115*s, -.350, .046, .030, -24, s), 'navy', .008)
    m['mouth'] = (stroke(spline([(-.150,-.462),(-.07,-.505),(0,-.515),(.07,-.505),(.150,-.462)], 24), .0125, .0125), 'navy', .007)
    F.face(whole, m, HC, depth=(-.62,-.02))
    _, inn = leaf_ear((.72,.06,.17), .37, .165, 97, -10, 0, cup=1.0, t0=.055, t1=.026)
    for s in (1,-1):
        g = inn if s > 0 else flip_x(inn); reg = lambda p, g=g: g(p-V(*HC))
        F.mark(whole, reg, (min(.36*s,1.14*s),-.80,1.55), (max(.36*s,1.14*s),-.40,2.10), .009, 'sky', .008, 700, f'ear{s}')
    for i,(x,y) in enumerate(((.265,-.13),(-.265,-.13),(.275,1.07),(-.275,1.07))):
        reg = lambda p, x=x, y=y: np.maximum(p[...,2]-.150, np.sqrt((p[...,0]-x)**2+(p[...,1]-y)**2)-.24)
        F.mark(whole, reg, (x-.22,y-.24,-.02), (x+.22,y+.24,.18), .012, 'navy', .008, 700, f'hoof{i}')
    F.solid(ellipsoid((.225,1.60,.36), (.085,.085,.17)), (.1,1.48,.16), (.35,1.72,.56), .010, 'navy', 600, 'tuft')
    F.solid(at(ellipsoid((0,0,0), (.345,.095,.345)), (HC[0],HC[1]+.045,HC[2]+1.02)), (-.36,-.70,2.26), (.36,-.45,3.02), .012, 'gold', 2200, 'sun')
    return F.root
