"""An animal cell, cut open, in cut stone and gold: python s_cell.py [q] out.png
True arrangement, simplified shapes. The double row of beads on the rim stands for the double layer of the membrane."""
import sys, time, math; import studio as S
from stonekit import *
from s_box import gem, lathe, NIGHT, RUBY, VIO, IVO
from scipy.spatial import Delaunay
RX, RY, RZ, RIM = 1.62, 1.30, .86, .125
LEAF = ('#0A5A4E','#0F8A73','#38B79C','#9BE3D0'); LAP = ('#123C8C','#2A78D2','#5FA9F2','#A9D4FF'); FLOOR = ('#0A1A40','#0F2857','#173B7A'); EMB = ('#7E1F14','#C2452D','#E8694B'); LIL = ('#8E74DA','#B9A5F2','#DDD0FF')
ICO = np.array([(0,0,1),(.894,0,.447),(.276,.851,.447),(-.724,.526,.447),(-.724,-.526,.447),(.276,-.851,.447),(.724,.526,-.447),(-.276,.851,-.447),(-.894,0,-.447),(-.276,-.851,-.447),(.724,-.526,-.447),(0,0,-1)])
IF = np.array([(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(6,7,2),(7,8,3),(8,9,4),(9,10,5),(10,6,1),(11,7,6),(11,8,7),(11,9,8),(11,10,9),(11,6,10)])
class Pairs:
    """the same shade for both halves of a four-sided facet"""
    def __init__(s, g): s.g = g
    def normal(s, m, d, n): return np.repeat(s.g.normal(m, d, n//2+1), 2)[:n]
def quads(K_, name, C, Q, r=.007, tones=LAP, mat=None, wire=None, jitter=.14, angle=9):
    g = K_.rng; K_.rng = Pairs(g); T = np.array([t for a,b,c,d in Q for t in ((a,b,c),(a,c,d))]); o = K_.lay(name, np.array(C, float), T, r, angle, None, tones, mat, wire, 1, jitter); K_.rng = g; return o
def beads(K_, name, P, r, mat, ico=True):
    """many small balls in one mesh"""
    if hasattr(K_, 'beads'): return K_.beads(name, P, r, mat)
    V_, F_ = [], []
    for p in P: o = len(V_); V_ += (np.asarray(p)+ICO*r).tolist(); F_ += [[o+j for j in t] for t in IF]
    me = bpy.data.meshes.new(name); me.from_pydata(V_, [], F_); me.update(); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return K_.add(o)
def zip_rings(a, b, na, nb):
    """triangles between two rings with different numbers of points"""
    T, i, j = [], 0, 0
    while i < na or j < nb:
        if j >= nb or (i < na and (i+1)/na <= (j+1)/nb): T.append((a+i%na, b+j%nb, a+(i+1)%na)); i += 1
        else: T.append((a+i%na, b+j%nb, b+(j+1)%nb)); j += 1
    return T
def bowl(K_, name, ring, levels, r=.008, tones=TONES, mat=None, wire=None, seed=3, wob=.0):
    """a cut stone bowl: ring(n, inset, turn) gives an outline, levels = (points, inset, z)"""
    g = np.random.default_rng(seed); C, st = [], []
    for k, (n, ins, z) in enumerate(levels):
        P = ring(n, ins, .5*(k%2)); j = np.zeros((n,3)) if k == 0 else g.normal(0, wob, (n,3)); st.append((len(C), n)); C += (np.c_[P, np.full(n, z)]+j).tolist()
    T = [t for (a,na),(b,nb) in zip(st, st[1:]) for t in zip_rings(a, b, na, nb)]; a, n = st[-1]; C.append(np.mean(C[a:a+n], 0).tolist()); T += [(a+i, len(C)-1, a+(i+1)%n) for i in range(n)]
    return K_.lay(name, np.array(C), np.array(T), r, 9, None, tones, mat, wire, 1)
def band(K_, name, A, B, tones, mat=None, wire=False, jitter=.10, step=1):
    n = len(A); return quads(K_, name, list(A)+list(B), [(i, (i+1)%n, n+(i+1)%n, n+i) for i in range(n)], .006, tones, mat, wire, jitter)
def sweep(K_, name, P, prof, tones, mat=None, wide=None, r=.007, wire=None, angle=9, jitter=.14):
    """a bar with a bevelled section along a path; prof = (across, up) going round"""
    P = np.asarray(P, float); n, m = len(P), len(prof); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); N = np.c_[-d[:,1], d[:,0], d[:,0]*0]; w = np.ones(n) if wide is None else wide
    C = [P[i]+N[i]*a*w[i]+np.array([0,0,u]) for i in range(n) for a, u in prof]; Q = [(i*m+j, (i+1)*m+j, (i+1)*m+(j+1)%m, i*m+(j+1)%m) for i in range(n-1) for j in range(m)]
    o = quads(K_, name, C, Q, r, tones, mat, wire, jitter, angle)
    for e, rev in ((0,False),(n-1,True)): c = [C[e*m+j] for j in range(m)]; T = [(0,j,j+1) if not rev else (0,j+1,j) for j in range(1,m-1)]; K_.lay(f'{name}e{e}', np.array(c), np.array(T), r, 9, None, tones, mat, wire, 1, 0)
    return o
def ell(n, ins, turn, wob=True):
    a = 2*np.pi*(np.arange(n)+turn)/n; k = 1+(.018*np.sin(2*a+.5)+.012*np.sin(3*a+1.1)); return np.c_[np.cos(a)*(RX-ins)*k, np.sin(a)*(RY-ins)*k]
def stad(L, R):
    def f(n, ins, turn):
        r = R-ins; per = 4*L+2*np.pi*r; s = per*((np.arange(n)+turn)/n); out = []
        for q in s:
            if q < 2*L: out.append((-L+q, -r))
            elif q < 2*L+np.pi*r: t = (q-2*L)/r-np.pi/2; out.append((L+r*np.cos(t), r*np.sin(t)))
            elif q < 4*L+np.pi*r: out.append((L-(q-2*L-np.pi*r), r))
            else: t = (q-4*L-np.pi*r)/r+np.pi/2; out.append((-L+r*np.cos(t), r*np.sin(t)))
        return np.array(out)
    return f
def z0(P, z): return np.c_[P, np.full(len(P), z)]
def closed(P): return np.vstack([P, P[:1]])
def walk(P, step):
    """points at equal distances along a closed line"""
    Q = closed(P); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; n = int(s[-1]/step); t = np.arange(n)*s[-1]/n; return np.c_[np.interp(t, s, Q[:,0]), np.interp(t, s, Q[:,1])]
def membrane(K_, N):
    bowl(K_, 'wall', ell, [(44,0,0),(40,.03,-.17),(32,.15,-.40),(22,.42,-.62),(12,.85,-.80)], r=.009, seed=5, wob=.012)
    o, i = ell(160,.0,0), ell(160,RIM,0); band(K_, 'rim', z0(o,0), z0(i,0), ('#1A4FA8','#2A78D2','#4F9AE8'), jitter=.03); band(K_, 'inner', z0(ell(56,RIM,0),0), z0(ell(56,RIM+.03,0),-.17), TONES, wire=None)
    pearl = K_.go
    for ins in (.026, RIM-.026): beads(K_, f'lip{ins}', z0(walk(ell(400,ins,0), .060), .012), .0265, pearl)
    N['cell_membrane'] = K_.group('cell_membrane')
def floorstone():
    """polished, but quiet: no bright mirror patches behind the parts"""
    m = gem('floor', .42, 0); b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Coat Weight'].default_value = .25; b.inputs['Coat Roughness'].default_value = .30; b.inputs['Specular IOR Level'].default_value = .30; return m
def cytoplasm(K_, N, top=-.135):
    g = np.random.default_rng(8); P = g.uniform(-1, 1, (6000,2)); P = P[(P**2).sum(1) < .985]; C = P[g.choice(len(P), 120, replace=False)]
    for _ in range(25): a = np.argmin(((P[:,None]-C[None])**2).sum(-1), 1); C = np.array([P[a == k].mean(0) if (a == k).any() else C[k] for k in range(len(C))])
    e = ell(56, RIM+.028, 0); C = np.vstack([C*.94*np.array([RX-RIM,RY-RIM]), e]); T = Delaunay(C).simplices; z = np.r_[top+g.normal(0,.016,120), np.full(56, top)]; K_.lay('floor', np.c_[C, z], T, .003, 9, None, FLOOR, floorstone(), False, 1, .20); N['cytoplasm'] = K_.group('cytoplasm')
def nucleus(K_, N, c=(-.42,.14,.02), R=.52):
    c = np.array(c); n = np.array([.52,-.34,.78]); n /= np.linalg.norm(n); d = .15; rr = math.sqrt(R*R-d*d); x = np.cross([0,0,1], n); x /= np.linalg.norm(x); y = np.cross(n, x); F = lambda Q: c+n*d+Q[:,:1]*x+Q[:,1:2]*y+Q[:,2:]*n
    a = lambda m, t=0: 2*np.pi*(np.arange(m)+t)/m; circ = lambda m, r, h=0, t=0: np.c_[np.cos(a(m,t))*r, np.sin(a(m,t))*r, np.full(m,h)]
    th0 = math.acos(d/R); C, st, g = [], [], np.random.default_rng(2)
    for k, (m, th) in enumerate(((26,th0),(26,th0+.30),(24,th0+.62),(19,th0+.96),(13,th0+1.32),(6,th0+1.66))):
        P = np.c_[np.cos(a(m,.5*(k%2)))*R*math.sin(th), np.sin(a(m,.5*(k%2)))*R*math.sin(th), np.full(m, R*math.cos(th)-d)]
        if k: P = P+g.normal(0,.014,P.shape); P = P+np.array([0,0,d]); P = P/np.linalg.norm(P, axis=1, keepdims=True)*R-np.array([0,0,d])
        st.append((len(C), m)); C += P.tolist()
    T = [t for (p,np_),(q,nq) in zip(st, st[1:]) for t in zip_rings(p, q, np_, nq)]; p, m = st[-1]; C.append([0,0,-R-d]); T += [(p+i, len(C)-1, p+(i+1)%m) for i in range(m)]
    K_.lay('shell', F(np.array(C)), np.array(T), .0075, 9, None, VIO, gem('violet', .10, .10), None, 1)
    w = .062; band(K_, 'nrim', F(circ(64,rr)), F(circ(64,rr-w)), ('#5A3FB0','#7656C9','#9C80E6'), gem('violet2', .12, .10), False, .03); band(K_, 'nin', F(circ(32,rr-w)), F(circ(32,rr-w-.01,-.05)), VIO, gem('violet3', .14, .08), False)
    for r_ in (rr, rr-w): K_.line(closed(F(circ(64, r_, .004))), .0125, K_.go, 'nring')
    g = np.random.default_rng(9); m = 46; P = g.uniform(-1,1,(3000,2)); P = P[(P**2).sum(1) < .97]; Q = P[g.choice(len(P), m, replace=False)]
    for _ in range(25): q = np.argmin(((P[:,None]-Q[None])**2).sum(-1), 1); Q = np.array([P[q == k].mean(0) for k in range(m)])
    e = circ(32, rr-w-.008)[:,:2]; Q = np.vstack([Q*(rr-w)*.92, e]); K_.lay('plasm', F(np.c_[Q, np.r_[-.045+g.normal(0,.010,m), np.full(32,-.048)]]), Delaunay(Q).simplices, .003, 9, None, LIL, gem('lilac', .16, .06), False, 1, .18)
    N['nucleus'] = K_.group('nucleus')
    o = F(np.array([[-.07,.03,.03]]))[0]; f = sphere(tuple(o), .150); K_.facet('ball', f, tuple(o-.18), tuple(o+.18), .012, 26, sym=False, r=.0062, tones=('#2E1D6E','#4A33A0','#7656C9'), mat=gem('deep', .08, .10)); N['nucleolus'] = K_.group('nucleolus')
    t = np.linspace(0, 6*np.pi, 420); k = .292+.060*np.sin(2.3333*t+.4)+.034*np.sin(5.6667*t+1.9)+.020*np.sin(9.3333*t); th = t+.16*np.sin(3.6667*t); q = np.c_[np.cos(th)*k, np.sin(th)*k, -.030+.012*np.sin(4.3333*t)]; q[-1] = q[0]; K_.line(F(q), .0070, K_.go, 'dna', 5); N['dna'] = K_.group('dna')
def er(K_, N, c=(-.42,.14)):
    arc = lambda r, a, b, m: [(c[0]+r*math.cos(t), c[1]+r*.985*math.sin(t)) for t in np.radians(np.linspace(a, b, m))]
    def turn(r0, r1, a, s, m=5):
        rm, h = (r0+r1)/2, abs(r1-r0)/2; ct = np.array([c[0]+rm*math.cos(math.radians(a)), c[1]+rm*.985*math.sin(math.radians(a))]); u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); v = np.array([-u[1], u[0]])*s; k = -1 if r0 < r1 else 1
        return [tuple(ct+h*(u*k*math.cos(q)+v*math.sin(q))) for q in np.linspace(0, np.pi, m+2)[1:-1]]
    r1, r2, r3 = .655, .790, .925; P = arc(r1,-152,58,19)+turn(r1,r2,58,1)+arc(r2,58,-140,19)+turn(r2,r3,-140,-1)+arc(r3,-140,34,18); h = np.interp(np.arange(len(P)), [0, len(P)-1], [.20,.135]); P = np.array([(x,y,0) for x,y in P])
    w = .034; top = lambda i: h[i]; d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); Nn = np.c_[-d[:,1], d[:,0], d[:,0]*0]; prof = lambda i: [(-w,-.15),(-w,h[i]-.030),(-w*.42,h[i]),(w*.42,h[i]),(w,h[i]-.030),(w,-.15)]
    C = [P[i]+Nn[i]*a+np.array([0,0,u]) for i in range(len(P)) for a, u in prof(i)]; m = 6; Q = [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(len(P)-1) for j in range(m-1)]; quads(K_, 'sheets', C, Q, .0070, LAP, gem('erblue', .10, .10), None, .12, 11)
    for e, rev in ((0,0),(len(P)-1,1)): q = [C[e*m+j] for j in range(m)]; K_.lay(f'end{e}', np.array(q), np.array([(0,j,j+1) if rev else (0,j+1,j) for j in range(1,m-1)]), .007, 9, None, LAP, gem('erblue2', .10, .10), None, 1, 0)
    N['rough_er'] = K_.group('rough_er')
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.arange(.05, s[-1]-.02, .155); X = np.c_[[np.interp(t, s, P[:,k]) for k in (0,1)]].T; hh = np.interp(t, s, h); beads(K_, 'ribo', np.c_[X, hh+.016], .030, H.plain('pearl', '#F8F1E2', .18, 1.0)); N['ribosomes'] = K_.group('ribosomes')
def golgi(K_, N):
    m = gem('emerald', .09, .10)
    for i in range(5):
        L = .315-.024*abs(i-1.6); x0 = .74+.088*i; u = np.linspace(-L, L, 9); P = np.c_[x0+.060*(1-(u/L)**2), .60+u*.98, u*0]; w = .034; t = .125+.022*i-.006*i*i; wd = 1+.55*(np.abs(u)/L)**4; sweep(K_, f'sac{i}', P, [(-w,-.15),(-w,t-.026),(-w*.4,t),(w*.4,t),(w,t-.026),(w,-.15)], LEAF, m, wd, .0050, None, 11, .12)
    N['golgi_apparatus'] = K_.group('golgi_apparatus')
    for j, (p, r) in enumerate((((1.20,.27,-.03),.056),((1.27,.46,-.02),.046),((1.09,.16,-.05),.044),((.60,.98,-.05),.042))): K_.lay(f'ves{j}', ICO@rot('x',20*j).T*r+np.array(p), IF, .0055, 9, None, LEAF, m, None, 1)
    N['vesicles'] = K_.group('vesicles')
def mito(K_, N):
    m1, m2, m3 = gem('ember', .09, .10), gem('emberin', .20, .05), gem('fold', .16, .05); R = .150
    for i, (c, ang, L) in enumerate((((.60,-.68), 20, .25), ((-.78,-.86), -24, .21), ((1.22,-.16), 80, .20))):
        f = stad(L, R); top = .075; M = lambda C, c=c, ang=ang: np.asarray(C, float)@rot('z',ang).T.astype(float)+np.array([*c,0]); old = K_.lay
        def lay(name, C, T, r=.0068, angle=9, M_=None, *a, **k): return old(name, M(C), T, r, angle, None, *a, **k)
        K_.lay = lay; bowl(K_, f'm{i}', f, [(22,.012,top),(22,-.004,top-.075),(18,.045,top-.165),(10,.10,top-.225)], .0070, EMB, m1, None, 4+i, .004); w = .034
        band(K_, f'mr{i}', z0(f(72,.012,0),top), z0(f(72,.012+w,0),top), ('#D9583C','#E8694B','#F58C6E'), m1, False, .03); band(K_, f'mi{i}', z0(f(40,.012+w,0),top), z0(f(40,.012+w+.006,0),top-.070), EMB, m2, False); q = f(40,.012+w,0); K_.lay(f'mf{i}', np.r_[z0(q,top-.068), [[0,0,top-.068]]], np.array([(k,(k+1)%40,40) for k in range(40)]), .003, 9, None, ('#5E140C','#7E1F14','#9A2C1D'), m2, False, 1, .1); K_.lay = old
        for ins in (.012, .012+w): K_.line(closed(M(z0(f(72,ins,0), top+.003))), .0088, K_.go, 'mring', 5)
        k = 9; a = R-.012-w-.004; z = [(-L-.035+(2*L+.07)*j/(k-1), (a if j%2 else -a)*(.80 if j in (0,k-1) else 1), 0) for j in range(k)]; P = M(spline(z, 40)); P[:,2] = 0; sweep(K_, f'crista{i}', P, [(-.0165,top-.07),(-.0165,top-.004),(-.007,top+.010),(.007,top+.010),(.0165,top-.004),(.0165,top-.07)], IVO, m3, None, .003, False, 9, .05)
    N['mitochondria'] = K_.group('mitochondria')
def small(K_, N):
    for j, (p, r, k) in enumerate((((.16,-.92,-.03),.112,26),((-.02,1.0,-.03),.095,22),((.42,.98,-.05),.074,18),((-1.22,.30,-.05),.080,18))): p = np.array(p); K_.facet(f'ly{j}', sphere(tuple(p), r), tuple(p-r-.03), tuple(p+r+.03), r/9, k, sym=False, r=.0060, tones=('#5A3FB0','#8E74DA','#C9B8FA'), mat=gem('lyso', .08, .10))
    N['lysosomes'] = K_.group('lysosomes'); iv = gem('ivory', .20, .05)
    for j, (c, ax) in enumerate((((.60,-.06,.00),0), ((.775,.055,.00),1))):
        for k in range(9):
            t = 2*math.pi*k/9; o = np.array([math.cos(t), math.sin(t)])*.062; a, b = np.array(c, float), np.array(c, float); I = [q for q in range(3) if q != ax]; a[I[0]] += o[0]; b[I[0]] += o[0]; a[I[1]] += o[1]; b[I[1]] += o[1]; a[ax] -= .10; b[ax] += .10; K_.line([a, b], .0185, H.plain('rod', '#F3EBDD', .25, .6), 'rod', 6)
        for s_ in (-.055,.055): q = np.array(c, float); q[ax] += s_; K_.ring(q, .083, .008, K_.go, (0,90) if ax == 0 else (90,0), 20, 'hoop', 5)
    N['centrosome'] = K_.group('centrosome')
def build(K_):
    N = {}
    for f in (membrane, cytoplasm, nucleus, er, golgi, mito, small): f(K_, N)
    root = S.empty('animal_cell')
    for o in N.values(): o.parent = root
    root.location = (0,0,.90); return root, N
if __name__ == '__main__':
    q = 'q' in sys.argv; t0 = time.time(); S.reset(); K_ = Kit(); R_, N = build(K_); print({n: S.tris([o for o in bpy.data.objects if o.parent == r]) for n, r in N.items()}); print('built', round(time.time()-t0,1), 'tris', S.tris())
    S.stage((0,0,.74), 10.4, az=-14, el=44, lens=85, size=(700,560) if q else (1400,1120), scale=1.1, spp=48 if q else 150, floor=False, exposure=-.05)
    S.light('AREA', (-3.6,3.6,4.2), (0,0,.9), 420, 1.8, (.55,.75,1)); S.light('AREA', (4.4,2.2,2.4), (0,0,.9), 420, 1.2, (1,.78,.42)); S.light('AREA', (-.8,-5.5,5.0), (0,0,.9), 120, 1.0, (1,1,1))
    out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
