"""The Nemwer cat: awake (seated like a temple cat) and asleep (curled up)."""
import numpy as np
from sdf import *
from creature import *
EARC, EARL, EARH = (.335,.045,.50), .47, .235
def head_solid():
    skull = ellipsoid((0,0,0), (.585,.50,.475)); cheeks = mirror_x(sphere((.265,-.19,-.13), .285))
    muz = mirror_x(ellipsoid((.095,-.465,-.165), (.135,.115,.105))); chin = sphere((0,-.40,-.255), .105)
    bridge = cone((0,-.36,.10), (0,-.525,-.075), .10, .062)
    e, _ = leaf_ear(EARC, EARL, EARH, 13, -8, 4); ears = mirror_x(e)
    f = sunion(.07, sunion(.16, skull, cheeks), ears); return sunion(.09, f, muz, chin, bridge)
def face_marks(awake=True, look=(0,0)):
    m = eye_marks(.228, .030, look=look, awake=awake)
    _, inn = leaf_ear(EARC, EARL, EARH, 13, -8, 4)
    for s in (1,-1):
        k = 'r' if s > 0 else 'l'
        m['whisk1_'+k] = (stroke([(.262*s,-.150),(.47*s,-.120)], .012, .005), 'navy', .007)
        m['whisk2_'+k] = (stroke([(.255*s,-.208),(.445*s,-.232)], .012, .005), 'navy', .007)
        m['brow_'+k] = (stroke([(.118*s,.225),(.140*s,.395)], .030, .013), 'navy', .007)
        m['ear_'+k] = ((inn if s > 0 else flip_x(inn)), 'sky', .008)
    m['brow_c'] = (stroke([(0,.205),(0,.425)], .032, .013), 'navy', .007)
    m['nose'] = (almond(0, -.093, .072, .043, 0), 'navy', .012)
    m['mouth'] = (union(stroke([(0,-.130),(0,-.182)], .0125), stroke(spline([(0,-.182),(.045,-.214),(.095,-.205),(.125,-.175)],16), .0125, .008),
                        stroke(spline([(0,-.182),(-.045,-.214),(-.095,-.205),(-.125,-.175)],16), .0125, .008)), 'navy', .007)
    return m
def sit_solid():
    chest = cone((0,-.04,1.16), (0,.16,.47), .325, .50); neck = cone((0,-.02,1.20), (0,-.03,1.62), .285, .30)
    back = ellipsoid((0,.24,.50), (.44,.43,.50)); haunch = mirror_x(ellipsoid((.325,.09,.38), (.275,.45,.385)))
    arm = mirror_x(cone((.150,-.215,1.00), (.150,-.335,.12), .150, .103)); paw = mirror_x(ellipsoid((.153,-.425,.085), (.126,.185,.088)))
    foot = mirror_x(ellipsoid((.410,-.300,.080), (.120,.205,.082)))
    f = sunion(.24, chest, neck, back); f = sunion(.16, f, haunch); f = sunion(.11, f, arm); return sunion(.05, f, paw, foot)
TAIL = [(.02,.60,.16),(.42,.68,.10),(.76,.40,.095),(.80,-.04,.095),(.66,-.40,.095),(.36,-.62,.095),(.06,-.68,.095)]
def tail_solid(pts=TAIL, r0=.118, r1=.078): t = spline(pts, 40); return tube(t, np.linspace(r0, r1, len(t)))
def rings(fig, base, pts, where, w=.032, r=.17, mat='navy', h=.009):
    t = spline(pts, 200)
    for i, s in enumerate(where):
        k = int(s*(len(t)-1)); c = t[k]; d = t[min(k+1,len(t)-1)]-t[max(k-1,0)]; d = d/np.linalg.norm(d)
        reg = lambda p, c=c, d=d: np.maximum(np.abs((p-V(*c))@V(*d))-w, ln(p-V(*c))-r)
        fig.mark(base, reg, c-r-.01, c+r+.01, h, mat, .006, 500, f'ring{i}')
def side_stripes(fig, base, strokes, x0, lo, hi, h=.010):
    for s in (1,-1):
        for i, (pts, w0, w1) in enumerate(strokes):
            r = stroke(pts, w0, w1, plane=(1,2)); reg = lambda p, r=r, s=s: np.maximum(r(p), x0-p[...,0]*s)
            P = np.array(pts); L = (x0 if s > 0 else hi*-1, P[:,0].min()-w0-.02, P[:,1].min()-w0-.02); H = (hi if s > 0 else -x0, P[:,0].max()+w0+.02, P[:,1].max()+w0+.02)
            fig.mark(base, reg, L, H, h, 'navy', .006, 700, f'stripe{i}{"r" if s>0 else "l"}')
def awake(S, M, name='cat', parent=None, look=(0,0), h=.017, tail=True):
    F = Figure(S, M, name, parent); H = (0,-.07,1.93); hd = at(head_solid(), H); bd = sit_solid()
    whole = sunion(.10, bd, hd); 
    if tail: whole = sunion(.045, whole, tail_solid())
    F.solid(whole, (-.98,-.86,-.01), (1.0,.86,2.98), h, 'blue', 24000, 'body')
    F.face(whole, face_marks(True, look), H)
    if tail: rings(F, whole, TAIL, (.40,.50,.60,.70,.80,.90))
    side_stripes(F, whole, [([(.62,.86),(.40,.80),(.22,.70)],.036,.012), ([(.68,.62),(.46,.58),(.24,.49)],.036,.012), ([(.68,.38),(.48,.36),(.28,.29)],.034,.012)], .12, None, .62)
    for s in (1,-1):
        for j, x in enumerate((.115,.190)):
            F.mark(whole, stroke([(x*s,.025),(x*s,.100)], .010, .007), (x*s-.03,-.66,.0), (x*s+.03,-.50,.13), .006, 'navy', .006, 200, f'toe{j}{s}')
    col = at(torus((0,0,0), .318, .036), (0,-.025,1.475), rot('x',-9)); F.solid(col, (-.37,-.40,1.36), (.37,.36,1.60), .010, 'gold', 2200, 'collar')
    F.solid(at(cyl((0,0,0), .100, .028, .022, 1), (0,-.372,1.335), rot('x',-9)), (-.12,-.43,1.2), (.12,-.30,1.46), .006, 'gold', 800, 'sun')
    return F.root
def asleep(S, M, name='cat_asleep', parent=None, h=.017):
    F = Figure(S, M, name, parent); H = (-.50,-.34,.50); R = rot('z',-14)@rot('y',-10)@rot('x',16)
    # ears lie a little lower when the cat sleeps, but the drawing of the head stays the same
    hd = at(head_solid(), H, R)
    body = ellipsoid((.10,.12,.40), (.86,.60,.41)); hip = ellipsoid((.52,.02,.38), (.42,.50,.385)); sh = ellipsoid((-.34,.08,.36), (.42,.44,.36))
    paw = union(ellipsoid((-.20,-.60,.075), (.20,.115,.078)), ellipsoid((-.46,-.72,.070), (.19,.110,.072)))
    foot = ellipsoid((.42,-.50,.080), (.23,.115,.082))
    T = [(.88,.10,.16),(.98,-.28,.115),(.74,-.62,.105),(.36,-.80,.10),(-.04,-.90,.095)]
    f = sunion(.22, body, hip, sh); f = sunion(.10, f, hd); f = sunion(.05, f, paw, foot); whole = sunion(.045, f, tail_solid(T, .118, .080))
    F.solid(whole, (-1.25,-1.02,-.01), (1.14,.80,1.62), h, 'blue', 24000, 'body')
    F.face(whole, face_marks(False), H, R)
    rings(F, whole, T, (.34,.46,.58,.70,.82,.94))
    for i, (x, w) in enumerate(((.18,.036),(.42,.036),(.66,.032))):
        r = stroke([(.52,.62),(.30,.80),(.02,.80),(-.16,.66)], .034, .012, plane=(1,2)); 
        reg = lambda p, x=x, w=w: np.maximum(np.abs(p[...,0]-x-(p[...,1]-.1)*.10)-w*np.clip((p[...,2]-.44)/.30,0,1)*np.clip(1.25-np.abs(p[...,1]-.12)*1.35,0,1), .44-p[...,2])
        F.mark(whole, reg, (x-.14,-.50,.42), (x+.14,.72,.86), .010, 'navy', .006, 900, f'stripe{i}')
    F.solid(at(cyl((0,0,0), .100, .028, .022, 1), (-.02,-.735,.135), rot('x',24)), (-.15,-.90,.0), (.12,-.58,.28), .006, 'gold', 800, 'sun')
    return F.root
