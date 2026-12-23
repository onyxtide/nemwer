"""Style: lantern. Dark blue metal, pierced with small suns that light up one by one."""
import sys, time, math, numpy as np, bpy, studio as S, shaders as H
from sdf import *; from anatomy import *
q = 'q' in sys.argv; LIT = float(next((a[4:] for a in sys.argv if a.startswith('lit=')), 1)); t0 = time.time(); S.reset()
HC = (0,-.12,1.84); HS = 1.10; HR = rot('z',-14)@rot('x',2); hd0, inn, E = head('tall', slim=.12, lids=False); hd = at(hd0, HC, HR, HS); bd = sit(neck=.285, chest=1.03); TL = TAIL; tl = tail(r0=.13, r1=.086)
whole = sunion(.03, sunion(.055, bd, hd), tl); v, fa = mesh(whole, (-1.05,-1.0,-.01), (1.12,1.0,3.0), .022 if q else .013)
m, nt, b = H.new('enamel'); N = nt.nodes; no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3.2; no.inputs['Detail'].default_value = 6; H.L(nt, H.ramp(nt, no.outputs[0], [(.3,'#0B2A66'),(.55,'#15499F'),(.8,'#1F62C4')]), b.inputs['Base Color']); b.inputs['Metallic'].default_value = .55; b.inputs['Roughness'].default_value = .30; b.inputs['Coat Weight'].default_value = .5; b.inputs['Coat Roughness'].default_value = .12
n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 60; bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .10; bu.inputs['Distance'].default_value = .01; H.L(nt, n2.outputs[0], bu.inputs['Height']); H.L(nt, bu.outputs[0], b.inputs['Normal']); S.add('body', v, fa, m)
G = H.gold(rough=.22); ON = H.plain('light', '#FFC24A', .5, emit=5.5); OFF = H.plain('dark', '#061026', .6); base = whole
toW = lambda p: (np.asarray(p, float)*HS)@HR.T.astype(float)+np.array(HC)
def proj(p):
    p = np.atleast_2d(np.asarray(p, np.float32)).copy()
    for _ in range(8): p -= base(p)[:,None]*grad(base, p)*.9
    return p
spots = []
def line(pts, n, r0, r1=None, sides=(1,-1), head_=False):
    t = spline(pts, 120); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(t, axis=0), axis=1))]; r1 = r0 if r1 is None else r1
    for k in range(n):
        x = np.array([np.interp(d[-1]*(k+.5)/n, d, t[:,j]) for j in range(3)]); r = r0+(r1-r0)*k/max(1, n-1)
        for s in sides: y = x*[s,1,1]; spots.append((toW(y) if head_ else y, r))
th = np.linspace(0, 2*np.pi*1.62, 17); [spots.append(((s*.62, .10+math.cos(a+2.6)*(.055+.031*k**.93*.62), .42+math.sin(a+2.6)*(.055+.031*k**.93*.55)), .040-.0011*k)) for s in (1,-1) for k, a in enumerate(th)]
line([(.36,-.16,1.20),(.42,-.10,1.02),(.40,-.16,.82)], 5, .030, .020); line([(.17,-.40,.80),(.165,-.44,.50),(.16,-.45,.24)], 6, .026, .016); line([(.20,.34,1.22),(.26,.60,.84),(.26,.76,.48)], 7, .030, .022); line([(0,.32,1.36),(0,.62,.92),(0,.80,.44)], 6, .036, .026, (1,)); line([(.40,.26,1.06),(.47,.48,.80)], 3, .024)
t = spline(TL, 100); [spots.append((t[i]+np.array([0,0,.12]), .034-.001*k)) for k, i in enumerate(range(14, 97, 8))]; [spots.append((t[i]+np.array([(-1)**j*.0,-.10,.04]), .018)) for j, i in enumerate(range(40, 95, 8))]
line([(.36,-.30,-.10),(.44,-.18,-.13),(.50,-.04,-.14)], 3, .022, .016, (1,-1), True); line([(.39,-.27,-.19),(.46,-.14,-.22)], 2, .016, .013, (1,-1), True); line([(.30,-.05,.60),(.33,-.03,.74),(.345,.0,.87)], 3, .036, .018, (1,-1), True)
def patch(name, region, c, r, mat, lift, h, target=260):
    vv, ff = paint(base, region, np.array(c)-r, np.array(c)+r, h, lift)
    if len(ff) > 3: S.add(name, vv, ff, mat, target=target)
rng = np.random.default_rng(4); order = rng.permutation(len(spots)); P = proj([p for p, _ in spots])
for i, (c, (_, r)) in enumerate(zip(P, spots)):
    on = order[i] < LIT*len(spots); c = V(*c); patch(f's{i}', lambda p, c=c, r=r: ln(p-c)-r, c, r+.02, ON if on else OFF, .003, max(.0045, r/7)); patch(f'r{i}', lambda p, c=c, r=r: np.abs(ln(p-c)-r-.004)-.0065, c, r+.03, G, .010, .0052, 420)
# the big sun on the chest, with twelve rays
c = V(*proj((0,-.44,1.06))[0]); patch('sun', lambda p: ln(p-c)-.088, c, .12, ON, .004, .009, 700); patch('sunr', lambda p: np.abs(ln(p-c)-.094)-.010, c, .13, G, .013, .008, 900)
for k in range(12):
    a = 2*np.pi*k/12; d = np.array([math.sin(a), math.cos(a)]); r_ = stroke([(c[0]+d[0]*.135, c[2]+d[1]*.135), (c[0]+d[0]*.215, c[2]+d[1]*.215)], .0145, .004); patch(f'ray{k}', lambda p, r_=r_: np.maximum(r_(p), p[...,1]+.12), (c[0]+d[0]*.175, c[1], c[2]+d[1]*.175), .10, ON if LIT > .5 else OFF, .004, .006, 200)
hb = lambda p_: whole((p_*HS)@HR.T+V(*HC))/HS
def hpatch(name, reg, lo, hi, mat, lift, h=.0065, target=900):
    vv, ff = paint(hb, reg, lo, hi, h, lift)
    if len(ff) > 3: S.add(name, toW(vv), ff, mat, target=target)
nav = H.plain('nav', '#050B1A', .15, 1.0)
for s in (1,-1):
    x, z = .228*s, .030; al = almond(x, z, .148, .106, 14, s); lo = (min(.04*s,.50*s),-.74,-.14); hi = (max(.04*s,.50*s),-.08,.24); hpatch(f'eye{s}', al, lo, hi, ON, .004); hpatch(f'rim{s}', union(sub(almond(x, z, .170, .126, 14, s), almond(x, z, .148, .106, 14, s)), stroke([((.228+.14)*s, z+.040), ((.228+.235)*s, z+.082)], .015, .005)), lo, hi, G, .014)
    hpatch(f'pu{s}', inter(disc(x, z, .042, .092), al), lo, hi, nav, .010, .006); hpatch(f'br{s}', stroke([(.105*s,.235),(.135*s,.40)], .024, .008), (min(.05*s,.2*s),-.7,.16), (max(.05*s,.2*s),0,.45), ON if LIT > .3 else OFF, .004)
hpatch('br0', stroke([(0,.215),(0,.43)], .026, .008), (-.06,-.7,.15), (.06,0,.47), ON, .004); hpatch('nose', almond(0, -.085, .068, .040), (-.09,-.78,-.14), (.09,-.42,-.03), G, .014)
hpatch('mouth', union(stroke([(0,-.12),(0,-.19)], .009), stroke(spline([(0,-.19),(.05,-.226),(.10,-.214),(.135,-.18)],16), .009,.005), stroke(spline([(0,-.19),(-.05,-.226),(-.10,-.214),(-.135,-.18)],16), .009,.005)), (-.17,-.76,-.26), (.17,-.40,-.10), G, .010, .0055)
for R_, r_, z_ in ((.350,.026,1.44),(.350,.012,1.385)): cv, cf = mesh(at(torus((0,0,0), R_, r_), (0,-.05,z_), rot('x',-10)), (-.42,-.48,z_-.14), (.42,.40,z_+.14), .009); S.add('collar', cv, cf, G)
S.stage((.05,-.02,1.40), 9.8, az=-24, el=7, lens=85, size=(450,560) if q else (1000,1240), spp=48 if q else 160, floor=False, exposure=-.25)
bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[1].default_value = .35
S.light('AREA', (-3.4,3.0,3.8), (0,0,1.4), 800, 1.4, (.45,.70,1)); S.light('AREA', (3.8,2.4,1.8), (0,0,1.2), 420, 1.0, (.6,.8,1))
print('spots', len(spots)); out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
