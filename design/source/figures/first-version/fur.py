"""Real fur: strands grown from a mesh, combed, clumped and coloured one by one."""
import numpy as np, bpy
from scipy.spatial import cKDTree
from anatomy import grad
from sdf import V
from studio import lin
def grow(name, v, f, sdf, spec, n, mat, k=6, seed=3, clump=14, r=.0026, dens=True):
    """spec(P,N) -> dict(L, comb(3), lift, keep(bool), col(3), clump(0..1), wild)"""
    g = np.random.default_rng(seed); T = v[f]; A = np.linalg.norm(np.cross(T[:,1]-T[:,0], T[:,2]-T[:,0]), axis=1); ce = T.mean(1).astype(np.float32); dn = spec(ce, None) if dens else 1.0; A = A*dn; i = g.choice(len(f), int(n*1.12), p=A/A.sum())
    a, b = g.random((2, len(i))); s = a+b > 1; a[s], b[s] = 1-a[s], 1-b[s]; P = (T[i,0]+(T[i,1]-T[i,0])*a[:,None]+(T[i,2]-T[i,0])*b[:,None]).astype(np.float32)
    N = grad(sdf, P); q = spec(P, N); K = q['keep']; P, N = P[K][:n], N[K][:n]; q = {a: (b[K][:n] if isinstance(b, np.ndarray) else b) for a, b in q.items()}; n = len(P)
    C = q['comb']; C = C-(C*N).sum(-1, keepdims=True)*N; C /= np.maximum(np.linalg.norm(C, axis=-1, keepdims=True), 1e-5); Le = (q['L']*g.normal(1, .16, n).clip(.55, 1.5))[:,None]; li = np.broadcast_to(q['lift'], (n,))[:,None]; W = np.broadcast_to(q.get('wild', .10), (n,))[:,None]
    dirn = N*li+C*np.sqrt(np.maximum(1-li*li, .05))+g.normal(0, 1, (n,3))*W; t = np.linspace(0, 1, k)[None,:,None]
    pts = P[:,None]-N[:,None]*.006+(dirn*Le)[:,None]*t+(C*Le)[:,None]*(t*t*.34)-(N*Le)[:,None]*(t*t*.30*li[:,None])+np.array([0,0,-1.])*(Le[:,None]*t*t*.10)
    kc = max(8, n//clump); ci = g.choice(n, kc, replace=False); _, w = cKDTree(P[ci]).query(P); cc = np.broadcast_to(q.get('clump', .45), (n,))[:,None,None]; amt = cc*t**1.5*(.55+.45*g.random((n,1,1))); off = P-P[ci][w]
    pts = pts*(1-amt)+(pts[ci][w]+off[:,None]*.25*(1-t)+0)*amt
    hc = bpy.data.hair_curves.new(name); hc.add_curves([k]*n); hc.attributes['position'].data.foreach_set('vector', pts.astype(np.float32).ravel())
    ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); rr = np.broadcast_to(q.get('r', r), (n,)); ra.data.foreach_set('value', (rr[:,None]*(1-.86*np.linspace(0,1,k)[None]**1.4)).astype(np.float32).ravel())
    c = hc.attributes.new('tint', 'FLOAT_COLOR', 'CURVE'); col = np.c_[np.clip(q['col']*g.normal(1, .10, (n,1)), 0, 1), np.ones(n)]; c.data.foreach_set('color', col.astype(np.float32).ravel()); hc.materials.append(mat)
    o = bpy.data.objects.new(name, hc); bpy.context.scene.collection.objects.link(o); return o
def strands(name, lines, r0, mat):
    k = len(lines[0]); hc = bpy.data.hair_curves.new(name); hc.add_curves([k]*len(lines)); hc.attributes['position'].data.foreach_set('vector', np.array(lines, np.float32).ravel())
    ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.tile(r0*(1-.9*np.linspace(0,1,k)), len(lines)).astype(np.float32)); hc.materials.append(mat)
    o = bpy.data.objects.new(name, hc); bpy.context.scene.collection.objects.link(o); return o
def hair_mat(name='fur', tip=1.5, rough=.38):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes
    for x in list(N): N.remove(x)
    out = N.new('ShaderNodeOutputMaterial'); h = N.new('ShaderNodeBsdfHairPrincipled'); h.parametrization = 'COLOR'; at = N.new('ShaderNodeAttribute'); at.attribute_name = 'tint'; inf = N.new('ShaderNodeHairInfo')
    mr = N.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .42; mr.inputs[4].default_value = tip; nt.links.new(inf.outputs['Intercept'], mr.inputs[0]); mul = N.new('ShaderNodeVectorMath'); mul.operation = 'SCALE'; nt.links.new(at.outputs['Color'], mul.inputs[0]); nt.links.new(mr.outputs[0], mul.inputs['Scale'])
    nt.links.new(mul.outputs[0], h.inputs['Color']); h.inputs['Roughness'].default_value = rough; h.inputs['Radial Roughness'].default_value = .55; h.inputs['Coat'].default_value = .12; nt.links.new(h.outputs[0], out.inputs[0]); return m
