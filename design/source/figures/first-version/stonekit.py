"""Cut stone, reusable: every animal and thing is a group of facets, gold wires and set stones that can be placed anywhere."""
import math, numpy as np, bpy, studio as S, shaders as H, facets as FC
from sdf import *; from anatomy import *; import creature as K
TONES = ('#0A2360','#14459F','#2A78D2','#6DB3F7')
class Kit:
    def __init__(s, lit=1.0, seed=11, top=3.05):
        s.lit, s.top, s.rng, s.out = lit, top, np.random.default_rng(seed), []
        s.gem = s._gem(); s.go = H.gold(rough=.18); s.raw = H.plain('raw', '#4A4534', .7); s.citr = H.plain('citrine', '#F2B233', .06, 1.0, .25, emit=.35); s.nav = H.plain('navy', '#070F22', .08, 1.0); s.shut = H.plain('shut', '#142341', .6); s.white = H.plain('gl', '#FFFFFF', .2, emit=.6)
    def _gem(s):
        m, nt, b = H.new('lapis'); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'tone'; H.L(nt, a.outputs['Color'], b.inputs['Base Color']); b.inputs['Coat Roughness'].default_value = .03; b.inputs['IOR'].default_value = 1.6
        for lo, hi, to in ((.62,.13,'Roughness'),(.0,.9,'Coat Weight'),(.0,.30,'Metallic')):
            r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value = lo; r.inputs[4].default_value = hi; H.L(nt, a.outputs['Alpha'], r.inputs[0]); H.L(nt, r.outputs[0], b.inputs[to])
        return m
    full = property(lambda s: s.lit >= 1)
    metal = property(lambda s: s.go if s.lit >= 1 else s.raw)
    def add(s, *o): s.out += [x for x in o if x is not None]; return o[0]
    def group(s, name, loc=(0,0,0), scale=1.0, rot_=(0,0,0), parent=None):
        """everything made since the last group hangs on one empty"""
        r = S.empty(name, parent)
        for o in s.out: o.parent = r
        s.out = []; r.location = loc; r.scale = (scale,)*3 if not hasattr(scale, '__len__') else scale; r.rotation_euler = tuple(math.radians(a) for a in rot_); return r
    def facet(s, name, f, lo, hi, h, k, weight=None, sym=True, r=.0068, angle=9, M=None, tones=TONES, mat=None, wire=None, lit=None):
        v, fa = mesh(f, lo, hi, h); C, T = FC.cut(v, fa, f, k, weight, sym); return s.lay(name, C, T, r, angle, M, tones, mat, wire, lit)
    def lay(s, name, C, T, r=.0068, angle=9, M=None, tones=TONES, mat=None, wire=None, lit=None, jitter=.19):
        TONE = np.array([S.lin(c) for c in tones]); N = FC.normals(C, T); kk = np.clip(.42+.24*N[:,2]-.16*N[:,0]+s.rng.normal(0, jitter, len(T)), 0, .999)*(len(TONE)-1); i = kk.astype(int); col = TONE[i]*(1-(kk-i))[:,None]+TONE[np.minimum(i+1, len(TONE)-1)]*(kk-i)[:,None]
        if M is not None: C = M(C)
        mid = C[T].mean(1); L = s.lit if lit is None else lit; on = np.full(len(T), L >= 1) if L in (0,1) else mid[:,2]+s.rng.normal(0,.05,len(T)) < s.top*L
        col = np.where(on[:,None], col, np.array(S.lin('#1E2C49'))*(1+.55*(kk[:,None]/max(1,len(TONE)-1)-.4))); o = FC.solid(name, C, T, col, mat or s.gem); a = o.data.attributes['tone']; a.data.foreach_set('color', np.c_[col, on.astype(float)].astype(np.float32).ravel())
        ok = lambda p, q: ((p[2]+q[2])/2 < s.top*L) if 0 < L < 1 else L >= 1
        s.add(o)
        if wire is not False:
            if L > 0: s.add(FC.wires(name+'w', C, T, wire or s.go, r, angle, keep=ok))
            if L < 1: s.add(FC.wires(name+'v', C, T, s.raw, r*.8, angle, keep=lambda p, q: not ok(p, q)))
        return o
    def stone(s, name, pts, c, nrm, up, d, mat, bez=None, crown=.55):
        nrm = np.array(nrm, float); nrm /= np.linalg.norm(nrm); x = np.cross(up, nrm); x /= np.linalg.norm(x); y = np.cross(nrm, x); P = np.array(pts, float); n = len(P); c = np.array(c, float)
        lo = c+P[:,:1]*x+P[:,1:]*y; hi = c+P[:,:1]*x*crown+P[:,1:]*y*crown+nrm*d; back = c-nrm*d*1.2; V_ = np.vstack([lo, hi, back]); F_ = [[i, (i+1)%n, n+(i+1)%n, n+i] for i in range(n)]+[list(range(n, 2*n))]+[[(i+1)%n, i, 2*n] for i in range(n)]
        me = bpy.data.meshes.new(name); me.from_pydata(V_.tolist(), [], F_); me.update(); me.materials.append(mat); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); s.add(o)
        if bez: s.line([*lo, lo[0]], bez, s.go, name+'b')
        return o
    def line(s, P, r, mat=None, name='w', sides=6, taper=1.0):
        """a round wire through the points, as a plain mesh"""
        P = np.asarray(P, float); n = len(P); d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); closed = np.linalg.norm(P[0]-P[-1]) < 1e-6
        if closed: t = P[1]-P[-2]; d[0] = d[-1] = t/np.linalg.norm(t)
        u = np.cross(d[0], [0,0,1] if abs(d[0][2]) < .9 else [1,0,0]); u /= np.linalg.norm(u); V_ = []; q = np.linspace(0, 2*np.pi, sides+1)[:-1]
        for i in range(n):
            u = u-d[i]*(u@d[i]); u /= np.linalg.norm(u); w = np.cross(d[i], u); R = r*(1-(1-taper)*i/max(1,n-1)); V_ += [(P[i]+R*(math.cos(a)*u+math.sin(a)*w)).tolist() for a in q]
        F_ = [[i*sides+j, i*sides+(j+1)%sides, (i+1)*sides+(j+1)%sides, (i+1)*sides+j] for i in range(n-1) for j in range(sides)]
        if not closed: F_ += [list(range(sides))[::-1], list(range((n-1)*sides, n*sides))]
        me = bpy.data.meshes.new(name); me.from_pydata(V_, [], F_); me.update(); me.materials.append(mat or s.go); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return s.add(o)
    def ring(s, c, R, r, mat=None, tilt=(0,0), n=28, name='ring', sides=6):
        a = np.linspace(0, 2*np.pi, n+1); P = np.stack([np.cos(a)*R, np.sin(a)*R, a*0], -1)@(rot('x',tilt[0])@rot('y',tilt[1])).T+np.array(c, float); P[-1] = P[0]; return s.line(P, r, mat, name, sides)
    def eyes(s, cx, cy, cz, k, toW, HR, yaw=.46, bezr=.0095, look=(0,0), pup=(.060,.082), lid=1.0):
        full = s.full
        for d in (1,-1):
            out = np.array([(-.150,-.030),(-.105,.080),(-.010,.136),(.095,.128),(.190,.062),(.128,-.062),(.028,-.118),(-.080,-.100)]); out[:,1] = np.where(out[:,1] > 0, out[:,1]*lid, out[:,1]); out = out*k*[d,1]; out = out if d > 0 else out[::-1]; c = np.array([cx*d, cy, cz]); n = np.array([yaw*d,-1,.04]); n = n/np.linalg.norm(n); l = np.array([look[0], 0, look[1]])*k
            s.stone(f'bez{d}', out*1.17, toW(c), HR@V(*n), HR@V(0,0,1), .022*k, s.nav, bezr*k if full else None, .93); s.stone(f'eye{d}', out*.93, toW(c+n*.020*k), HR@V(*n), HR@V(0,0,1), .040*k, s.citr if full else s.shut, None, .66)
            if full: s.stone(f'pu{d}', [(math.cos(a)*pup[0]*k, math.sin(a)*pup[1]*k) for a in np.linspace(0,2*np.pi,9)[:-1]], toW(c+n*.059*k+l), HR@V(*n), HR@V(0,0,1), .008*k, s.nav, None, .85); s.stone(f'gl{d}', [(math.cos(a)*.021*k, math.sin(a)*.021*k) for a in np.linspace(0,2*np.pi,6)[:-1]], toW(c+n*.068*k+l+np.array([-.026*k,0,.036*k])), HR@V(*n), HR@V(0,0,1), .004*k, s.white, None, .9)
    def coin(s, c, R, n=12, nrm=(0,-1,.18), up=(0,0,1), d=.04, bez=.012, crown=.62, name='sun', mat=None):
        return s.stone(name, [(math.cos(a)*R, math.sin(a)*R) for a in np.linspace(0, 2*np.pi, n+1)[:-1]], c, nrm, up, d, mat or (s.citr if s.full else s.shut), bez if s.full else None, crown)
    def box(s, name, c, h, bevel=.0, r=.011, tones=('#0A1B40','#102A5E','#173A7C'), wire=None, mat=None, split=1):
        """a block with polished sides and gold edges"""
        c, h = np.array(c, float), np.array(h, float); C = np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)], float)*h+c; Q = [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; T = np.array([t for q in Q for t in ((q[0],q[1],q[2]),(q[0],q[2],q[3]))])
        return s.lay(name, C, T, r, 9, None, tones, mat, wire, 1, 0)
# ------------------------------------------------------------ the cat, sitting and asleep
def cat_head(K_, HC, HS, HR, awake=True, n=170):
    toW = lambda p: (np.asarray(p, float)*HS)@HR.T.astype(float)+np.array(HC); hd, inn, E = head('tall', slim=.10, lids=False)
    K_.facet('head', hd, (-.78,-.72,-.50), (.78,.62,1.02), .020, n, lambda v: (1+3.0*np.exp(-((v-np.array([0,-.5,-.14]))**2).sum(1)/.05))*np.where(v[:,2] > .50, .42, 1.0), M=toW)
    def onface(P, lift=.026):
        p = np.asarray(P, np.float32).copy()
        for _ in range(10): d = hd(p); p[:,1] += d*.9
        return toW(p+np.array([0,-lift,0]))
    met = K_.metal; full = K_.full
    if awake: K_.eyes(.232, -.425, .045, 1.0, toW, HR)
    else:
        for d in (1,-1): K_.line(onface(spline([(.085*d,-.6,.050),(.150*d,-.6,-.012),(.235*d,-.6,-.026),(.320*d,-.6,.006),(.372*d,-.6,.062)], 14), .030), .0135, met, 'lid'); [K_.line(onface([(x*d,-.6,z),(x*d+.030*d,-.6,z-.052)], .030), .0085, met, 'lash') for x, z in ((.225,-.028),(.300,-.006))]
    K_.stone('nose', [(-.066,.028),(.066,.028),(.018,-.040),(-.018,-.040)], toW((0,-.618,-.078)), HR@V(0,-1,.25), HR@V(0,0,1), .024, K_.citr if full else K_.nav, .007 if full else None)
    K_.line(onface([(0,-.7,-.125),(0,-.7,-.185)]), .0085, met)
    for d in (1,-1): K_.line(onface(spline([(0,-.7,-.185),(.045*d,-.7,-.222),(.10*d,-.7,-.216),(.138*d,-.7,-.176)], 12)), .0085, met)
    return toW
def cat_sit(K_, detail=1.0):
    k = lambda n: max(12, int(n*detail)); HR = rot('z',-14)@rot('x',2); cat_head(K_, (0,-.12,1.86), 1.10, HR, True, k(170))
    rib = cone((0,-.03,1.14), (0,.17,.62), .335, .41); hips = ellipsoid((0,.30,.45), (.43,.41,.43)); nk = cone((0,-.01,1.22), (0,-.04,1.62), .285, .29); sh = mirror_x(ellipsoid((.20,-.09,.98), (.165,.22,.27))); th = mirror_x(at(ellipsoid((0,0,0), (.215,.44,.335)), (.335,.115,.38), rot('x',-14)))
    K_.facet('torso', sunion(.07, sunion(.12, sunion(.18, rib, hips, nk), sh, ellipsoid((0,-.265,1.12), (.19,.13,.27))), th), (-.72,-.72,.02), (.72,.86,1.72), .022, k(176), lambda v: 1+.7*(v[:,1] < -.10))
    for d in (1,-1):
        arm = union(sunion(.05, cone((.190*d,-.235,.92), (.172*d,-.345,.44), .132, .098), cone((.172*d,-.345,.44), (.165*d,-.350,.13), .098, .088)), ellipsoid((.165*d,-.43,.085), (.122,.185,.085))); arm = sunion(.03, arm, sphere((.165*d,-.36,.12), .05))
        K_.facet(f'arm{d}', arm, (min(.0,.36*d),-.66,-.01), (max(.0,.36*d),-.02,1.12), .015, k(46), lambda v: 1+1.2*(v[:,2] < .2), sym=False); K_.facet(f'foot{d}', cone((.41*d,.10,.085), (.435*d,-.33,.082), .085, .112), (min(.27*d,.57*d),-.47,-.04), (max(.27*d,.57*d),.21,.22), .014, k(22), sym=False)
    K_.facet('tail', tail(r0=.14, r1=.085), (-.20,-.98,-.01), (1.12,.98,.40), .020, k(66), sym=False); K_.ring((0,-.045,1.425), .335, .036, K_.metal, (-10,0), 22, 'collar', 5); K_.coin((0,-.445,1.225), .125)
def cat_sleep(K_, detail=1.0):
    """curled up, the head on the paws, the tail round the front"""
    k = lambda n: max(12, int(n*detail)); HR = rot('z',-16)@rot('y',-9)@rot('x',14); cat_head(K_, (-.50,-.32,.56), 1.0, HR, False, k(150))
    body = ellipsoid((.12,.14,.40), (.84,.58,.40)); hip = ellipsoid((.52,.04,.39), (.42,.50,.385)); sh = ellipsoid((-.30,.10,.37), (.42,.44,.36))
    K_.facet('body', sunion(.20, body, hip, sh), (-.95,-.70,-.02), (1.12,.86,.92), .024, k(150), sym=False)
    K_.facet('paw', union(ellipsoid((-.18,-.62,.085), (.22,.125,.085)), ellipsoid((-.52,-.78,.075), (.21,.120,.080))), (-.78,-.94,-.02), (.08,-.46,.2), .014, k(34), sym=False)
    t = spline([(.86,.24,.17),(1.03,-.18,.12),(.86,-.56,.11),(.50,-.80,.105),(.12,-.94,.10),(-.20,-1.02,.095)], 40); r = np.linspace(.125,.080,len(t)); K_.facet('tail', tube(t, r), (-.36,-1.16,-.02), (1.20,.42,.34), .018, k(58), sym=False); K_.coin((-.16,-.755,.215), .095, nrm=(-.1,-1,.5))

# ------------------------------------------------------------ the Nemwer bull and the rabbit
def bull(K_, sun=True, detail=1.0, yaw=-10, only=None):
    import bull as X; k = lambda n: max(12, int(n*detail)); HC = X.HC; HR = rot('z',yaw); toW = lambda p: np.asarray(p, float)@HR.T.astype(float)+np.array(HC)
    if only != 'sun':
        top = ellipsoid((0,.02,.10), (.40,.36,.34)); muz = ellipsoid((0,-.30,-.40), (.275,.235,.215)); mid = cone((0,-.02,.02), (0,-.25,-.32), .33, .245); brow = mirror_x(sphere((.20,-.20,.10), .17)); poll = ellipsoid((0,.05,.38), (.30,.22,.16)); hd = sunion(.08, sunion(.10, top, mid, brow), muz, poll)
        K_.facet('head', hd, (-.55,-.72,-.72), (.55,.50,.66), .020, k(150), lambda v: 1+.9*(v[:,1] < -.2), M=toW); e, _ = K.leaf_ear((.72,.06,.17), .37, .165, 97, -10, 0, cup=1.0, t0=.075, t1=.035); t = X.horn_curve(); n = len(t); r = np.maximum(.185*(1-np.linspace(0,1,n)**2.2)**.85, .020)
        for d in (1,-1): m_ = lambda f, d=d: (f if d > 0 else flip_x(f)); K_.facet(f'ear{d}', m_(e), (min(.2*d,1.2*d),-.30,-.15), (max(.2*d,1.2*d),.40,.45), .018, k(20), sym=False, M=toW); K_.facet(f'horn{d}', m_(tube(t, r)), (min(-.2*d,1.2*d),-.30,.15), (max(-.2*d,1.2*d),.40,1.75), .022, k(40), sym=False, M=toW)
        trunk = cone((0,-.02,1.02), (0,1.02,.96), .52, .50); belly = ellipsoid((0,.52,.86), (.53,.78,.46)); hump = ellipsoid((0,.02,1.32), (.33,.40,.30)); neck = cone((0,.02,1.20), (0,-.48,1.60), .42, .32); dew = ellipsoid((0,-.36,1.10), (.15,.24,.40)); K_.facet('trunk', sunion(.10, sunion(.16, trunk, belly, hump, neck), dew), (-.75,-1.0,.25), (.75,1.75,2.15), .028, k(190))
        for d in (1,-1):
            for y0,y1,r0,w in ((-.06,-.12,.235,'f'),(1.05,1.09,.27,'b')): K_.facet(f'leg{w}{d}', inter(union(cone((.27*d,y0,.86), (.268*d,y1,.20), r0, .150), cone((.268*d,y1,.13), (.268*d,y1,.02), .160, .175)), lambda p: -p[...,2]), (min(0,.6*d),y0-.36,-.02), (max(0,.6*d),y0+.36,1.18), .022, k(34), sym=False)
        tt = spline(X.TAIL, 24); K_.facet('tail', union(tube(tt, np.linspace(.080,.050,len(tt))), ellipsoid((.225,1.60,.36), (.10,.10,.19))), (-.2,1.3,.1), (.45,1.9,1.3), .018, k(34), sym=False); K_.eyes(.222, -.350, .075, .86, toW, HR, pup=(.082,.084), lid=.72)
        for d in (1,-1): K_.stone(f'nos{d}', [(-.050,.0),(-.01,.034),(.045,.018),(.03,-.030),(-.02,-.034)], toW((.115*d,-.545,-.365)), HR@V(.2*d,-1,.1), HR@V(0,0,1), .012, K_.nav, .006 if K_.full else None)
    if sun or only == 'sun': K_.coin(toW((0,-.02,1.05)), .440, 18, HR@V(0,-1,0), HR@V(0,0,1), .095, .017, .68)
def rabbit(K_, detail=1.0):
    import rabbit as X; k = lambda n: max(12, int(n*detail)); HC = X.H; HS = 1.06; HR = rot('z',-14)@rot('x',2); toW = lambda p: (np.asarray(p, float)*HS)@HR.T.astype(float)+np.array(HC); skull = ellipsoid((0,0,0), (.43,.42,.385)); ch = mirror_x(sphere((.17,-.20,-.11), .225)); muz = mirror_x(ellipsoid((.072,-.385,-.120), (.105,.095,.088))); hd = sunion(.08, sunion(.14, skull, ch), muz)
    K_.facet('head', hd, (-.55,-.60,-.50), (.55,.52,.50), .018, k(120), lambda v: 1+1.6*np.exp(-((v-np.array([0,-.42,-.12]))**2).sum(1)/.04), M=toW); e, _ = K.leaf_ear(**{**X.EAR, 't0':.085, 't1':.040})
    for d in (1,-1): K_.facet(f'ear{d}', e if d > 0 else flip_x(e), (min(-.1*d,.6*d),-.35,.1), (max(-.1*d,.6*d),.45,1.5), .018, k(34), sym=False, M=toW)
    b = cone((0,-.02,.92), (0,.17,.50), .335, .50); hau = mirror_x(ellipsoid((.315,.10,.40), (.265,.44,.39))); K_.facet('torso', sunion(.09, b, hau), (-.72,-.72,-.02), (.72,.90,1.35), .022, k(150))
    for d in (1,-1): K_.facet(f'arm{d}', union(cone((.170*d,-.26,.82), (.140*d,-.38,.12), .125, .095), ellipsoid((.140*d,-.44,.080), (.105,.155,.080))), (min(0,.36*d),-.66,-.02), (max(0,.36*d),0,1.0), .015, k(38), sym=False); K_.facet(f'foot{d}', ellipsoid((.375*d,-.32,.080), (.130,.330,.082)), (min(.2*d,.55*d),-.70,-.02), (max(.2*d,.55*d),.06,.2), .014, k(24), sym=False)
    K_.facet('tail', sphere((0,.68,.34), .175), (-.2,.45,.12), (.2,.9,.55), .016, k(24), sym=False); K_.eyes(.222, -.330, .045, .84, toW, HR, yaw=.62); K_.stone('nose', [(-.050,.022),(.050,.022),(.014,-.032),(-.014,-.032)], toW((0,-.505,-.075)), HR@V(0,-1,.25), HR@V(0,0,1), .018, K_.citr if K_.full else K_.nav, .006 if K_.full else None)
    K_.ring((0,-.075,1.02), .350, .034, K_.metal, (-8,0), 22, 'collar', 5); K_.coin((0,-.46,.86), .105, nrm=(0,-1,.14), d=.034, bez=.010)
