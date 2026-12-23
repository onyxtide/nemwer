"""Shared parts for every Nemwer animal: leaf ears, the lined eye, painted marks, and a helper that builds and paints a figure."""
import numpy as np
from sdf import *
def vesica(u, w, L, H):
    r = (L*L+H*H)/(2*H); d = r-H
    return np.maximum(np.sqrt(w*w+(u-d)**2)-r, np.sqrt(w*w+(u+d)**2)-r)
def leaf_ear(c, L, H, lean, turn=0, back=0, cup=1.7, t0=.060, t1=.026, shift=0):
    """ear cut from the same leaf shape as in the logo: half length L, half width H, leaning outwards, cupped to the front"""
    R = rot('z', turn) @ rot('y', lean) @ rot('x', back)
    def f(p):
        x, y, z = p[...,0], p[...,1], p[...,2]
        k = np.clip((z+L)/(2*L), 0, 1); t = t0+(t1-t0)*k; r = .022
        d2 = vesica(x, z, L, H)+r; dy = np.abs(y+cup*x*x+shift*k)-t+r
        return np.sqrt(np.maximum(d2,0)**2+np.maximum(dy,0)**2)+np.minimum(np.maximum(d2,dy),0)-r
    inner = lambda p: np.maximum.reduce([vesica(p[...,0], p[...,2]-.06*L, L*.72, H*.56), p[...,1]+cup*p[...,0]**2+.012, -(p[...,1]+cup*p[...,0]**2)-.16, -.30*L-p[...,2]])
    return at(f, c, R), at(inner, c, R)
def eye_marks(x, z, L=.150, H=.104, tilt=13, line=.155, look=(0,0), pupil=.80, awake=True):
    """the lined eye, as on Egyptian figures. x, z: centre of the right eye on the face plane"""
    m = {}
    for s in (1,-1):
        k = 'r' if s > 0 else 'l'; a = np.radians(tilt); ex, ez = x+np.cos(a)*L, z+np.sin(a)*L
        if awake:
            tail = stroke([((ex-.02)*s, ez-.005), ((ex+line*.5)*s, ez+line*.26), ((ex+line)*s, ez+line*.42)], .026, .009)
            m['kohl_'+k] = (union(almond(x*s, z, L+.028, H+.024, tilt, s), tail), 'navy', .007)
            m['eye_'+k] = (almond(x*s, z, L, H, tilt, s), 'white', .012)
            px, pz = x*s-.012*s+look[0], z-.004+look[1]
            m['pupil_'+k] = (inter(disc(px, pz, H*pupil, H*.97), almond(x*s, z, L, H, tilt, s)), 'navy', .017)
            m['glint_'+k] = (disc(px-H*.27, pz+H*.36, H*.24), 'white', .022)
        else:
            P = spline([((x-L*.95)*s, z+H*.35), ((x-L*.5)*s, z-H*.42), (x*s, z-H*.66), ((x+L*.55)*s, z-H*.36), ((x+L*1.05)*s, z+H*.42)], 30)
            m['lid_'+k] = (stroke(P, .022, .013), 'navy', .010)
    return m
class Figure:
    """collects parts in model space, then hands meshes to Blender"""
    def __init__(s, S, M, name, parent=None): s.S, s.M, s.name = S, M, name; s.root = S.empty(name, parent); s.n = 0
    def solid(s, f, lo, hi, h, mat, target=None, name=None):
        v, fa = mesh(f, lo, hi, h); s.n += 1
        return s.S.add(f'{s.name}_{name or s.n}', v, fa, s.M[mat], target=target, parent=s.root)
    def mark(s, base, region, lo, hi, h, mat, lift=.007, target=900, name=None):
        v, fa = paint(base, region, lo, hi, h, lift); s.n += 1
        if len(fa) < 4: print('empty mark', name); return
        return s.S.add(f'{s.name}_{name or s.n}', v, fa, s.M[mat], target=target, parent=s.root)
    def face(s, base, marks, c, R=None, h=.0065, depth=(-.80,-.05), target=1100):
        """marks: name -> (region in head space, material, lift); the head sits at c, turned by R"""
        Rm = np.eye(3, dtype=np.float32) if R is None else R; c = np.array(c, np.float32)
        g = np.stack(np.meshgrid(np.linspace(-1,1,401), np.linspace(-1,1.2,441), indexing='ij'), -1).astype(np.float32)
        q = np.stack([g[...,0], np.zeros(g.shape[:2], np.float32), g[...,1]], -1)
        local = (lambda p: base(p@Rm.T+c))              # work in head space, then place
        for n, (r, mat, lift) in marks.items():
            if n.startswith('ear_'):
                sx = 1 if n.endswith('r') else -1; lo, hi = (min(.05*sx,.75*sx), -.30, .15), (max(.05*sx,.75*sx), .16, 1.05); hh = .009
            else:
                ins = r(q) < 0; x, z = g[...,0][ins], g[...,1][ins]; lo, hi, hh = (x.min()-.02, depth[0], z.min()-.02), (x.max()+.02, depth[1], z.max()+.02), h
            v, fa = paint(local, r, lo, hi, hh, lift)
            if len(fa) < 4: print('empty', n); continue
            v = v@np.array(Rm, float).T+c; s.n += 1
            s.S.add(f'{s.name}_{n}', v, fa, s.M[mat], target=target, parent=s.root)
