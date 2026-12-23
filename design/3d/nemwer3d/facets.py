"""Cuts a smooth surface into even facets, as a stone cutter would, and lays gold wires along their edges."""

import bpy
import numpy as np
from scipy.spatial import cKDTree

from .shapes import slope

# a ball with twenty sides
BALL = [
    (0, 0, 1),
    (0.894, 0, 0.447),
    (0.276, 0.851, 0.447),
    (-0.724, 0.526, 0.447),
    (-0.724, -0.526, 0.447),
    (0.276, -0.851, 0.447),
    (0.724, 0.526, -0.447),
    (-0.276, 0.851, -0.447),
    (-0.894, 0, -0.447),
    (-0.276, -0.851, -0.447),
    (0.724, -0.526, -0.447),
    (0, 0, -1),
]
BALL = np.array(BALL)
BALL_SIDES = np.array(
    [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1)]
    + [(1, 6, 2), (2, 7, 3), (3, 8, 4), (4, 9, 5), (5, 10, 1), (6, 7, 2), (7, 8, 3), (8, 9, 4), (9, 10, 5), (10, 6, 1)]
    + [(11, 7, 6), (11, 8, 7), (11, 9, 8), (11, 10, 9), (11, 6, 10)]
)


def cut(v, f, shape, count, weight=None, symmetric=True, rounds=40, seed=1, snap=0.35):
    """`count` corners spread evenly over the surface, and the triangles between them.
    weight(points) says where the facets should be smaller, symmetric makes the left and the right side alike"""
    g = np.random.default_rng(seed)
    w = np.ones(len(v)) if weight is None else weight(v)
    P = v.copy()
    if symmetric:
        P[:, 0] = np.abs(P[:, 0])
    n = count // 2 if symmetric else count
    C = P[g.choice(len(P), n, replace=False, p=w / w.sum())].copy()
    space = np.sqrt(len(v) * (0.02**2) / count) * 1.9
    for step in range(rounds):  # every corner moves to the middle of the points that are nearest to it
        _, a = cKDTree(C).query(P)
        s = np.zeros_like(C)
        m = np.zeros(len(C))
        np.add.at(s, a, P * w[:, None])
        np.add.at(m, a, w)
        ok = m > 0
        C[ok] = s[ok] / m[ok][:, None]
        if symmetric and step > rounds * 0.4:
            C[C[:, 0] < snap * space, 0] = 0  # corners near the middle settle on it
    if symmetric:
        middle = C[:, 0] == 0
        C = np.vstack([C[middle], C[~middle], C[~middle] * [-1, 1, 1]])
    for _ in range(4):  # back onto the surface
        p = C.astype(np.float32)
        C = C - shape(p)[:, None] * slope(shape, p) * 0.95
    _, a = cKDTree(C).query(v)
    T = a[f]
    T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    _, u = np.unique(np.sort(T, 1), axis=0, return_index=True)
    T = T[u]
    n = np.cross(C[T[:, 1]] - C[T[:, 0]], C[T[:, 2]] - C[T[:, 0]])
    ok = np.linalg.norm(n, axis=1) > 1e-6
    T, n = T[ok], n[ok]
    inwards = (n * slope(shape, C[T].mean(1).astype(np.float32))).sum(1) < 0
    T[inwards] = T[inwards][:, ::-1]
    return C, T


def normals(C, T):
    n = np.cross(C[T[:, 1]] - C[T[:, 0]], C[T[:, 2]] - C[T[:, 0]])
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)


def edges(C, T, angle):
    """(corner, corner, facets beside it) for every edge. Edges between two nearly flat neighbours are left out"""
    N, E = normals(C, T), {}
    for i, t in enumerate(T):
        for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            E.setdefault((min(a, b), max(a, b)), []).append(i)
    flat = np.cos(np.radians(angle))
    return [(a, b, f) for (a, b), f in E.items() if not (len(f) == 2 and N[f[0]] @ N[f[1]] > flat)]


def add_mesh(name, V, F, mat, smooth=False):
    """a mesh in the Blender scene"""
    me = bpy.data.meshes.new(name)
    me.from_pydata(np.asarray(V).tolist(), [], F.tolist() if hasattr(F, "tolist") else F)
    me.update()
    me.materials.append(mat)
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def add_facets(name, C, T, colours, polished, mat):
    """facets with a colour each. The fourth channel tells the material which of them are polished"""
    o = add_mesh(name, C, T, mat)
    a = o.data.attributes.new("tone", "FLOAT_COLOR", "FACE")
    a.data.foreach_set("color", np.c_[colours, polished.astype(float)].astype(np.float32).ravel())
    return o


def add_wires(name, C, some_edges, mat, r, sides=5):
    """round wires along edges, with a small ball in every corner"""
    V, F, used = [], [], set()
    for a, b, _ in some_edges:
        d = C[b] - C[a]
        long = np.linalg.norm(d)
        if long < 1e-5:
            continue
        d /= long
        x = np.cross(d, [0, 0, 1] if abs(d[2]) < 0.9 else [1, 0, 0])
        x /= np.linalg.norm(x)
        y = np.cross(d, x)
        o = len(V)
        used |= {a, b}
        for p in (C[a], C[b]):
            V += [(p + r * (np.cos(q) * x + np.sin(q) * y)).tolist() for q in np.linspace(0, 2 * np.pi, sides + 1)[:-1]]
        F += [[o + i, o + (i + 1) % sides, o + sides + (i + 1) % sides, o + sides + i] for i in range(sides)]
    for a in used:
        o = len(V)
        V += (C[a] + BALL * r * 1.25).tolist()
        F += [[o + j for j in t] for t in BALL_SIDES.tolist()]
    return add_mesh(name, V, F, mat, smooth=True)
