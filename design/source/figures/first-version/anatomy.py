"""A cat with real anatomy: shoulders, elbows, toes, cheekbones, eyelids. Used by every candidate style."""
import numpy as np
from sdf import *
from creature import vesica, leaf_ear
def ry(d): return rot('y', d)
def toes(c, s=1.0, yaw=0):
    """four toes in front of a paw that sits at c"""
    R = rot('z', yaw); f = []
    for x, y, r in ((-.078,-.085,.036),(-.027,-.112,.040),(.027,-.112,.040),(.078,-.085,.036)):
        o = R@V(x*s, y*s, 0); f.append(ellipsoid((c[0]+o[0], c[1]+o[1], c[2]-.012*s), (r*s, .062*s, .050*s)))
    return union(*f)
def head(ears='round', slim=0.0, EYE=(.215,-.335,.045), er=.168, lids=True, open_=(.158,.128), tilt=11):
    sk = ellipsoid((0,0,.02), (.545-.10*slim,.50,.455)); ch = mirror_x(ellipsoid((.275-.07*slim,-.17,-.145), (.265-.05*slim,.27,.215)))
    pads = mirror_x(ellipsoid((.105,-.485,-.175), (.128,.105,.092))); chin = ellipsoid((0,-.435,-.285), (.105,.085,.075))
    br = cone((0,-.34,.16), (0,-.555,-.055), .13, .062); f = sunion(.17, sk, ch); f = sunion(.10, f, br); f = sunion(.055, f, pads, chin)
    brow = mirror_x(cone((.09,-.415,.215), (.33,-.27,.225), .050, .040)); f = sunion(.10, f, brow)
    if ears == 'round': E = dict(c=(.335,.03,.415), L=.335, H=.215, lean=21, turn=-14, back=5)
    elif ears == 'tall': E = dict(c=(.29-.06*slim,.05,.47), L=.45, H=.215, lean=14, turn=-12, back=4)
    else: E = ears
    e, inn = leaf_ear(E['c'], E['L'], E['H'], E['lean'], E['turn'], E['back'], cup=2.0, t0=.052, t1=.018); er_ = mirror_x(e); f = sunion(.06, f, er_)
    if lids:
        lid = mirror_x(sphere(EYE, er+.016)); op = almond(EYE[0], EYE[2], open_[0], open_[1], tilt); opm = lambda p: op(np.stack([np.abs(p[...,0]), p[...,1], p[...,2]], -1))
        f = sunion(.045, f, lid); hole = lambda p: np.maximum(opm(p), p[...,1]+.12); f = ssub(.014, f, hole); f = union(f, mirror_x(sphere(EYE, er-.02)))
    return f, inn, E
def sit(neck=.27, chest=1.0, fluff=True, toe=True):
    rib = cone((0,-.03,1.12), (0,.17,.62), .325*chest, .40*chest); hips = ellipsoid((0,.30,.44), (.43,.41,.43)); nk = cone((0,-.01,1.22), (0,-.04,1.62), neck, neck*1.02)
    sh = mirror_x(ellipsoid((.215,-.105,.98), (.165,.215,.27))); f = sunion(.20, rib, hips, nk); f = sunion(.12, f, sh)
    if fluff: f = sunion(.14, f, ellipsoid((0,-.265,1.12), (.19,.13,.27)))
    th = mirror_x(at(ellipsoid((0,0,0), (.205,.43,.325)), (.335,.115,.37), rot('x',-14))); f = sunion(.085, f, th)
    arm = mirror_x(sunion(.05, cone((.195,-.215,.88), (.168,-.315,.44), .128, .088), cone((.168,-.315,.44), (.160,-.325,.12), .088, .080))); f = sunion(.07, f, arm)
    if not toe: return union(sunion(.035, f, mirror_x(ellipsoid((.160,-.405,.080), (.122,.185,.084))), mirror_x(cone((.40,.12,.075), (.425,-.33,.080), .080, .108))))
    paw = mirror_x(sunion(.022, ellipsoid((.160,-.385,.082), (.116,.150,.080)), toes((.160,-.425,.075)))); foot = mirror_x(sunion(.022, cone((.40,.12,.075), (.425,-.27,.078), .080, .100), toes((.425,-.335,.075), .98, -8)))
    return union(sunion(.035, f, paw, foot))
TAIL = [(.02,.64,.17),(.40,.74,.12),(.76,.50,.11),(.88,.06,.11),(.80,-.36,.11),(.50,-.66,.11),(.14,-.78,.105)]
def tail(pts=TAIL, r0=.135, r1=.082, n=48):
    t = spline(pts, n); k = np.linspace(0,1,len(t)); return tube(t, r0*(1-k)+r1*k-.022*np.clip((k-.86)/.14,0,1)**2)
def grad(f, p, e=.004):
    g = np.stack([f(p+V(*(e*(np.arange(3)==i))))-f(p-V(*(e*(np.arange(3)==i)))) for i in range(3)], -1); return g/np.maximum(np.linalg.norm(g,axis=-1,keepdims=True),1e-6)
