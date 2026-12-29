"""Blender side: glazed and matte materials in the Nemwer colours, one lighting set-up, render and GLB export."""
import bpy, math, numpy as np
from mathutils import Vector
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)
NAVY, BLUE, GOLD, IVORY = '#0B1730', '#2F7FD6', '#E9B44C', '#F3EBDD'
EMBER, LEAF, VIOLET, SKY = '#C2452D', '#0F8A73', '#7656C9', '#BBD6F3'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
_m = {}
def material(name, color, rough=.45, coat=0.0, metal=0.0, trans=0.0, alpha=1.0, sss=0.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*lin(color), 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .08
    b.inputs['Transmission Weight'].default_value = trans; b.inputs['Alpha'].default_value = alpha
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.12,.1,.08)
    if emit: b.inputs['Emission Color'].default_value = (*lin(color), 1); b.inputs['Emission Strength'].default_value = emit
    return m
def materials():
    return dict(
        blue=material('glaze-blue', BLUE, .32, .55), navy=material('glaze-navy', NAVY, .34, .5), ivory=material('bisque-ivory', IVORY, .62),
        white=material('glaze-white', '#FFFFFF', .3, .4), gold=material('gold', GOLD, .28, .3, .25), sky=material('glaze-sky', SKY, .35, .4),
        ember=material('matte-ember', EMBER, .5, .1), leaf=material('matte-leaf', LEAF, .5, .1), violet=material('matte-violet', VIOLET, .5, .1),
        mblue=material('matte-blue', BLUE, .5, .1), glass=material('glass', '#DCEBFA', .05, 0, 0, 1.0))
def add(name, v, f, mat, ratio=None, parent=None, smooth=True, target=None):
    me = bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(), [], np.asarray(f).tolist()); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(mat)
    if target and len(f) > target: ratio = target/len(f)
    if ratio and ratio < 1:
        d = o.modifiers.new('d', 'DECIMATE'); d.ratio = ratio
        bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.modifier_apply(modifier='d'); o.select_set(False)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.update()
    if parent: o.parent = parent
    return o
def empty(name, parent=None):
    o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o
def tris(objs=None):
    return sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in (objs or bpy.context.scene.objects) if o.type == 'MESH')
def light(kind, loc, look, power, size, color=(1,1,1)):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = power; l.size = size; l.color = color
    o = bpy.data.objects.new('l', l); o.location = loc; bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = (Vector(look)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def stage(target, dist, az=-28, el=16, lens=70, size=(700,560), spp=48, floor=True, scale=1.0, shadow=.9, exposure=0.0):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = spp; s.cycles.use_denoising = True
    try: s.cycles.denoiser = 'OPENIMAGEDENOISE'
    except Exception: pass
    s.render.threads_mode = 'AUTO'; s.cycles.max_bounces = 8; s.cycles.use_adaptive_sampling = True
    s.render.resolution_x, s.render.resolution_y = size; s.render.film_transparent = True
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    for vt in ('Khronos PBR Neutral', 'Standard'):
        try: s.view_settings.view_transform = vt; break
        except Exception: continue
    s.view_settings.exposure = exposure
    w = bpy.data.worlds.new('w'); w.use_nodes = True; s.world = w
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.80,.88,1,1); bg.inputs[1].default_value = .55
    t = Vector(target); a, e = math.radians(az), math.radians(el)
    c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); s.camera = o
    o.location = t + Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))*dist
    o.rotation_euler = (t-o.location).to_track_quat('-Z', 'Y').to_euler()
    k = scale
    light('key', t+Vector((-4*k,-4.5*k,6*k)), t, 620*k*k, 3.2*k, (1,.96,.9))
    light('fill', t+Vector((5.5*k,-3.5*k,2.2*k)), t, 170*k*k, 4*k, (.82,.9,1))
    light('rim', t+Vector((2.5*k,5*k,5*k)), t, 420*k*k, 2.4*k, (1,1,1))
    if floor:
        bpy.ops.mesh.primitive_plane_add(size=60, location=(0,0,0)); p = bpy.context.object; p.name = 'floor'; p.is_shadow_catcher = True
def render(path):
    bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True)
def export(path, objs):
    for o in bpy.context.scene.objects: o.select_set(o in objs)
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_apply=True, export_yup=True,
        export_draco_mesh_compression_enable=False, export_cameras=False, export_lights=False)
