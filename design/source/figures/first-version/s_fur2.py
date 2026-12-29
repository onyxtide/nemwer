"""Style: real fur. A blue British shorthair with golden eyes."""
import sys, time, math, numpy as np, bpy, studio as S, shaders as H, fur as F
from sdf import *; from anatomy import *
q = 'q' in sys.argv; t0 = time.time(); S.reset(); HC = (0,-.12,1.78); HS = 1.13; HR = rot('z',-13)@rot('y',3)@rot('x',3); hd, inn, E = head('round', open_=(.152,.100), tilt=15); hd = at(hd, HC, HR, HS); bd = sit(neck=.33, chest=1.10); tl = tail(r0=.125, r1=.092); toh = lambda P: ((P-V(*HC))@HR)/HS; toW = lambda p: (np.asarray(p)*HS)@HR.T+np.array(HC)
whole = sunion(.10, bd, hd); whole = sunion(.045, whole, tl); h = .020 if q else .014
v, fa = mesh(whole, (-1.05,-.98,-.01), (1.12,.98,2.80), h)
EY = (.215,-.335,.045); er = .164
for s in (1,-1):
    c = tuple(toW((EY[0]*s, EY[1], EY[2]))); cam = np.array([math.sin(math.radians(-24)), -math.cos(math.radians(-24)), .10])*9.8+np.array([.03,-.02,1.36]); ax = cam-np.array(c); ax = ax/np.linalg.norm(ax)+np.array(HR@V(.10*s,-.55,0)); ax = tuple(ax); vv, ff = mesh(sphere(c, er*HS), tuple(np.array(c)-.21), tuple(np.array(c)+.21), .012); S.add(f'eye{s}', vv, ff, H.eye(f'eye{s}', c, ax, iris=.150, pupil=(.084,.108)))
mir = lambda p: np.stack([np.abs(p[...,0]), p[...,1], p[...,2]], -1); op = almond(EY[0], EY[2], .152, .100, 15); nose = lambda p: vesica(p[...,0], p[...,2]+.085, .072, .044)
mouth = union(stroke([(0,-.12),(0,-.205)], .010), stroke(spline([(0,-.205),(.05,-.243),(.105,-.232),(.142,-.195)], 16), .010, .006))
nv, nf = paint(whole_h := (lambda p: whole((p*HS)@HR.T+V(*HC))/HS), nose, (-.09,-.72,-.15), (.09,-.40,-.02), .006, .013); S.add('nose', toW(nv), nf, H.plain('nose', '#1A2440', .38, .35))
tl_t = spline(TAIL, 80); ear_c = V(*E['c'])
B, D_, Lt, CR = [np.array(lin_) for lin_ in (S.lin('#46699E'), S.lin('#111F40'), S.lin('#8FB0DA'), S.lin('#C3D6EF'))]
from scipy.spatial import cKDTree
_g = np.random.default_rng(8); _c = v[_g.choice(len(v), 5000)]; _c = _c[(_c[:,2] > .24)&(_c[:,2] < 1.22)&~((_c[:,1] < -.20)&(np.abs(_c[:,0]) < .32))&(tl(_c.astype(np.float32)) > .03)]; SP = []
for x in _c:
    if all(np.linalg.norm(x-y) > .215 for y in SP): SP.append(x)
SP = np.array(SP)
def spec(P, N):
    p = toh(P); m = mir(p); headw = np.clip((P[:,2]-1.36+.25*np.clip(-P[:,1],0,1))/.14, 0, 1)*(np.linalg.norm(p, axis=1) < 1.0); r = np.linalg.norm(p-V(0,-.50,-.08), axis=1)
    onear = (inn(m) < .05) | ((m[:,2] > .42) & (np.linalg.norm((m-ear_c)*V(1,1,.8), axis=1) < .36)); innr = inn(m) < 0
    if N is None:
        face = headw*np.clip((.62-r)/.35, 0, 1); d = 1+7.0*face+3.0*(P[:,2] < .22)+1.5*onear; return d
    td = np.min(np.linalg.norm(P[:,None]-tl_t[None].astype(np.float32), axis=-1), axis=1); ontail = tl(P) < .012; ti = np.argmin(np.linalg.norm(P[:,None]-tl_t[None].astype(np.float32), axis=-1), axis=1)
    L = np.full(len(P), .115); L = np.where(headw > .5, .040+.075*np.clip((r-.18)/.55, 0, 1), L); L = np.where((P[:,2] < .22) & ~ontail, .042, L); L = np.where((np.abs(P[:,0]) < .30) & (P[:,1] < -.18) & (P[:,2] > .85) & (P[:,2] < 1.52), .165, L)
    cheek = (headw > .5) & (np.abs(p[:,0]) > .36) & (p[:,2] < .05); L = np.where(cheek, .125, L); L = np.where(onear, .040, L); L = np.where(innr, .10, L); L = np.where(ontail, .125, L); L = np.where((r < .20) & (headw > .5), .026, L)
    comb = np.stack([np.sign(P[:,0])*.25, P[:,1]*0+.35, -np.ones(len(P))], -1); hc = p-V(0,-.62,-.05); hc = hc*V(1,1.4,1)+V(0,.25,0); hc = hc@HR.T; comb = np.where(headw[:,None] > .5, hc, comb)
    comb = np.where((P[:,2] < .22)[:,None] & ~ontail[:,None], V(0,-1,-.2), comb); comb = np.where(onear[:,None], V(0,.1,1)@HR.T, comb); tan = np.gradient(tl_t, axis=0); comb = np.where(ontail[:,None], tan[ti], comb)
    lift = np.where(headw > .5, .34, .40); lift = np.where(cheek, .46, lift); lift = np.where(ontail, .52, lift); lift = np.where(innr, .7, lift); lift = np.where((P[:,2] < .22) & ~ontail, .30, lift)
    e = op(m); keep = ~((e < .016) & (p[:,1] < -.1)) & ~((nose(p) < .004) & (p[:,1] < -.4)) & ~((mouth(m) < .004) & (p[:,1] < -.36)) & (P[:,2] > .012)
    col_ring = np.abs(torus((0,0,0), .375, .045)(((P-V(0,-.05,1.335))@rot('x',-9)))); keep &= torus((0,0,0), .375, .040)((P-V(0,-.05,1.335))@rot('x',-9)) > 0
    # colour: slate blue, light muzzle, chin, chest and paws, navy tabby marks
    c = np.tile(B, (len(P),1)); w = np.zeros(len(P)); w = np.maximum(w, (headw > .5)*np.clip(1.25-np.linalg.norm((p-V(0,-.50,-.24))*V(1.0,1,1.25), axis=1)/.24, 0, 1)); w = np.maximum(w, np.clip(1.2-np.linalg.norm((P-V(0,-.36,1.18))*V(1.25,1,.62), axis=1)/.28, 0, 1)*.8); w = np.maximum(w, (P[:,2] < .17)*(~ontail)*np.clip((.17-P[:,2])/.05, 0, 1)*.85)
    w = np.maximum(w, (headw > .5)*np.clip(1-np.abs(op(m)-.035)/.03, 0, 1)*(p[:,1] < -.15)*.55); w = np.maximum(w, innr*.75); c = c*(1-w[:,None])+CR*w[:,None]
    st = np.zeros(len(P)); fh = (headw > .5) & (p[:,2] > .16) & (p[:,1] < .30)
    for x0, sl, z0 in ((0,0,.21),(.115,.22,.23),(.235,.34,.27)): st = np.maximum(st, fh*np.clip(1-np.abs(m[:,0]-x0-sl*(p[:,2]-.21))/.034, 0, 1)*np.clip((p[:,2]-z0)/.05, 0, 1))
    for z0, a0, x0 in ((.075,.16,.345),(-.115,-.22,.36)): st = np.maximum(st, (headw > .5)*(m[:,0] > x0)*np.clip(1.25-np.abs(p[:,2]-z0-a0*(m[:,0]-x0))/.037, 0, 1)*(p[:,1] < .12))
    ed = op(m); st = np.maximum(st, (headw > .5)*(p[:,1] < -.12)*np.clip(1.3-ed/.026, 0, 1))
    body_ = (headw < .5) & ~ontail; d_ = cKDTree(SP).query(P)[0] if len(SP) else np.ones(len(P)); st = np.maximum(st, body_*np.clip((.084-d_)/.020, 0, 1))
    leg = body_ & (P[:,1] < -.20) & (np.abs(P[:,0]) < .32) & (P[:,2] > .20) & (P[:,2] < .80); st = np.maximum(st, leg*np.clip(np.sin(P[:,2]*36+.6)*1.7-.6, 0, 1)*.8)
    ts = ti/len(tl_t); st = np.maximum(st, ontail*np.clip(np.sin(ts*46)*1.8-.4, 0, 1)); st = np.maximum(st, ontail*(ts > .93))
    c = c*(1-.92*st[:,None])+D_*.92*st[:,None]; n1 = np.sin(P[:,0]*7+1.3)*np.sin(P[:,1]*6+.4)*np.sin(P[:,2]*5); c = c*(1+.10*n1[:,None])
    return dict(L=L.astype(np.float32), comb=comb.astype(np.float32), lift=lift, keep=keep, col=c, clump=np.where(headw > .5, .30, .50), wild=np.where(headw > .5, .07, .11), r=np.where(headw > .5, .0024, .0030))
me_ = spec(v.astype(np.float32), grad(whole, v.astype(np.float32))); sk = S.add('skin', v, fa, None or H.plain('skin', '#223A66', .8)); nt_ = sk.data.materials[0].node_tree; at_ = nt_.nodes.new('ShaderNodeAttribute'); at_.attribute_name = 'tone'; H.L(nt_, at_.outputs['Color'], next(n for n in nt_.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'])
kp = np.where(((op(mir(toh(v))) < .012)&(toh(v)[:,1] < -.1))|((mouth(mir(toh(v))) < .010)&(toh(v)[:,1] < -.36)), .10, .62)[:,None]; a_ = sk.data.attributes.new('tone','FLOAT_COLOR','POINT'); a_.data.foreach_set('color', np.c_[me_['col']*kp, np.ones(len(v))].astype(np.float32).ravel())
n = 200000 if q else 620000; o = F.grow('fur', v, fa, whole, spec, n, F.hair_mat(), k=6); print('strands', n, round(time.time()-t0), 's', flush=True)
# whiskers
g = np.random.default_rng(5); W = []
for s in (1,-1):
    for i in range(7):
        a = V(s*(.13+.05*(i%3)/2), -.575+.03*(i%3), -.150-.035*(i//2.4)); d = V(s*1.0, -.30+.12*(i%3), .16-.085*i+.02*g.random()); l = .62+.16*g.random(); W.append([toW(a+d*l*t+V(0,0,-1)*.16*t*t*l) for t in np.linspace(0,1,9)])
    for i in range(3): a = V(s*(.17+.05*i), -.40+.03*i, .235); d = V(s*(.25+.2*i), -.25, .9); W.append([toW(a+d*.30*t+V(s*.12,0,-.10)*t*t) for t in np.linspace(0,1,9)])
F.strands('whisk', W, .0040, H.plain('whisk', '#F4F7FC', .4))
G = H.gold(rough=.24); cv, cf = mesh(at(torus((0,0,0), .395, .032), (0,-.05,1.335), rot('x',-9)), (-.46,-.52,1.18), (.46,.44,1.50), .010); S.add('collar', cv, cf, G)
cv, cf = mesh(at(cyl((0,0,0), .112, .020, .014, 1), (-.02,-.555,1.165), rot('x',-12)), (-.17,-.62,1.02), (.14,-.48,1.32), .007); S.add('tag', cv, cf, G)
from cameras import FRAME; v_ = FRAME['cat']
S.stage(v_[0], v_[1], az=v_[2], el=v_[3], lens=v_[4], size=(500,625) if q else (1000,1250), spp=40 if q else 110, floor=False, exposure=-.55)
sc = bpy.context.scene; sc.cycles_curves.shape = 'RIBBONS'; sc.cycles_curves.subdivisions = 2; sc.cycles.max_bounces = 10; sc.cycles.transmission_bounces = 8
S.light('AREA', (-3.4,3.0,3.6), (0,0,1.4), 520, 1.6, (.60,.78,1)); S.light('AREA', (3.6,2.2,2.2), (0,0,1.2), 330, 1.4, (1,.80,.48))
if 'turn' in sys.argv:   # 24 views for the figure page: camera and lights walk round the cat
    e = bpy.data.objects.new('spin', None); sc.collection.objects.link(e); bpy.context.view_layer.update()
    for o_ in list(bpy.data.objects):
        if o_.type in ('LIGHT','CAMERA'): mw = o_.matrix_world.copy(); o_.parent = e; o_.matrix_world = mw
    sc.render.resolution_x, sc.render.resolution_y = 500, 625; sc.cycles.samples = 44; sc.render.use_persistent_data = True; import os; os.makedirs('turn2', exist_ok=True)
    for i in range(24): e.rotation_euler = (0,0,-math.radians(15*i)); S.render(os.path.abspath(f'turn2/live-{i:02d}.png')); print('frame', i, round(time.time()-t0), 's', flush=True)
else: out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
