"""Small signed-distance modelling kit: soft organic solids, crisp painted lines, meshes for Blender."""
import numpy as np
from skimage import measure

def V(*a): return np.array(a, dtype=np.float32)
def ln(p): return np.sqrt((p*p).sum(-1))

# ---- transforms -------------------------------------------------------------
def rot(axis, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a)
    return np.array({'x': [[1,0,0],[0,c,-s],[0,s,c]], 'y': [[c,0,s],[0,1,0],[-s,0,c]], 'z': [[c,-s,0],[s,c,0],[0,0,1]]}[axis], dtype=np.float32)
def at(f, t=(0,0,0), R=None, s=1.0):
    """place a shape: rotate by R, scale by s, move to t"""
    t = V(*t)
    def g(p):
        q = p - t
        if R is not None: q = q @ R          # inverse rotation (R orthonormal, row vectors)
        return f(q/s)*s
    return g
def mirror_x(f): return lambda p: f(np.stack([np.abs(p[...,0]), p[...,1], p[...,2]], -1))
def flip_x(f): return lambda p: f(p*V(-1,1,1))

# ---- solids -----------------------------------------------------------------
def sphere(c, r): c = V(*c); return lambda p: ln(p-c) - r
def ellipsoid(c, r):
    c, r = V(*c), V(*r)
    def f(p):
        q = p-c; k0 = ln(q/r); k1 = ln(q/(r*r))
        return np.where(k1 > 1e-6, k0*(k0-1)/np.maximum(k1,1e-6), -r.min())
    return f
def cone(a, b, ra, rb):
    """round cone from a (radius ra) to b (radius rb)"""
    a, b = V(*a), V(*b); ba = b-a; l2 = float(ba@ba); rr = ra-rb; a2 = l2-rr*rr; il2 = 1/l2
    def f(p):
        pa = p-a; y = pa@ba; z = y-l2
        x2 = ((pa*l2 - y[...,None]*ba)**2).sum(-1); y2 = y*y*l2; z2 = z*z*l2
        k = np.sign(rr)*rr*rr*x2
        d = (np.sqrt(x2*a2*il2) + y*rr)*il2 - ra
        d = np.where(np.sign(z)*a2*z2 > k, np.sqrt(x2+z2)*il2 - rb, d)
        return np.where((np.sign(z)*a2*z2 <= k) & (np.sign(y)*a2*y2 < k), np.sqrt(x2+y2)*il2 - ra, d)
    return f
def capsule(a, b, r): return cone(a, b, r+1e-4, r)
def tube(pts, radii, k=0.0):
    """swept tube through points with changing radius"""
    fs = [cone(pts[i], pts[i+1], radii[i]+1e-5*(i%2), radii[i+1]) for i in range(len(pts)-1)]
    return union(*fs) if k == 0 else sunion(k, *fs)
def box(c, h, r=0.0):
    c, h = V(*c), V(*h)-r
    def f(p):
        q = np.abs(p-c)-h
        return ln(np.maximum(q,0)) + np.minimum(q.max(-1),0) - r
    return f
def cyl(c, r, h, rd=0.0, axis=2):
    c = V(*c); o = [i for i in range(3) if i != axis]
    def f(p):
        q = p-c; d = np.stack([np.sqrt(q[...,o[0]]**2+q[...,o[1]]**2)-r+rd, np.abs(q[...,axis])-h+rd], -1)
        return np.minimum(d.max(-1),0) + ln(np.maximum(d,0)) - rd
    return f
def torus(c, R, r, axis=2):
    c = V(*c); o = [i for i in range(3) if i != axis]
    def f(p):
        q = p-c; x = np.sqrt(q[...,o[0]]**2+q[...,o[1]]**2)-R
        return np.sqrt(x*x+q[...,axis]**2)-r
    return f

# ---- flat regions, pushed through space along y (for painted marks) ------------
def almond(cx, cz, L, H, tilt=0, side=1):
    """vesica in the x-z plane: half length L, half height H"""
    r = (L*L+H*H)/(2*H); d = r-H; a = np.radians(tilt)
    def f(p):
        x = (p[...,0]-cx)*side; z = p[...,2]-cz
        u = x*np.cos(a)+z*np.sin(a); w = -x*np.sin(a)+z*np.cos(a)
        return np.maximum(np.sqrt(u*u+(w-d)**2)-r, np.sqrt(u*u+(w+d)**2)-r)
    return f
def disc(cx, cz, rx, rz=None):
    rz = rz or rx
    return lambda p: (np.sqrt(((p[...,0]-cx)/rx)**2+((p[...,2]-cz)/rz)**2)-1)*min(rx, rz)
def stroke(pts, w0, w1=None, plane=(0,2)):
    """flat line through points (x,z) with tapering half width"""
    w1 = w0 if w1 is None else w1; P = np.array(pts, dtype=np.float32); n = len(P)-1
    seg = np.hypot(*(P[1:]-P[:-1]).T); s = np.r_[0, np.cumsum(seg)]/seg.sum()
    def f(p):
        q = np.stack([p[...,plane[0]], p[...,plane[1]]], -1); best = None
        for i in range(n):
            a, b = P[i], P[i+1]; ba = b-a; h = np.clip(((q-a)@ba)/(ba@ba), 0, 1)
            d = np.sqrt((((q-a)-h[...,None]*ba)**2).sum(-1)) - (w0+(w1-w0)*(s[i]+h*(s[i+1]-s[i])))
            best = d if best is None else np.minimum(best, d)
        return best
    return f

# ---- combining --------------------------------------------------------------
def union(*fs): return lambda p: np.minimum.reduce([f(p) for f in fs])
def inter(*fs): return lambda p: np.maximum.reduce([f(p) for f in fs])
def sub(a, b): return lambda p: np.maximum(a(p), -b(p))
def smin(a, b, k): h = np.maximum(k-np.abs(a-b), 0)/k; return np.minimum(a, b) - h*h*h*k/6
def sunion(k, *fs):
    def f(p):
        d = fs[0](p)
        for g in fs[1:]: d = smin(d, g(p), k)
        return d
    return f
def ssub(k, a, b): return lambda p: -smin(-a(p), b(p), k)
def offset(f, h): return lambda p: f(p)-h

# ---- curves -----------------------------------------------------------------
def spline(pts, n=24):
    """smooth curve through points (Catmull-Rom)"""
    P = np.array(pts, float); P = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); out = []
    m = len(P)-3
    for i in range(m):
        for t in np.linspace(0, 1, max(2, n//m), endpoint=(i == m-1)):
            a, b, c, d = P[i:i+4]
            out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(out)

# ---- meshing ----------------------------------------------------------------
def field(f, lo, hi, h):
    ax = [np.arange(lo[i], hi[i]+h, h, dtype=np.float32) for i in range(3)]
    out = np.empty([len(a) for a in ax], dtype=np.float32)
    Y, Z = np.meshgrid(ax[1], ax[2], indexing='ij')
    step = max(1, int(3e6/(Y.size)))
    for i in range(0, len(ax[0]), step):
        xs = ax[0][i:i+step]
        p = np.empty((len(xs),)+Y.shape+(3,), dtype=np.float32)
        p[...,0] = xs[:,None,None]; p[...,1] = Y; p[...,2] = Z
        out[i:i+step] = f(p)
    return out
def mesh(f, lo, hi, h):
    v, fa, _, _ = measure.marching_cubes(field(f, lo, hi, h), 0.0, spacing=(h,)*3)
    v = v + np.array(lo)
    # settle vertices exactly on the surface
    e = h*.25
    for _ in range(2):
        p = v.astype(np.float32); d = f(p)
        g = np.stack([f(p+V(*(e*(np.arange(3)==i))))-f(p-V(*(e*(np.arange(3)==i)))) for i in range(3)], -1)/(2*e)
        v = v - (d/np.maximum((g*g).sum(-1), 1e-6))[:,None]*g*0.9
    return v, fa[:, ::-1]
def paint(base, region, lo, hi, h, lift=.008):
    """a thin raised patch of glaze: the part of the surface that lies inside a region"""
    shell = lambda p: np.maximum.reduce([base(p)-lift, -(base(p)+lift*1.5), region(p)])
    v, fa, _, _ = measure.marching_cubes(field(shell, lo, hi, h), 0.0, spacing=(h,)*3)
    v = v + np.array(lo); fa = fa[:, ::-1]
    under = base(v.astype(np.float32)) < -lift*.6
    fa = fa[~under[fa].all(1)]
    use = np.unique(fa); m = -np.ones(len(v), int); m[use] = np.arange(len(use))
    return v[use], m[fa]
