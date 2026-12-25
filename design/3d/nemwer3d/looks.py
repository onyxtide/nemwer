"""Materials: stone, gold and glass."""

import bpy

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
