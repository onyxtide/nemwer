"""Style: temple statue. Slender, carved in lapis lazuli, with a bead collar and gold."""
import sys, time, math, numpy as np, bpy, studio as S, shaders as H
from sdf import *; from anatomy import *
q = 'q' in sys.argv; t0 = time.time(); S.reset(); HC = (0,-.20,2.12); HS = .92; HR = rot('z',-10)@rot('x',5)
hd0, inn, E = head('tall', slim=1.0, lids=True, EYE=(.185,-.320,.045), er=.140, open_=(.128,.074), tilt=17); hd = at(hd0, HC, HR, HS)
def slim():
    chest = cone((0,-.12,1.46), (0,-.02,1.02), .205, .270); back = cone((0,.00,1.30), (0,.34,.56), .235, .335); hip = ellipsoid((0,.36,.50), (.33,.35,.34)); nk = cone((0,-.10,1.44), (0,-.17,1.90), .190, .172); f = sunion(.16, chest, back, hip, nk)
    sh = mirror_x(ellipsoid((.150,-.170,1.14), (.110,.19,.30))); f = sunion(.055, f, sh); th = mirror_x(at(ellipsoid((0,0,0), (.150,.375,.300)), (.245,.215,.47), rot('x',-20))); f = sunion(.030, f, th)
    arm = mirror_x(cone((.135,-.300,1.02), (.122,-.395,.26), .098, .060)); f = sunion(.045, f, arm); paw = mirror_x(sunion(.018, ellipsoid((.122,-.455,.222), (.082,.135,.062)), toes((.122,-.490,.215), .74))); foot = mirror_x(sunion(.018, cone((.275,.15,.225), (.290,-.22,.222), .060, .070), toes((.290,-.265,.215), .74, -6)))
    return union(sunion(.02, f, paw, foot))
TL = [(.0,.70,.25),(.30,.74,.235),(.50,.46,.232),(.505,.06,.232),(.47,-.32,.232),(.36,-.56,.230),(.16,-.665,.226)]; bd = slim(); tl = tail(TL, .074, .050); whole = sunion(.014, sunion(.05, bd, hd), tl)
def lapis():
    m, nt, b = H.new('lapis'); N = nt.nodes; tc = N.new('ShaderNodeTexCoord'); a = N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 3.0; a.inputs['Detail'].default_value = 9; a.inputs['Distortion'].default_value = .8; H.L(nt, tc.outputs['Object'], a.inputs['Vector']); col = H.ramp(nt, a.outputs[0], [(.30,'#071C55'),(.48,'#123C9A'),(.62,'#1E57C4'),(.80,'#4B86DD')])
    f = N.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value = 30; f.inputs['Detail'].default_value = 7; f.inputs['Distortion'].default_value = 1.2; H.L(nt, tc.outputs['Object'], f.inputs['Vector']); g = N.new('ShaderNodeMapRange'); g.inputs[1].default_value = .665; g.inputs[2].default_value = .70; H.L(nt, f.outputs[0], g.inputs[0]); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; H.L(nt, g.outputs[0], mx.inputs[0]); H.L(nt, col, mx.inputs[6]); mx.inputs[7].default_value = (*S.lin('#F2BE55'), 1)
    H.L(nt, mx.outputs[2], b.inputs['Base Color']); H.L(nt, g.outputs[0], b.inputs['Metallic']); b.inputs['Roughness'].default_value = .20; b.inputs['Coat Weight'].default_value = 1; b.inputs['Coat Roughness'].default_value = .05; return m
LP, G = lapis(), H.gold(rough=.20); IV = H.plain('ivory', '#F3EBDD', .35, .6); TQ = H.plain('turq', '#1FA7A0', .28, .8); NV = H.plain('nav', '#060C1C', .12, 1); h = .020 if q else .0115
v, fa = mesh(whole, (-.66,-.95,.12), (.70,.95,3.05), h); S.add('body', v, fa, LP); toW = lambda p: (np.asarray(p, float)*HS)@HR.T.astype(float)+np.array(HC); hb = lambda p_: whole((p_*HS)@HR.T+V(*HC))/HS
for z, r_, mat in ((.085,(.60,.92,.075),NV),(.115,(.612,.932,.012),G),(.028,(.625,.945,.018),G)): vv, ff = mesh(box((0,.02,z), r_, .012), (-.70,-1.0,-.02), (.70,1.04,.20), .016); S.add('plinth', vv, ff, mat, smooth=False)
def hp(name, reg, lo, hi, mat, lift, hh=.006, target=1200, b_=None):
    vv, ff = paint(b_ or hb, reg, lo, hi, hh, lift)
    if len(ff) > 3: S.add(name, toW(vv) if b_ is None else vv, ff, mat, target=target)
for s in (1,-1):
    c = np.array([.185*s,-.320,.045]); w = toW(c); vv, ff = mesh(sphere(tuple(w), .140*HS), tuple(w-.16), tuple(w+.16), .010); S.add(f'eye{s}', vv, ff, H.eye(f'e{s}', tuple(w), tuple(HR@V(.42*s,-1,-.02)), iris=.066, pupil=(.017,.056), white='#F3EBDD'))
    al, al2 = almond(.185*s, .045, .128, .074, 17, s), almond(.185*s, .045, .158, .100, 17, s); lo = (min(.02*s,.50*s),-.80,-.14); hi = (max(.02*s,.50*s),-.05,.26); hp(f'rim{s}', union(sub(al2, al), stroke([((.185+.115)*s,.095),((.185+.225)*s,.135)], .016, .006)), lo, hi, G, .010); hp(f'brow{s}', stroke(spline([(.055*s,.150),(.16*s,.205),(.28*s,.215),(.40*s,.190)], 20), .013, .005), (min(.02*s,.5*s),-.8,.08), (max(.02*s,.5*s),.0,.30), G, .006)
    for j, z in enumerate((-.14,-.185,-.225)): hp(f'wh{j}{s}', stroke([(.20*s,z),(.34*s,z+.02-.02*j)], .0055, .003), (min(.15*s,.4*s),-.8,-.30), (max(.15*s,.4*s),-.1,-.06), G, .004, .005, 200)
    hp(f'hau{s}', union(stroke(spline([(-.10,.33),(-.11,.55),(.04,.755),(.26,.775),(.44,.62)], 30), .0085, .004, plane=(1,2)), stroke(spline([(.02,.40),(.06,.56),(.20,.63),(.33,.56)], 24), .006, .003, plane=(1,2))), (min(.16*s,.48*s),-.25,.2), (max(.16*s,.48*s),.62,.86), G, .004, .007, 900, whole)
    hp(f'sho{s}', stroke(spline([(-.34,.98),(-.24,1.24),(-.08,1.33),(.03,1.24)], 24), .0075, .003, plane=(1,2)), (min(.10*s,.34*s),-.42,.9), (max(.10*s,.34*s),.10,1.40), G, .004, .007, 700, whole)
    er_ = toW((.36*s,.02,.60)); bpy.ops.mesh.primitive_torus_add(major_segments=40, minor_segments=10, major_radius=.088, minor_radius=.0125, location=tuple(er_+np.array([.02*s,-.02,-.05])), rotation=(math.radians(80),0,math.radians(18*s))); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(G)
hp('nose', almond(0, -.085, .056, .036), (-.09,-.80,-.14), (.09,-.42,-.03), G, .010, .005); hp('mouth', union(stroke([(0,-.12),(0,-.18)], .007), stroke(spline([(0,-.18),(.05,-.21),(.10,-.196),(.13,-.165)],16), .007,.004), stroke(spline([(0,-.18),(-.05,-.21),(-.10,-.196),(-.13,-.165)],16), .007,.004)), (-.17,-.80,-.26), (.17,-.40,-.10), G, .005, .005)
# scarab on the forehead: two wing cases and a head
hp('sc1', sub(disc(0,.245,.046,.062), stroke([(0,.18),(0,.27)], .005)), (-.07,-.7,.16), (.07,-.0,.33), G, .022, .0055); hp('sc2', disc(0,.322,.026,.020), (-.05,-.7,.29), (.05,.0,.36), G, .020, .005)
# the broad collar: rows of beads laid on the chest and shoulders
def bead(r, sx, sz):
    import bmesh; me = bpy.data.meshes.new('bead'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=1); [setattr(x, 'co', (x.co.x*sx, x.co.y*r, x.co.z*sz)) for x in bm.verts]; bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); return me
from mathutils import Matrix, Vector
nb = lambda p: sunion(.05, bd, bd)(p)
rows = [(1.70,.0,G,.024,.016,.014),(1.640,.0,TQ,.036,.030,.017),(1.560,.5,IV,.024,.024,.017),(1.500,.0,G,.024,.013,.013),(1.435,.5,TQ,.038,.036,.018),(1.350,.0,G,.022,.012,.013),(1.275,.5,IV,.030,.040,.018),(1.185,.0,G,.026,.040,.020)]
for ri, (z0, off, mat, sz, sx_, th_) in enumerate(rows):
    R0 = .20+.052*ri; cnt = int(2*np.pi*R0*1.02/(2*.0215*(1.0 if ri not in (6,7) else 1.35))); a = 2*np.pi*(np.arange(cnt)+off)/cnt; ax0 = np.array([0,-.12+.02*ri,z0+.0]); d = np.stack([np.sin(a), -np.cos(a), -.10*np.ones(cnt)], -1); lift = .11*(1-np.cos(a))/2*(1+ri*.42)
    p = (ax0+d*.9+np.stack([0*a, 0*a, lift], -1)).astype(np.float32); D_ = -d.astype(np.float32); T = np.zeros(cnt, np.float32)
    for _ in range(60): T += bd(p+D_*T[:,None])*.7
    hit = p+D_*T[:,None]; nr = grad(bd, hit); me = bead(th_, .0205*(1.0 if ri not in (6,7) else 1.35), sx_ if ri < 6 else .046); me.materials.append(mat)
    for x, n in zip(hit, nr):
        n = Vector(n); up = Vector((0,0,1)); xax = up.cross(n).normalized(); zax = n.cross(xax).normalized(); o = bpy.data.objects.new('b', me); bpy.context.scene.collection.objects.link(o); o.matrix_world = Matrix.Translation(Vector(x)+n*.004)@Matrix((xax, -n, zax)).transposed().to_4x4()
S.stage((.02,-.02,1.50), 10.2, az=-24, el=7, lens=85, size=(450,560) if q else (1000,1240), spp=48 if q else 160, floor=False, exposure=-.05)
S.light('AREA', (-3.2,3.2,3.6), (0,0,1.5), 620, 1.2, (.55,.75,1)); S.light('AREA', (3.8,1.8,1.8), (0,0,1.3), 380, 1.0, (1,.80,.48))
out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's', S.tris())
