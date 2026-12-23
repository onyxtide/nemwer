"""Turns a smooth solid into even, symmetric facets, and lays fine gold wires along the edges."""
import numpy as np, bpy
from scipy.spatial import cKDTree
from anatomy import grad
def cut(v, f, sdf, k, weight=None, sym=True, it=40, seed=1, snap=.35):
    g = np.random.default_rng(seed); w = np.ones(len(v)) if weight is None else weight(v); P = v.copy()
    if sym: P[:,0] = np.abs(P[:,0])
    n = k//2 if sym else k; i = g.choice(len(P), n, replace=False, p=w/w.sum()); C = P[i].copy(); space = np.sqrt(len(v)*(.02**2)/k)*1.9
    for step in range(it):
        _, a = cKDTree(C).query(P); s = np.zeros_like(C); m = np.zeros(len(C)); np.add.at(s, a, P*w[:,None]); np.add.at(m, a, w); ok = m > 0; C[ok] = s[ok]/m[ok][:,None]
        if sym and step > it*.4: C[C[:,0] < snap*space, 0] = 0
    if sym: on = C[:,0] == 0; C = np.vstack([C[on], C[~on], C[~on]*[-1,1,1]])
    for _ in range(4): p = C.astype(np.float32); N = grad(sdf, p); C = C-sdf(p)[:,None]*N*.95
    _, a = cKDTree(C).query(v); T = a[f]; T = T[(T[:,0] != T[:,1])&(T[:,1] != T[:,2])&(T[:,0] != T[:,2])]; key = np.sort(T, 1); _, u = np.unique(key, axis=0, return_index=True); T = T[u]
    fn = np.cross(C[T[:,1]]-C[T[:,0]], C[T[:,2]]-C[T[:,0]]); ok = np.linalg.norm(fn, axis=1) > 1e-6; T, fn = T[ok], fn[ok]; mid = C[T].mean(1).astype(np.float32); flip = (fn*grad(sdf, mid)).sum(1) < 0; T[flip] = T[flip][:, ::-1]; return C, T
def normals(C, T): n = np.cross(C[T[:,1]]-C[T[:,0]], C[T[:,2]]-C[T[:,0]]); return n/np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
def solid(name, C, T, col, mat):
    me = bpy.data.meshes.new(name); me.from_pydata(C.tolist(), [], T.tolist()); me.update(); me.materials.append(mat); n = len(me.polygons); a = me.attributes.new('tone','FLOAT_COLOR','FACE'); a.data.foreach_set('color', np.c_[col, np.ones(n)].astype(np.float32).ravel()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def wires(name, C, T, mat, r=.007, angle=10, sides=5, keep=None):
    N = normals(C, T); E = {}
    for i, t in enumerate(T):
        for a, b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): E.setdefault((min(a,b),max(a,b)), []).append(i)
    V_, F_ = [], []; used = set()
    for (a, b), fs in E.items():
        if len(fs) == 2 and (N[fs[0]]@N[fs[1]]) > np.cos(np.radians(angle)): continue
        if keep is not None and not keep(C[a], C[b]): continue
        d = C[b]-C[a]; L = np.linalg.norm(d)
        if L < 1e-5: continue
        d /= L; x = np.cross(d, [0,0,1] if abs(d[2]) < .9 else [1,0,0]); x /= np.linalg.norm(x); y = np.cross(d, x); o = len(V_); used |= {a, b}
        for p in (C[a], C[b]): V_ += [(p+r*(np.cos(q)*x+np.sin(q)*y)).tolist() for q in np.linspace(0, 2*np.pi, sides+1)[:-1]]
        F_ += [[o+i, o+(i+1)%sides, o+sides+(i+1)%sides, o+sides+i] for i in range(sides)]
    ico = np.array([(0,0,1),(.894,0,.447),(.276,.851,.447),(-.724,.526,.447),(-.724,-.526,.447),(.276,-.851,.447),(.724,.526,-.447),(-.276,.851,-.447),(-.894,0,-.447),(-.276,-.851,-.447),(.724,-.526,-.447),(0,0,-1)]); IF = [(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(6,7,2),(7,8,3),(8,9,4),(9,10,5),(10,6,1),(11,7,6),(11,8,7),(11,9,8),(11,10,9),(11,6,10)]
    for a in used: o = len(V_); V_ += (C[a]+ico*r*1.25).tolist(); F_ += [[o+j for j in t] for t in IF]
    me = bpy.data.meshes.new(name); me.from_pydata(V_, [], F_); me.update(); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return ob
