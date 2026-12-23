"""Fur, hair by hair: every hair grows from the skin, is combed in a direction, bends down a little, and leans towards
its neighbours, so that the coat falls into locks."""

import bpy
import numpy as np
from scipy.spatial import cKDTree

from . import facets, looks
from .shapes import slope


def grow(name, v, f, shape, density, coat, count, mat, points=6, lock=14, seed=3):
    """`count` hairs on the skin v, f of a shape.

    density(P) says how thick the fur is at points of the skin. coat(P) describes the hairs that start there, as a dict:
      keep     whether a hair may grow there, for instance not on the eyes
      long     its length
      comb     the direction it is combed to
      lift     0 lies flat, 1 stands up
      wild     how much single hairs go their own way
      lean     how much hairs lean together to locks of about `lock` hairs
      thick    half the thickness at the skin
      colour   one linear colour each"""
    g = np.random.default_rng(seed)
    T = v[f]
    area = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) * density(T.mean(1).astype(np.float32))
    i = g.choice(len(f), int(count * 1.12), p=area / area.sum())
    a, b = g.random((2, len(i)))
    over = a + b > 1
    a[over], b[over] = 1 - a[over], 1 - b[over]
    P = (T[i, 0] + (T[i, 1] - T[i, 0]) * a[:, None] + (T[i, 2] - T[i, 0]) * b[:, None]).astype(np.float32)
    N = slope(shape, P)
    q = coat(P)
    keep = q.pop("keep")
    P, N = P[keep][:count], N[keep][:count]
    q = {k: x[keep][:count] for k, x in q.items()}
    n = len(P)

    comb = q["comb"] - (q["comb"] * N).sum(-1, keepdims=True) * N
    comb /= np.maximum(np.linalg.norm(comb, axis=-1, keepdims=True), 1e-5)
    long = (q["long"] * g.normal(1, 0.16, n).clip(0.55, 1.5))[:, None]
    lift, wild = q["lift"][:, None], q["wild"][:, None]
    start = N * lift + comb * np.sqrt(np.maximum(1 - lift * lift, 0.05)) + g.normal(0, 1, (n, 3)) * wild
    t = np.linspace(0, 1, points)[None, :, None]
    H = P[:, None] - N[:, None] * 0.006 + (start * long)[:, None] * t
    H = (
        H
        + (comb * long)[:, None] * (t * t * 0.34)
        - (N * long)[:, None] * (t * t * 0.30 * lift[:, None])
        + np.array([0, 0, -1.0]) * (long[:, None] * t * t * 0.10)
    )

    leaders = g.choice(n, max(8, n // lock), replace=False)
    _, w = cKDTree(P[leaders]).query(P)
    lean = q["lean"][:, None, None] * t**1.5 * (0.55 + 0.45 * g.random((n, 1, 1)))
    beside = (P - P[leaders][w])[:, None]
    H = H * (1 - lean) + (H[leaders][w] + beside * 0.25 * (1 - t)) * lean

    colour = np.clip(q["colour"] * g.normal(1, 0.10, (n, 1)), 0, 1)
    thick = q["thick"][:, None] * (1 - 0.86 * np.linspace(0, 1, points)[None] ** 1.4)
    o = curves(name, H, thick, mat)
    tint = o.data.attributes.new("tint", "FLOAT_COLOR", "CURVE")
    tint.data.foreach_set("color", np.c_[colour, np.ones(n)].astype(np.float32).ravel())
    return o


def skin(v, f, colour):
    """the skin under the fur, with a linear colour for each of its corners. Much darker than the fur, or it shines
    through where the fur is thin"""
    m, nodes, b = looks.new("skin")
    b.inputs["Roughness"].default_value = 0.8
    a = nodes.nodes.new("ShaderNodeAttribute")
    a.attribute_name = "tone"
    nodes.links.new(a.outputs["Color"], b.inputs["Base Color"])
    o = facets.add_mesh("skin", v, f, m, smooth=True)
    tone = o.data.attributes.new("tone", "FLOAT_COLOR", "POINT")
    tone.data.foreach_set("color", np.c_[colour, np.ones(len(v))].astype(np.float32).ravel())
    return o


def curves(name, lines, thick, mat):
    """hairs from lines with the same number of points: whiskers, for instance"""
    lines = np.asarray(lines, np.float32)
    n, k = lines.shape[:2]
    hc = bpy.data.hair_curves.new(name)
    hc.add_curves([k] * n)
    hc.attributes["position"].data.foreach_set("vector", lines.ravel())
    r = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT")
    r.data.foreach_set("value", np.broadcast_to(thick, (n, k)).astype(np.float32).ravel())
    hc.materials.append(mat)
    o = bpy.data.objects.new(name, hc)
    bpy.context.scene.collection.objects.link(o)
    return o


def hair(name="fur", root=0.42, tip=1.5, rough=0.38):
    """the material of hairs that bring their own colour: darker at the skin, lighter at the tip"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, link = m.node_tree.nodes, m.node_tree.links.new
    N.clear()
    tint = N.new("ShaderNodeAttribute")
    tint.attribute_name = "tint"
    along = N.new("ShaderNodeMapRange")
    along.inputs[3].default_value = root
    along.inputs[4].default_value = tip
    link(N.new("ShaderNodeHairInfo").outputs["Intercept"], along.inputs[0])
    colour = N.new("ShaderNodeVectorMath")
    colour.operation = "SCALE"
    link(tint.outputs["Color"], colour.inputs[0])
    link(along.outputs[0], colour.inputs["Scale"])
    h = N.new("ShaderNodeBsdfHairPrincipled")
    h.parametrization = "COLOR"
    link(colour.outputs[0], h.inputs["Color"])
    h.inputs["Roughness"].default_value = rough
    h.inputs["Radial Roughness"].default_value = 0.55
    h.inputs["Coat"].default_value = 0.12
    link(h.outputs[0], N.new("ShaderNodeOutputMaterial").inputs[0])
    return m


def film():
    """what Blender needs to draw this many hairs"""
    s = bpy.context.scene
    s.cycles_curves.shape = "RIBBONS"
    s.cycles_curves.subdivisions = 2
    s.cycles.max_bounces = 10
    s.cycles.transmission_bounces = 8
