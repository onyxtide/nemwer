"""Materials: stone, gold, glass and the eyes of living animals."""

import bpy
from mathutils import Vector

# colours for facets, each from the shade to the light
LAPIS = ("#0A2360", "#14459F", "#2A78D2", "#6DB3F7")
NIGHT = ("#0B1E47", "#123066", "#1C458A")
AMBER = ("#D8901E", "#F2B233", "#FFD873")
RUBY = ("#7E1F14", "#C2452D", "#EE7A5C")
EMERALD = ("#0A5A4E", "#0F8A73", "#38B79C", "#9BE3D0")
VIOLET = ("#3E2A86", "#7656C9", "#B49CF2")
IVORY = ("#CFC4AE", "#F3EBDD", "#FFFFFF")
GLASS = ("#CFE4FA", "#E6F2FF", "#FFFFFF")

RAW_STONE, RAW_LINE, SHUT_EYE = "#1E2C49", "#4A4534", "#142341"


def linear(colour):
    """a colour such as #2F7FD6 as Blender counts it"""
    c = [int(colour.lstrip("#")[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def new(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    return m, m.node_tree, surface(m)


def surface(m):
    return next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def plain(name, colour, rough=0.5, coat=0.0, metal=0.0, glow=0.0):
    m, _, b = new(name)
    b.inputs["Base Color"].default_value = (*linear(colour), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.03
    b.inputs["Metallic"].default_value = metal
    if glow:
        b.inputs["Emission Color"].default_value = (*linear(colour), 1)
        b.inputs["Emission Strength"].default_value = glow
    return m


def gold(rough=0.18):
    m, _, b = new("gold")
    b.inputs["Base Color"].default_value = (*linear("#F0B43C"), 1)
    b.inputs["Metallic"].default_value = 1
    b.inputs["Roughness"].default_value = rough
    return m


def lapis():
    """the stone of every figure. Each facet brings its own colour, and its fourth channel says how polished it is"""
    m, nodes, b = new("lapis")
    a = nodes.nodes.new("ShaderNodeAttribute")
    a.attribute_name = "tone"
    nodes.links.new(a.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Coat Roughness"].default_value = 0.03
    b.inputs["IOR"].default_value = 1.6
    for raw, polished, what in ((0.62, 0.13, "Roughness"), (0.0, 0.9, "Coat Weight"), (0.0, 0.30, "Metallic")):
        r = nodes.nodes.new("ShaderNodeMapRange")
        r.inputs[3].default_value = raw
        r.inputs[4].default_value = polished
        nodes.links.new(a.outputs["Alpha"], r.inputs[0])
        nodes.links.new(r.outputs[0], b.inputs[what])
    return m


def gem(name, rough=0.10, metal=0.12, glass=0.0, glow=0.0):
    """a cut stone in another colour, for the things around an animal and for scientific models"""
    m, nodes, b = new(name)
    a = nodes.nodes.new("ShaderNodeAttribute")
    a.attribute_name = "tone"
    nodes.links.new(a.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = 0.9
    b.inputs["Coat Roughness"].default_value = 0.03
    if glass:
        b.inputs["Transmission Weight"].default_value = glass
        b.inputs["IOR"].default_value = 1.25
    if glow:
        nodes.links.new(a.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = glow
    return m


def living_eye(
    name, centre, towards, iris=0.150, pupil=(0.084, 0.108), colours=("#FFD873", "#E9A02A", "#C97A14", "#8A4A0B"), white="#F6F1E6"
):
    """an iris with fibres, a dark ring and a tall pupil, painted round the line of sight"""
    m, nodes, b = new(name)
    N, link = nodes.nodes, nodes.links.new

    def maths(op, x, y=None):
        n = N.new("ShaderNodeMath")
        n.operation = op
        for i, v in enumerate((x, y)):
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            elif v is not None:
                link(v, n.inputs[i])
        return n.outputs[0]

    def along(v):
        n = N.new("ShaderNodeVectorMath")
        n.operation = "DOT_PRODUCT"
        n.inputs[1].default_value = v
        link(here.outputs[0], n.inputs[0])
        return n.outputs["Value"]

    def blend(value, start, end, inside, outside):
        """one colour below start, another one above end"""
        r = N.new("ShaderNodeMapRange")
        r.inputs[1].default_value = start
        r.inputs[2].default_value = end
        link(value, r.inputs[0])
        n = N.new("ShaderNodeMix")
        n.data_type = "RGBA"
        link(r.outputs[0], n.inputs[0])
        for socket, colour in ((n.inputs[6], inside), (n.inputs[7], outside)):
            if isinstance(colour, tuple):
                socket.default_value = (*colour, 1)
            else:
                link(colour, socket)
        return n.outputs[2]

    where = N.new("ShaderNodeNewGeometry")
    here = N.new("ShaderNodeVectorMath")
    here.operation = "SUBTRACT"
    here.inputs[1].default_value = centre
    link(where.outputs["Position"], here.inputs[0])
    ahead = Vector(towards).normalized()
    right = ahead.cross(Vector((0, 0, 1))).normalized()
    x, y = along(right), along(right.cross(ahead).normalized())
    radius = maths("SQRT", maths("ADD", maths("MULTIPLY", x, x), maths("MULTIPLY", y, y)))

    fibres = N.new("ShaderNodeTexNoise")
    fibres.inputs["Scale"].default_value = 1.6
    fibres.inputs["Detail"].default_value = 5
    round_and_out = N.new("ShaderNodeCombineXYZ")
    link(maths("MULTIPLY", maths("ARCTAN2", y, x), 9.0), round_and_out.inputs[0])
    link(maths("MULTIPLY", radius, 6.0), round_and_out.inputs[1])
    link(round_and_out.outputs[0], fibres.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB")
    stops = ramp.color_ramp.elements
    while len(stops) < len(colours):
        stops.new(0.5)
    for stop, at, colour in zip(stops, (0.0, 0.45, 0.86, 1.0), colours):
        stop.position = at
        stop.color = (*linear(colour), 1)
    link(maths("ADD", maths("DIVIDE", radius, iris), maths("MULTIPLY", maths("SUBTRACT", fibres.outputs[0], 0.5), 0.55)), ramp.inputs[0])

    colour = blend(radius, iris * 0.93, iris * 1.02, ramp.outputs[0], linear("#0B1220"))
    colour = blend(radius, iris * 1.07, iris * 1.14, colour, linear(white))
    tall = maths("SQRT", maths("ADD", maths("POWER", maths("DIVIDE", x, pupil[0]), 2), maths("POWER", maths("DIVIDE", y, pupil[1]), 2)))
    colour = blend(tall, 0.94, 1.06, (0.001, 0.0012, 0.002), colour)
    link(colour, b.inputs["Base Color"])
    link(colour, b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 0.16
    b.inputs["Roughness"].default_value = 0.32
    b.inputs["Coat Weight"].default_value = 1
    b.inputs["Coat Roughness"].default_value = 0
    b.inputs["Coat IOR"].default_value = 1.5
    return m
