"""Style: cut stone. The cat is cut into facets and held in fine gold lines."""
import sys, time, math, numpy as np, bpy, bmesh, studio as S, shaders as H
from sdf import *; from anatomy import *
LIT = float(next((a[4:] for a in sys.argv if a.startswith('lit=')), 1)); q = 'q' in sys.argv; t0 = time.time(); S.reset(); rng = np.random.default_rng(11)
HC = (0,-.12,1.86); HS = 1.10; HR = rot('z',-14)@rot('x',2)
def gemmat():
    m, nt, b = H.new('lapis'); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'tone'; H.L(nt, a.outputs['Color'], b.inputs['Base Color']); b.inputs['Coat Roughness'].default_value = .03; b.inputs['IOR'].default_value = 1.6
    def mr(lo, hi, to):
        r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value = lo; r.inputs[4].default_value = hi; H.L(nt, a.outputs['Alpha'], r.inputs[0]); H.L(nt, r.outputs[0], b.inputs[to])
    mr(.62, .13, 'Roughness'); mr(.0, .9, 'Coat Weight'); mr(.0, .30, 'Metallic'); return m
GEM, GO, RAW = gemmat(), H.gold(rough=.18), H.plain('raw', '#4A4534', .7)
import facets as FC
TONE = np.array([S.lin(c) for c in ('#0A2360','#14459F','#2A78D2','#6DB3F7')])
CUT = -1 if LIT >= 1 else 3.05*(1-LIT)
def facet(name, f, lo, hi, h, k, weight=None, sym=True, r=.0068, angle=9, M=None):
    v, fa = mesh(f, lo, hi, h); C, T = FC.cut(v, fa, f, k, weight, sym); N = FC.normals(C, T); mid = C[T].mean(1); kk = np.clip(.42+.24*N[:,2]-.16*N[:,0]+rng.normal(0,.19,len(T)), 0, .999)*3; i = kk.astype(int); col = TONE[i]*(1-(kk-i))[:,None]+TONE[np.minimum(i+1,3)]*(kk-i)[:,None]
    if M is not None: C = M(C); mid = C[T].mean(1)
    lit = LIT >= 1 if LIT in (0,1) else mid[:,2]+rng.normal(0,.05,len(T)) < 3.05*LIT; lit = np.broadcast_to(lit, (len(T),)); rawc = np.array(S.lin('#1E2C49'))*(1+.55*(kk[:,None]/3-.4)); col = np.where(lit[:,None], col, rawc); o = FC.solid(name, C, T, col, GEM); a = o.data.attributes['tone']; a.data.foreach_set('color', np.c_[col, lit.astype(float)].astype(np.float32).ravel())
    ok = lambda p, q: ((p[2]+q[2])/2 < 3.05*LIT) if 0 < LIT < 1 else LIT >= 1
    print(name, len(T)); return o, FC.wires(name+'w', C, T, GO, r, angle, keep=ok), FC.wires(name+'v', C, T, RAW, r*.8, angle, keep=lambda p, q: not ok(p, q))
toW = lambda p: (np.asarray(p, float)*HS)@HR.T.astype(float)+np.array(HC)
hd, inn, E = head('tall', slim=.10, lids=False)
facet('head', hd, (-.78,-.72,-.50), (.78,.62,1.02), .020, 170, lambda v: (1+3.0*np.exp(-((v-np.array([0,-.5,-.14]))**2).sum(1)/.05))*np.where(v[:,2] > .50, .42, 1.0), M=toW)
from anatomy import grad
def torso():
    rib = cone((0,-.03,1.14), (0,.17,.62), .335, .41); hips = ellipsoid((0,.30,.45), (.43,.41,.43)); nk = cone((0,-.01,1.22), (0,-.04,1.62), .285, .29); sh = mirror_x(ellipsoid((.20,-.09,.98), (.165,.22,.27))); th = mirror_x(at(ellipsoid((0,0,0), (.215,.44,.335)), (.335,.115,.38), rot('x',-14)))
    return sunion(.07, sunion(.12, sunion(.18, rib, hips, nk), sh, ellipsoid((0,-.265,1.12), (.19,.13,.27))), th)
facet('torso', torso(), (-.72,-.72,.02), (.72,.86,1.72), .022, 176, lambda v: 1+.7*(v[:,1] < -.10))
for s in (1,-1):
    arm = union(sunion(.05, cone((.190*s,-.235,.92), (.172*s,-.345,.44), .132, .098), cone((.172*s,-.345,.44), (.165*s,-.350,.13), .098, .088)), ellipsoid((.165*s,-.43,.085), (.122,.185,.085))); arm = sunion(.03, arm, sphere((.165*s,-.36,.12), .05)); facet(f'arm{s}', arm, (min(.0,.36*s),-.66,-.01), (max(.0,.36*s),-.02,1.12), .015, 46, lambda v: 1+1.2*(v[:,2] < .2), sym=False)
    facet(f'foot{s}', cone((.41*s,.10,.085), (.435*s,-.33,.082), .085, .112), (min(.27*s,.57*s),-.47,-.04), (max(.27*s,.57*s),.21,.22), .014, 22, sym=False)
facet('tail', tail(r0=.14, r1=.085), (-.20,-.98,-.01), (1.12,.98,.40), .020, 66, sym=False)
def stone(name, pts, c, nrm, up, d, mat, bez=None, crown=.55):
    """a cut stone: outline points in a plane, a smaller table on top"""
    nrm = np.array(nrm, float); nrm /= np.linalg.norm(nrm); x = np.cross(up, nrm); x /= np.linalg.norm(x); y = np.cross(nrm, x); P = np.array(pts, float); n = len(P); c = np.array(c, float)
    lo = c+P[:,:1]*x+P[:,1:]*y; hi = c+P[:,:1]*x*crown+P[:,1:]*y*crown+nrm*d; back = c-nrm*d*1.2; V_ = np.vstack([lo, hi, back]); F_ = [[i, (i+1)%n, n+(i+1)%n, n+i] for i in range(n)]+[list(range(n, 2*n))]+[[(i+1)%n, i, 2*n] for i in range(n)]
    me = bpy.data.meshes.new(name); me.from_pydata(V_.tolist(), [], F_); me.update(); me.materials.append(mat); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if bez:
        cu = bpy.data.curves.new(name+'b','CURVE'); cu.dimensions = '3D'; cu.bevel_depth = bez; cu.bevel_resolution = 2; s = cu.splines.new('POLY'); s.points.add(n-1); s.use_cyclic_u = True
        for p, w in zip(s.points, lo): p.co = (*w, 1)
        cu.materials.append(GO); ob = bpy.data.objects.new(name+'b', cu); bpy.context.scene.collection.objects.link(ob); return o, ob
    return o,
citr = H.plain('citrine', '#F2B233', .06, 1.0, .25, emit=.35); nav = H.plain('navy', '#070F22', .08, 1.0)
from anatomy import grad
def onface(P, lift=.026):
    p = np.asarray(P, np.float32).copy()
    for _ in range(10): d = hd(p); p[:,1] += d*.9
    return toW(p+np.array([0,-lift,0]))
def wire(P, r, mat):
    cu = bpy.data.curves.new('w','CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True; sp = cu.splines.new('POLY'); sp.points.add(len(P)-1)
    for a, p in zip(sp.points, P): a.co = (*p, 1)
    cu.materials.append(mat); o = bpy.data.objects.new('w', cu); bpy.context.scene.collection.objects.link(o)
full = LIT >= 1; MET = GO if full else RAW; eyem = citr if full else H.plain('shut', '#142341', .6)
for s in (1,-1):
    out = np.array([(-.150,-.030),(-.105,.080),(-.010,.136),(.095,.128),(.190,.062),(.128,-.062),(.028,-.118),(-.080,-.100)])*[s,1]; out = out if s > 0 else out[::-1]
    c = np.array([.232*s,-.425,.045]); n = np.array([.46*s,-1,.04]); n = n/np.linalg.norm(n); stone(f'bez{s}', out*1.17+[[.004*s,.006]], toW(c), HR@V(*n), HR@V(0,0,1), .022, nav, .0095 if full else None, .93)
    stone(f'eye{s}', out*.93, toW(c+n*.020), HR@V(*n), HR@V(0,0,1), .040, eyem, None, .66)
    if full:
        stone(f'pu{s}', [(math.cos(a)*.058, math.sin(a)*.082) for a in np.linspace(0,2*np.pi,9)[:-1]], toW(c+n*.059), HR@V(*n), HR@V(0,0,1), .008, nav, None, .85)
        stone(f'gl{s}', [(math.cos(a)*.021, math.sin(a)*.021) for a in np.linspace(0,2*np.pi,6)[:-1]], toW(c+n*.068+np.array([-.026,0,.036])), HR@V(*n), HR@V(0,0,1), .004, H.plain('gl', '#FFFFFF', .2, emit=.6), None, .9)
stone('nose', [(-.066,.028),(.066,.028),(.018,-.040),(-.018,-.040)], toW((0,-.618,-.078)), HR@V(0,-1,.25), HR@V(0,0,1), .024, citr if full else nav, .007 if full else None)
wire(onface([(0,-.7,-.125),(0,-.7,-.185)]), .0085, MET)
for s in (1,-1): wire(onface(spline([(0,-.7,-.185),(.045*s,-.7,-.222),(.10*s,-.7,-.216),(.138*s,-.7,-.176)], 12)), .0085, MET)
bpy.ops.mesh.primitive_torus_add(major_segments=22, minor_segments=5, major_radius=.335, minor_radius=.036, location=(0,-.045,1.425), rotation=(math.radians(-10),0,0)); bpy.context.object.data.materials.append(MET)
sun = [(math.cos(a)*.125, math.sin(a)*.125) for a in np.linspace(0, 2*np.pi, 13)[:-1]]; stone('sun', sun, (0,-.445,1.225), (0,-1,.18), (0,0,1), .040, citr if full else eyem, .012 if full else None, .62)
S.stage((.05,-.02,1.40), 9.8, az=-24, el=7, lens=85, size=(450,560) if q else (1000,1240), spp=48 if q else 160, floor=False, exposure=-.1)
S.light('AREA', (-3.2,3.2,3.4), (0,0,1.4), 380, 1.6, (.55,.75,1)); S.light('AREA', (3.8,1.6,1.6), (0,0,1.2), 420, 1.0, (1,.78,.42)); S.light('AREA', (-.6,-6,4.6), (0,0,1.6), 170, .8, (1,1,1))
print('tris', S.tris()); out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
