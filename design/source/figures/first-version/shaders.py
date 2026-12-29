"""Materials for the candidate styles."""
import bpy
from studio import lin
def new(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); return m, nt, b
def L(nt, a, b): nt.links.new(a, b)
def ramp(nt, fac, stops, mode='LINEAR'):
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = mode; e = r.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for x, (p, c) in zip(e, stops): x.position = p; x.color = (*lin(c), 1)
    L(nt, fac, r.inputs[0]); return r.outputs[0]
def gold(name='gold', rough=.22, color='#F0B43C', bump=0.0):
    m, nt, b = new(name); b.inputs['Base Color'].default_value = (*lin(color), 1); b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = rough
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 26; u = nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .01
        L(nt, n.outputs[0], u.inputs['Height']); L(nt, u.outputs[0], b.inputs['Normal'])
    return m
def plain(name, color, rough=.5, coat=0., metal=0., emit=0., sss=0.):
    m, nt, b = new(name); b.inputs['Base Color'].default_value = (*lin(color), 1); b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .03; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*lin(color), 1); b.inputs['Emission Strength'].default_value = emit
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.05,.05,.08)
    return m
def eye(name, center, axis, iris=.112, pupil=(.056,.082), inner='#FFD873', mid='#E9A02A', outer='#8A4A0B', white='#F6F1E6'):
    """a cat's eye: gold iris with fibres, dark ring, tall pupil; painted from object space around the line of sight"""
    m, nt, b = new(name); N = nt.nodes; g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeVectorMath'); s.operation = 'SUBTRACT'; s.inputs[1].default_value = center; L(nt, g.outputs['Position'], s.inputs[0])
    import mathutils as mu
    a = mu.Vector(axis).normalized(); r = a.cross(mu.Vector((0,0,1))).normalized(); u = r.cross(a).normalized()
    def dot(v):
        n = N.new('ShaderNodeVectorMath'); n.operation = 'DOT_PRODUCT'; n.inputs[1].default_value = v; L(nt, s.outputs[0], n.inputs[0]); return n.outputs['Value']
    def mth(op, x, y=None):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((x, y)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(nt, v, n.inputs[i])
        return n.outputs[0]
    X, Y = dot(r), dot(u); rad = mth('SQRT', mth('ADD', mth('MULTIPLY', X, X), mth('MULTIPLY', Y, Y))); ang = mth('ARCTAN2', Y, X)
    c = N.new('ShaderNodeCombineXYZ'); L(nt, mth('MULTIPLY', ang, 9.0), c.inputs[0]); L(nt, mth('MULTIPLY', rad, 6.0), c.inputs[1]); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.6; no.inputs['Detail'].default_value = 5; L(nt, c.outputs[0], no.inputs['Vector'])
    k = mth('ADD', mth('DIVIDE', rad, iris), mth('MULTIPLY', mth('SUBTRACT', no.outputs[0], .5), .55)); col = ramp(nt, k, [(.0,inner),(.45,mid),(.86,'#C97A14'),(1.0,outer)])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; ring = N.new('ShaderNodeMapRange'); ring.inputs[1].default_value = iris*.93; ring.inputs[2].default_value = iris*1.02; L(nt, rad, ring.inputs[0]); L(nt, ring.outputs[0], mix.inputs[0]); L(nt, col, mix.inputs[6]); mix.inputs[7].default_value = (*lin('#0B1220'), 1)
    m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; r2 = N.new('ShaderNodeMapRange'); r2.inputs[1].default_value = iris*1.07; r2.inputs[2].default_value = iris*1.14; L(nt, rad, r2.inputs[0]); L(nt, r2.outputs[0], m2.inputs[0]); L(nt, mix.outputs[2], m2.inputs[6]); m2.inputs[7].default_value = (*lin(white), 1)
    p = mth('SQRT', mth('ADD', mth('POWER', mth('DIVIDE', X, pupil[0]), 2), mth('POWER', mth('DIVIDE', Y, pupil[1]), 2))); m3 = N.new('ShaderNodeMix'); m3.data_type = 'RGBA'; r3 = N.new('ShaderNodeMapRange'); r3.inputs[1].default_value = .94; r3.inputs[2].default_value = 1.06; L(nt, p, r3.inputs[0])
    L(nt, r3.outputs[0], m3.inputs[0]); m3.inputs[6].default_value = (.001,.0012,.002,1); L(nt, m2.outputs[2], m3.inputs[7]); L(nt, m3.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .32; b.inputs['Coat Weight'].default_value = 1; b.inputs['Coat Roughness'].default_value = .0; b.inputs['Coat IOR'].default_value = 1.5
    L(nt, m3.outputs[2], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .16
    return m
