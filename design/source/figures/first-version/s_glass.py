"""Style: blue glass with a small sun inside."""
import sys, time, math, numpy as np, bpy, studio as S, shaders as H
from sdf import *; from anatomy import *
q = 'q' in sys.argv; t0 = time.time(); S.reset(); HC = (0,-.12,1.80); HS = 1.12; HR = rot('z',-14)@rot('y',3)@rot('x',3); hd, inn, E = head('round', lids=False); hd = at(hd, HC, HR, HS); bd = sit(neck=.31, chest=1.05); tl = tail(r0=.13, r1=.088)
whole = sunion(.045, sunion(.10, bd, hd), tl); v, fa = mesh(whole, (-1.05,-1.0,-.01), (1.12,1.0,2.86), .022 if q else .015)
m, nt, b = H.new('glass'); b.inputs['Base Color'].default_value = (*S.lin('#CFE4FF'), 1); b.inputs['Transmission Weight'].default_value = 1; b.inputs['Roughness'].default_value = .03; b.inputs['IOR'].default_value = 1.33; b.inputs['Coat Weight'].default_value = .6; b.inputs['Coat Roughness'].default_value = .0
va = nt.nodes.new('ShaderNodeVolumeAbsorption'); va.inputs['Color'].default_value = (*S.lin('#2C7BEB'), 1); va.inputs['Density'].default_value = 1.75; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); H.L(nt, va.outputs[0], out.inputs['Volume']); S.add('glass', v, fa, m)
sunm = H.plain('sun', '#FFC447', .4, emit=9); bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=.185, location=(0,-.06,1.02)); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(sunm)
l = bpy.data.lights.new('in','POINT'); l.energy = 26; l.color = (1,.66,.22); l.shadow_soft_size = .16; o = bpy.data.objects.new('in', l); o.location = (0,-.06,1.02); bpy.context.scene.collection.objects.link(o); bpy.data.objects['Sphere'].visible_shadow = False
halo = bpy.data.materials.new('halo'); halo.use_nodes = True; nt = halo.node_tree; N = nt.nodes
for x in list(N): N.remove(x)
o_ = N.new('ShaderNodeOutputMaterial'); mx = N.new('ShaderNodeAddShader'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (*S.lin('#FFB72E'), 1); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; p = N.new('ShaderNodeMath'); p.operation = 'SUBTRACT'; p.inputs[0].default_value = 1; nt.links.new(lw.outputs['Facing'], p.inputs[1]); pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 3.2; nt.links.new(p.outputs[0], pw.inputs[0]); k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = .34; nt.links.new(pw.outputs[0], k.inputs[0]); nt.links.new(k.outputs[0], em.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[0]); nt.links.new(em.outputs[0], mx.inputs[1]); nt.links.new(mx.outputs[0], o_.inputs[0])
for r in (.30,): bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=r, location=(0,-.06,1.02)); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(halo)
G = H.gold(rough=.18); GL = H.plain('goldline', '#FFC23A', .3, .5, .6, emit=.9); base = lambda p_: whole((p_*HS)@HR.T+V(*HC))/HS; toW = lambda p_: (np.asarray(p_)*HS)@HR.T+np.array(HC)
for s in (1,-1):
    x, z = .222*s, .035; reg = sub(almond(x, z, .150, .118, 13, s), almond(x, z, .128, .096, 13, s)); tailp = stroke([((.222+.135)*s, z+.030), ((.222+.215)*s, z+.062)], .013, .005); vv, ff = paint(base, union(reg, tailp), (min(.05*s,.46*s),-.72,-.12), (max(.05*s,.46*s),-.12,.20), .0065, .012); S.add(f'e{s}', toW(vv), ff, GL)
    vv, ff = paint(base, almond(x, z, .040, .094, 0), (x-.06,-.72,-.08), (x+.06,-.12,.15), .0055, .013); S.add(f'p{s}', toW(vv), ff, GL)
vv, ff = paint(base, almond(0, -.085, .062, .038), (-.08,-.74,-.14), (.08,-.42,-.03), .005, .014); S.add('n', toW(vv), ff, GL)
vv, ff = paint(base, union(stroke([(0,-.12),(0,-.185)], .009), stroke(spline([(0,-.185),(.05,-.222),(.10,-.21),(.13,-.178)],16), .009,.005), stroke(spline([(0,-.185),(-.05,-.222),(-.10,-.21),(-.13,-.178)],16), .009,.005)), (-.16,-.74,-.25), (.16,-.40,-.10), .005, .010); S.add('m', toW(vv), ff, GL)
cv, cf = mesh(at(torus((0,0,0), .372, .030), (0,-.05,1.355), rot('x',-9)), (-.44,-.50,1.20), (.44,.42,1.52), .010); S.add('collar', cv, cf, G)
S.stage((.03,-.02,1.32), 9.6, az=-24, el=7, lens=85, size=(450,560) if q else (1000,1240), spp=70 if q else 260, floor=False, exposure=.1)
sc = bpy.context.scene; sc.render.film_transparent = True; sc.cycles.film_transparent_glass = True; sc.cycles.max_bounces = 14; sc.cycles.transmission_bounces = 12; sc.cycles.transparent_max_bounces = 12; sc.cycles.sample_clamp_indirect = 6
bg = next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.06,.13,.32,1); bg.inputs[1].default_value = .8
S.light('AREA', (-3.4,3.0,3.8), (0,0,1.4), 900, 1.4, (.55,.75,1)); S.light('AREA', (3.8,2.4,1.8), (0,0,1.2), 500, 1.0, (.7,.85,1))
out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
