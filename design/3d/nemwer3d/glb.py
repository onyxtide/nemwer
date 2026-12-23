"""The light 3D file of a figure, for phones and browsers.

LightKit takes the same steps as Kit, but keeps plain triangles, few of them, sorted by the parts of the figure.
`shade` paints soft shadows into the facets, and `write` puts everything into one GLB file, with its movement."""

import json
import math
import struct

import bpy
import numpy as np
from mathutils import Euler, Quaternion, Vector
from mathutils.bvhtree import BVHTree

from . import facets, looks
from .kit import Kit, is_closed
from .looks import LAPIS

# what a phone can take, the same limits as in the lesson format
MOST_TRIANGLES, LARGEST_FILE = 50_000, 2_000_000

JOINT = np.array([(0, 0, 1), (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)], float)
JOINT_SIDES = np.array([(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)])


class Node:
    """a named place in the scene, with the triangles that belong to it. Each row of `rows` is
    (material, points, directions, colours or None, triangles)"""

    def __init__(self, name, parent=None):
        self.name, self.parent, self.rows = name, parent, []
        self.location, self.rotation, self.scale = (0, 0, 0), (0, 0, 0), (1, 1, 1)


class LightKit(Kit):
    def __init__(self, part=None, order=(), seed=11):
        super().__init__(part, order, None, seed)
        self.nodes = []

    def lay(self, name, C, T, r=0.0068, angle=9, place=None, tones=LAPIS, mat=None, wire=None, jitter=0.19, pairs=False):
        C, T = np.asarray(C, float), np.asarray(T)
        colour, _ = self.shades(C, T, tones, jitter, pairs)
        if place is not None:
            C = place(C)
        wire = None if wire is False else (wire or self.gold)
        self.pieces.append(dict(name=name, C=C, T=T, colour=colour, mat=mat or self.lapis, wire=wire, r=r, angle=angle))

    def stone(self, name, outline, centre, normal, up, depth, mat, rim=None, crown=0.55):
        low, high, _ = self.bevel(outline, centre, normal, up, depth, crown)
        n = len(low)
        i = np.arange(n)
        j = (i + 1) % n
        T = np.concatenate(
            [np.stack([i, j, n + j], 1), np.stack([i, n + j, n + i], 1), np.stack([np.full(n - 2, n), n + i[1:-1], n + i[2:]], 1)]
        )
        self.pieces.append(dict(name=name, C=np.vstack([low, high]), T=T, colour=None, mat=mat, wire=None))
        if rim:
            self.line([*low, low[0]], rim, self.gold, name + "-rim")

    def line(self, points, r, mat=None, name="line", sides=6, taper=1.0):
        P = thinned(points, r * 0.12)
        n = len(P)
        sides = min(sides, max(4, 4 + (r > 0.02) + 2 * (r > 0.03)))
        rings, out = self.pipe(P, np.gradient(P, axis=0) if n > 2 else np.repeat(P[1:] - P[:1], 2, 0), r, sides, taper)
        F = [(strip(sides)[None] + (np.arange(n - 1) * sides)[:, None, None]).reshape(-1, 3)]
        if not is_closed(P):
            o = np.arange(1, sides - 1)
            F += [np.stack([o * 0, o + 1, o], 1), np.stack([o * 0, o, o + 1], 1) + (n - 1) * sides]
        self.pieces.append(dict(name=name, V=rings.reshape(-1, 3), N=out.reshape(-1, 3), F=np.concatenate(F), mat=mat or self.gold))

    def beads(self, name, points, r, mat):
        P = np.asarray(points, float)
        many = len(P) > 120  # then nobody sees that they aren't quite round
        ball, sides, r = (JOINT, JOINT_SIDES, r * 1.08) if many else (facets.BALL, facets.BALL_SIDES, r)
        V, N, F = balls(P, r, ball, sides)
        self.pieces.append(dict(name=name, V=V, N=N, F=F, mat=mat))

    def group(self, name, at=(0, 0, 0), size=1.0, turned=(0, 0, 0), parent=None):
        node = Node(name, parent)
        node.location, node.scale, node.rotation = at, (size,) * 3, tuple(math.radians(a) for a in turned)
        self.nodes.append(node)
        pieces, self.pieces = self.pieces, []
        rows = {}
        rank = {p: i for i, p in enumerate(self.order)}
        first = lambda p: rank.get(p, 0)
        for x in pieces:
            if "V" in x:  # a wire or beads
                p = str(self.part(x["name"], x["V"].mean(0)[None])[0]) if self.part else None
                rows.setdefault(p, []).append((x["mat"], x["V"], x["N"], None, x["F"]))
                continue
            C, T, name = x["C"], x["T"], x["name"]
            n = facets.normals(C, T)
            if self.part is None:
                who = np.full(len(T), None)
            elif x["colour"] is None:  # a set stone belongs to one part as a whole
                who = np.full(len(T), str(self.part(name, C.mean(0)[None])[0]), object)
            else:
                who = np.array([str(p) for p in self.part(name, C[T].mean(1))], object)
            for p in dict.fromkeys(who):
                on = who == p if p is not None else np.ones(len(T), bool)
                colour = None if x["colour"] is None else np.repeat(x["colour"][on], 3, 0)
                rows.setdefault(p, []).append(
                    (x["mat"], C[T[on]].reshape(-1, 3), np.repeat(n[on], 3, 0), colour, np.arange(3 * int(on.sum())).reshape(-1, 3))
                )
            if x["wire"] is None:
                continue
            wires = {}  # an edge between two parts turns gold with the part that is polished first
            for a, b, f in facets.edges(C, T, x["angle"]):
                wires.setdefault(min((who[i] for i in f), key=first), []).append((a, b))
            closed = set()
            for p in sorted(wires, key=first):
                e = np.array(wires[p])
                V, N, F = bars(C[e[:, 0]], C[e[:, 1]], x["r"])
                rows[p].append((x["wire"], V, N, None, F))
                corners = [q for q in dict.fromkeys(e.ravel().tolist()) if q not in closed]
                closed.update(corners)
                if corners:
                    V, N, F = balls(C[corners], x["r"] * 1.3, JOINT, JOINT_SIDES)
                    rows[p].append((x["wire"], V, N, None, F))
        if self.part is None:
            node.rows = rows.get(None, [])
            return node
        for p in sorted(rows, key=lambda p: rank.get(p, 99)):
            child = Node(p, node)
            child.rows = rows[p]
            self.nodes.append(child)
        return node


def strip(sides):
    """the triangles between two rings of points"""
    i = np.arange(sides)
    j = (i + 1) % sides
    return np.concatenate([np.stack([i, j, sides + j], 1), np.stack([i, sides + j, sides + i], 1)])


def bars(A, B, r, sides=4):
    """thin bars from every point of A to its partner in B: points, directions, triangles"""
    d = B - A
    long = np.linalg.norm(d, axis=1, keepdims=True)
    ok = long[:, 0] > 1e-5
    A, B, d = A[ok], B[ok], (d / np.maximum(long, 1e-9))[ok]
    x = np.cross(d, np.where(np.abs(d[:, 2:]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]]))
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    y = np.cross(d, x)
    q = np.linspace(0, 2 * np.pi, sides + 1)[:-1]
    n = np.cos(q)[None, :, None] * x[:, None] + np.sin(q)[None, :, None] * y[:, None]
    V = np.concatenate([A[:, None] + n * r, B[:, None] + n * r], 1).reshape(-1, 3)
    return V, np.concatenate([n, n], 1).reshape(-1, 3), (strip(sides)[None] + (np.arange(len(A)) * 2 * sides)[:, None, None]).reshape(-1, 3)


def balls(P, r, ball, sides):
    n = len(P)
    return (
        (P[:, None] + ball * r).reshape(-1, 3),
        np.tile(ball, (n, 1)),
        (sides[None] + (np.arange(n) * len(ball))[:, None, None]).reshape(-1, 3),
    )


def thinned(points, allowed):
    """the line without the points that lie closer than `allowed` to the straight way between their neighbours"""
    P = np.asarray(points, float)
    keep = np.zeros(len(P), bool)
    keep[[0, -1]] = True
    todo = [(0, len(P) - 1)]
    if is_closed(P):
        m = len(P) // 2
        keep[m] = True
        todo = [(0, m), (m, len(P) - 1)]
    while todo:
        a, b = todo.pop()
        if b - a < 2:
            continue
        d = P[b] - P[a]
        long = np.linalg.norm(d)
        q = P[a + 1 : b] - P[a]
        away = np.linalg.norm(q - np.outer(q @ d / max(long * long, 1e-12), d), axis=1) if long > 1e-9 else np.linalg.norm(q, axis=1)
        k = int(away.argmax())
        if away[k] > allowed:
            keep[a + 1 + k] = True
            todo += [(a, a + 1 + k), (a + 1 + k, b)]
    return P[keep]


def shade(nodes, reach=0.6, strength=0.8, rays=48):
    """darkens every facet by how much of its view is blocked nearby: under the chin, between the legs. Phones draw no
    such shadows by themselves, so they are painted into the facets once"""

    def placed(n, P):
        while n is not None:
            P = (P * np.array(n.scale)) @ np.array(Euler(n.rotation, "XYZ").to_matrix()).T + np.array(n.location)
            n = n.parent
        return P

    V, F, todo, o = [], [], [], 0
    for n in nodes:
        for r, (_, v, _, c, f) in enumerate(n.rows):
            w = placed(n, v)
            V.append(w)
            F.append(f + o)
            o += len(v)
            if c is not None:
                todo.append((n, r, w.reshape(-1, 3, 3)))
    tree = BVHTree.FromPolygons(np.concatenate(V).tolist(), np.concatenate(F).tolist())
    i = np.arange(rays) + 0.5
    up, round_ = np.sqrt(1 - i / rays), i * math.pi * (3 - math.sqrt(5))
    out = np.sqrt(1 - up * up)
    fan = np.stack([np.cos(round_) * out, np.sin(round_) * out, up], 1)  # more rays straight up than sideways, as light counts
    for n, r, t in todo:
        nr = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-9)
        x = np.cross(nr, np.where(np.abs(nr[:, 2:]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]]))
        x /= np.linalg.norm(x, axis=1, keepdims=True)
        y = np.cross(nr, x)
        d = fan[None, :, :1] * x[:, None] + fan[None, :, 1:2] * y[:, None] + fan[None, :, 2:] * nr[:, None]
        p = t.mean(1) + nr * 0.012
        blocked = np.zeros(len(t))
        for j in range(len(t)):
            for k in range(rays):
                hit = tree.ray_cast(p[j].tolist(), d[j, k].tolist(), reach)
                if hit[0] is not None:
                    blocked[j] += 1 - hit[3] / reach
        m, v, nn, c, f = n.rows[r]
        n.rows[r] = (m, v, nn, c * np.repeat(1 - strength * blocked / rays, 3)[:, None], f)


def material(m, tint):
    """a Blender material in the words of glTF. Colours that come from the facets stay in the file as their colours"""
    b = looks.surface(m).inputs
    value = lambda k, other: other if b[k].is_linked else b[k].default_value
    short = lambda x: round(float(x), 4)
    clear = b["Transmission Weight"].default_value > 0.5
    base = [1, 1, 1] if b["Base Color"].is_linked else [float(x) for x in b["Base Color"].default_value[:3]]
    out = dict(
        name=m.name,
        doubleSided=True,
        pbrMetallicRoughness=dict(
            baseColorFactor=[*map(short, base), 0.34 if clear else 1],
            metallicFactor=short(value("Metallic", 0.30)),
            roughnessFactor=short(value("Roughness", 0.13)),
        ),
    )
    more = {}
    coat = value("Coat Weight", 0.9)
    if coat > 0.2:
        more["KHR_materials_clearcoat"] = dict(
            clearcoatFactor=short(coat), clearcoatRoughnessFactor=short(b["Coat Roughness"].default_value)
        )
    shine = float(b["Specular IOR Level"].default_value) / 0.5
    if shine < 0.99:
        more["KHR_materials_specular"] = dict(specularFactor=short(shine))
    if more:
        out["extensions"] = more
    glow = b["Emission Strength"].default_value
    if glow > 0:
        c = tint if b["Emission Color"].is_linked else b["Emission Color"].default_value[:3]
        out["emissiveFactor"] = [short(min(1, float(x) * glow)) for x in c]
    if clear:
        out["alphaMode"] = "BLEND"
    return out


# in Blender z points up, in glTF y does


def moved(v):
    return [float(v[0]), float(v[2]), float(-v[1])]


def turned(e):
    q = Euler(e, "XYZ").to_quaternion()
    return [q.x, q.z, -q.y, q.w]


def camera_of(picture, size):
    """the camera of the poster, so that an app can start from exactly the same view"""
    at = picture.place()
    ahead = (Vector(picture.target) - at).to_track_quat("-Z", "Y")
    q = Quaternion((math.cos(math.pi / 4), -math.sin(math.pi / 4), 0, 0)) @ ahead
    up = 2 * math.atan(18 / picture.lens * size[1] / max(size))  # the longer side of the film is 36 mm
    view = dict(type="perspective", name="poster", perspective=dict(yfov=up, aspectRatio=size[0] / size[1], znear=0.1, zfar=200))
    return view, dict(name="poster", camera=0, translation=moved(at), rotation=[q.x, q.y, q.z, q.w])


def write(path, name, kit, moves=None, clip="move", camera=None, size=None, polish=None):
    """one GLB file from the nodes of a LightKit. moves(track) adds a movement called clip, with
    track(node, "translation" | "rotation" | "scale", seconds, values). camera and size are those of the poster, and
    polish is the list of parts that get polished one by one"""
    nodes = kit.nodes
    js = dict(
        asset=dict(
            version="2.0",
            copyright="Nemwer, CC BY-SA 4.0",
            generator="Nemwer stone figures (design/3d), Python with numpy and Blender " + bpy.app.version_string,
        ),
        scene=0,
        scenes=[dict(nodes=[0])],
        nodes=[dict(name=name, children=[])],
        meshes=[],
        materials=[],
        accessors=[],
        bufferViews=[],
    )
    data, number, tints, index, count = bytearray(), {}, {}, {}, {}

    def put(a, kind, number_type, target=None, limits=False, normalized=False):
        while len(data) % 4:
            data.append(0)
        view = dict(buffer=0, byteOffset=len(data), byteLength=a.nbytes)
        if target:
            view["target"] = target
        js["bufferViews"].append(view)
        data.extend(a.tobytes())
        d = dict(bufferView=len(js["bufferViews"]) - 1, componentType=number_type, count=len(a), type=kind)
        if normalized:
            d["normalized"] = True
        if limits:
            d["min"], d["max"] = np.atleast_1d(a.min(0)).tolist(), np.atleast_1d(a.max(0)).tolist()
        js["accessors"].append(d)
        return len(js["accessors"]) - 1

    def material_number(m):
        if m.name not in number:  # two materials that differ only in their name become one
            look = material(m, np.mean(tints[m.name], 0) if m.name in tints else (1, 1, 1))
            same = [i for i, x in enumerate(js["materials"]) if {**x, "name": m.name} == look]
            number[m.name] = same[0] if same else len(js["materials"])
            if not same:
                js["materials"].append(look)
        return number[m.name]

    for n in nodes:  # the mean colour of every material, for stones that glow
        for m, _, _, c, _ in n.rows:
            if c is not None:
                tints.setdefault(m.name, []).append(c.mean(0))
    y_up = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1).astype("<f4")
    for n in nodes:
        d = dict(name=n.name)
        if any(abs(x) > 1e-9 for x in n.location):
            d["translation"] = moved(n.location)
        if any(abs(x) > 1e-9 for x in n.rotation):
            d["rotation"] = turned(n.rotation)
        if any(abs(x - 1) > 1e-9 for x in n.scale):
            d["scale"] = [float(n.scale[0]), float(n.scale[2]), float(n.scale[1])]
        shapes, triangles = [], 0
        for m in dict.fromkeys(r[0].name for r in n.rows):
            rows = [r for r in n.rows if r[0].name == m]
            V = np.concatenate([r[1] for r in rows])
            N = np.concatenate([r[2] for r in rows])
            N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
            starts = np.cumsum([0] + [len(r[1]) for r in rows])
            F = np.concatenate([r[4] + k for r, k in zip(rows, starts)])
            triangles += len(F)
            mat = material_number(rows[0][0])
            a = dict(POSITION=put(y_up(V), "VEC3", 5126, 34962, True), NORMAL=put(y_up(N), "VEC3", 5126, 34962))
            if rows[0][3] is not None:
                c = np.c_[np.concatenate([r[3] for r in rows]), np.ones(len(V))]
                a["COLOR_0"] = put(np.round(np.clip(c, 0, 1) * 65535).astype("<u2"), "VEC4", 5123, 34962, normalized=True)
            small = len(V) < 65535
            shapes.append(
                dict(
                    attributes=a,
                    indices=put(F.astype("<u2" if small else "<u4").ravel(), "SCALAR", 5123 if small else 5125, 34963),
                    material=mat,
                )
            )
        if shapes:
            d["mesh"] = len(js["meshes"])
            js["meshes"].append(dict(name=n.name, primitives=shapes))
        index[n.name] = len(js["nodes"])
        js["nodes"].append(d)
        count[n.name] = triangles
        js["nodes"][index[n.parent.name] if n.parent else 0].setdefault("children", []).append(index[n.name])
    if moves:
        channels, samplers = [], []

        def track(node, what, seconds, values, mode="LINEAR"):
            if what == "translation":
                v = [moved(x) for x in values]
            elif what == "rotation":
                v = [turned([math.radians(a) for a in x]) for x in values]
            else:
                v = [[x[0], x[2], x[1]] for x in values]
            times = put(np.array(seconds, "<f4"), "SCALAR", 5126, limits=True)
            samplers.append(
                dict(input=times, output=put(np.array(v, "<f4"), "VEC4" if what == "rotation" else "VEC3", 5126), interpolation=mode)
            )
            channels.append(dict(sampler=len(samplers) - 1, target=dict(node=index[node], path=what)))

        moves(track)
        js["animations"] = [dict(name=clip, channels=channels, samplers=samplers)]
    if camera:
        view, node = camera_of(camera, size)
        js["cameras"] = [view]
        js["scenes"][0]["nodes"].append(len(js["nodes"]))
        js["nodes"].append(node)
    if polish:
        js["asset"]["extras"] = dict(polish=polish)
    used = sorted({e for m in js["materials"] for e in m.get("extensions", {})})
    if used:
        js["extensionsUsed"] = used
    while len(data) % 4:
        data.append(0)
    js["buffers"] = [dict(byteLength=len(data))]
    head = json.dumps(js, separators=(",", ":")).encode()
    head += b" " * (-len(head) % 4)
    size = 28 + len(head) + len(data)
    with open(path, "wb") as f:
        f.write(
            struct.pack("<4sII", b"glTF", 2, size)
            + struct.pack("<I4s", len(head), b"JSON")
            + head
            + struct.pack("<I4s", len(data), b"BIN\0")
            + bytes(data)
        )
    total = sum(count.values())
    print(f"{path}: {total:,} triangles, {size / 1e6:.2f} MB")
    missing = [p for p in kit.order if not count.get(p)]
    if missing:
        raise SystemExit(f"These parts have no facets: {', '.join(missing)}. Look at part() of this figure.")
    if total > MOST_TRIANGLES or size > LARGEST_FILE:
        raise SystemExit(f"Too heavy for phones: at most {MOST_TRIANGLES:,} triangles and {LARGEST_FILE / 1e6:g} MB. Use fewer facets.")
