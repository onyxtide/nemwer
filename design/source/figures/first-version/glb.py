"""From stone to a light 3D file. LightKit takes the same building steps as Kit (stonekit.py), but keeps plain
geometry with few triangles, sorted into named nodes, and `write` puts it into one GLB with its animation."""
import json, math, struct
import bpy, numpy as np
from mathutils import Euler
import facets as FC, studio as S
from stonekit import *

OCTA = np.array([(0, 0, 1), (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)], float)
OCTA_F = np.array([(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)])


class Node:
    """a named place in the scene, with the geometry that belongs to it"""

    def __init__(s, name, parent=None):
        s.name, s.parent, s.rows = name, parent, []
        s.location, s.rotation_euler, s.scale = (0, 0, 0), (0, 0, 0), (1, 1, 1)


def edges(C, T, angle):
    """edges with the triangles beside them; edges between two nearly flat neighbours are left out"""
    N, E = FC.normals(C, T), {}
    for i, t in enumerate(T):
        for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            E.setdefault((min(a, b), max(a, b)), []).append(i)
    flat = math.cos(math.radians(angle))
    return [(a, b, f) for (a, b), f in E.items() if not (len(f) == 2 and N[f[0]] @ N[f[1]] > flat)]


def bars(A, B, r, sides):
    """thin round bars from every point of A to its partner in B: vertices, smooth normals, triangles"""
    d = B - A
    L = np.linalg.norm(d, axis=1, keepdims=True)
    A, B, d = A[L[:, 0] > 1e-5], B[L[:, 0] > 1e-5], (d / np.maximum(L, 1e-9))[L[:, 0] > 1e-5]
    up = np.where(np.abs(d[:, 2:]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]])
    x = np.cross(d, up)
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    y = np.cross(d, x)
    q = np.linspace(0, 2 * np.pi, sides + 1)[:-1]
    n = np.cos(q)[None, :, None] * x[:, None] + np.sin(q)[None, :, None] * y[:, None]
    V_ = np.concatenate([A[:, None] + n * r, B[:, None] + n * r], 1).reshape(-1, 3)
    N_ = np.concatenate([n, n], 1).reshape(-1, 3)
    i = np.arange(sides)
    j = (i + 1) % sides
    f = np.concatenate([np.stack([i, j, sides + j], 1), np.stack([i, sides + j, sides + i], 1)])
    return V_, N_, (f[None] + (np.arange(len(A)) * 2 * sides)[:, None, None]).reshape(-1, 3)


def balls(P, r):
    """small joints that close the corners where bars meet"""
    n = len(P)
    return (P[:, None] + OCTA * r).reshape(-1, 3), np.tile(OCTA, (n, 1)), (OCTA_F[None] + (np.arange(n) * 6)[:, None, None]).reshape(-1, 3)


def thin(P, tol):
    """drop points of a line that lie closer than tol to the straight way between their neighbours"""
    P = np.asarray(P, float)
    keep = np.zeros(len(P), bool)
    keep[[0, -1]] = True
    closed = np.linalg.norm(P[0] - P[-1]) < 1e-6
    todo = [(0, len(P) - 1)]
    if closed:
        m = len(P) // 2
        keep[m] = True
        todo = [(0, m), (m, len(P) - 1)]
    while todo:
        a, b = todo.pop()
        if b - a < 2:
            continue
        d = P[b] - P[a]
        L = np.linalg.norm(d)
        q = P[a + 1 : b] - P[a]
        h = np.linalg.norm(q - np.outer(q @ d / max(L * L, 1e-12), d), axis=1) if L > 1e-9 else np.linalg.norm(q, axis=1)
        k = int(h.argmax())
        if h[k] > tol:
            keep[a + 1 + k] = True
            todo += [(a, a + 1 + k), (a + 1 + k, b)]
    return P[keep]


class LightKit(Kit):
    """part(name, points) says which named part every facet belongs to; order lists the parts as they get polished"""

    def __init__(s, part=None, order=(), seed=11, sides=4, tol=0.12):
        super().__init__(1, seed)
        s.part, s.order, s.sides, s.tol, s.nodes = part, list(order), sides, tol, []

    def lay(s, name, C, T, r=0.0068, angle=9, M=None, tones=TONES, mat=None, wire=None, lit=None, jitter=0.19):
        tone = np.array([S.lin(c) for c in tones])
        n = FC.normals(C, T)
        k = np.clip(0.42 + 0.24 * n[:, 2] - 0.16 * n[:, 0] + s.rng.normal(0, jitter, len(T)), 0, 0.999) * (len(tone) - 1)
        i = k.astype(int)
        col = tone[i] * (1 - (k - i))[:, None] + tone[np.minimum(i + 1, len(tone) - 1)] * (k - i)[:, None]
        if M is not None:
            C = M(C)
        s.out.append(dict(kind="cut", name=name, C=np.asarray(C, float), T=np.asarray(T), col=col, mat=mat or s.gem, wire=None if wire is False else (wire or s.go), r=r, angle=angle))
        return s.out[-1]

    def stone(s, name, pts, c, nrm, up, d, mat, bez=None, crown=0.55):
        nrm = np.array(nrm, float)
        nrm /= np.linalg.norm(nrm)
        x = np.cross(up, nrm)
        x /= np.linalg.norm(x)
        y = np.cross(nrm, x)
        P, n, c = np.array(pts, float), len(pts), np.array(c, float)
        lo = c + P[:, :1] * x + P[:, 1:] * y
        hi = c + P[:, :1] * x * crown + P[:, 1:] * y * crown + nrm * d
        i = np.arange(n)
        j = (i + 1) % n
        T = np.concatenate([np.stack([i, j, n + j], 1), np.stack([i, n + j, n + i], 1), np.stack([np.full(n - 2, n), n + i[1:-1], n + i[2:]], 1)])
        s.out.append(dict(kind="cut", name=name, C=np.vstack([lo, hi]), T=T, col=None, mat=mat, wire=None, r=0, angle=0))
        if bez:
            s.line([*lo, lo[0]], bez, s.go, name + "b")
        return s.out[-1]

    def line(s, P, r, mat=None, name="w", sides=6, taper=1.0):
        P = thin(P, r * s.tol)
        n = len(P)
        sides = min(sides, max(4, s.sides + (r > 0.02) + 2 * (r > 0.03)))
        d = np.gradient(P, axis=0) if n > 2 else np.repeat(P[1:] - P[:1], 2, 0)
        d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        closed = np.linalg.norm(P[0] - P[-1]) < 1e-6
        if closed:
            t = P[1] - P[-2]
            d[0] = d[-1] = t / np.linalg.norm(t)
        u = np.cross(d[0], [0, 0, 1] if abs(d[0][2]) < 0.9 else [1, 0, 0])
        u /= np.linalg.norm(u)
        q = np.linspace(0, 2 * np.pi, sides + 1)[:-1]
        V_, N_ = [], []
        for i in range(n):
            u = u - d[i] * (u @ d[i])
            u /= np.linalg.norm(u)
            w = np.cross(d[i], u)
            m = np.cos(q)[:, None] * u + np.sin(q)[:, None] * w
            V_.append(P[i] + m * r * (1 - (1 - taper) * i / max(1, n - 1)))
            N_.append(m)
        i = np.arange(sides)
        j = (i + 1) % sides
        f = np.concatenate([np.stack([i, j, sides + j], 1), np.stack([i, sides + j, sides + i], 1)])
        F = [(f[None] + (np.arange(n - 1) * sides)[:, None, None]).reshape(-1, 3)]
        if not closed:
            o = np.arange(1, sides - 1)
            F += [np.stack([o * 0, o + 1, o], 1), np.stack([o * 0, o, o + 1], 1) + (n - 1) * sides]
        s.out.append(dict(kind="round", name=name, V=np.concatenate(V_), N=np.concatenate(N_), F=np.concatenate(F), mat=mat or s.go))
        return s.out[-1]

    def beads(s, name, P, r, mat):
        P = np.asarray(P, float)
        if len(P) > 120:
            V_, N_, F_ = balls(P, r * 1.08)
        else:  # few enough to be round
            q = (1 + math.sqrt(5)) / 2
            v = np.array([(a, b * q, 0) for a in (-1, 1) for b in (-1, 1)] + [(0, a, b * q) for a in (-1, 1) for b in (-1, 1)] + [(b * q, 0, a) for a in (-1, 1) for b in (-1, 1)], float)
            v /= math.sqrt(1 + q * q)
            f = np.array([t for t in ((i, j, k) for i in range(12) for j in range(i) for k in range(j)) if all(abs(np.linalg.norm(v[t[x]] - v[t[x - 1]]) - 1.0515) < 0.01 for x in range(3))])
            w = np.einsum("ij,ij->i", np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), v[f].mean(1)) < 0
            f[w] = f[w][:, ::-1]
            V_, N_, F_ = (P[:, None] + v * r).reshape(-1, 3), np.tile(v, (len(P), 1)), (f[None] + (np.arange(len(P)) * 12)[:, None, None]).reshape(-1, 3)
        s.out.append(dict(kind="round", name=name, V=V_, N=N_, F=F_, mat=mat))

    def group(s, name, loc=(0, 0, 0), scale=1.0, rot_=(0, 0, 0), parent=None):
        n = Node(name, parent)
        n.location, n.scale, n.rotation_euler = loc, scale if hasattr(scale, "__len__") else (scale,) * 3, tuple(math.radians(a) for a in rot_)
        s.nodes.append(n)
        rows, s.out = s.out, []
        parts = {}
        rank = {p: i for i, p in enumerate(s.order)}
        for w in rows:
            if w["kind"] == "round":
                p = str(s.part(w["name"], w["V"].mean(0)[None])[0]) if s.part else None
                parts.setdefault(p, []).append((w["mat"], w["V"], w["N"], None, w["F"]))
                continue
            C, T = w["C"], w["T"]
            nr = FC.normals(C, T)
            if s.part is None:
                who = np.full(len(T), None)
            elif w["col"] is None:
                who = np.full(len(T), str(s.part(w["name"], C.mean(0)[None])[0]), object)
            else:
                who = np.array([str(p) for p in s.part(w["name"], C[T].mean(1))], object)
            for p in dict.fromkeys(who):
                on = who == p if p is not None else np.ones(len(T), bool)
                k = int(on.sum())
                parts.setdefault(p, []).append((w["mat"], C[T[on]].reshape(-1, 3), np.repeat(nr[on], 3, 0), None if w["col"] is None else np.repeat(w["col"][on], 3, 0), np.arange(3 * k).reshape(-1, 3)))
            if w["wire"] is None:
                continue
            own = {}  # an edge between two parts turns gold with the part that is polished first
            for a, b, f in edges(C, T, w["angle"]):
                own.setdefault(min((who[i] for i in f), key=lambda p: rank.get(p, 0)), []).append((a, b))
            done = {}
            for p in sorted(own, key=lambda p: rank.get(p, 0)):
                e = np.array(own[p])
                parts[p].append((w["wire"], *(lambda v, n_, f_: (v, n_, None, f_))(*bars(C[e[:, 0]], C[e[:, 1]], w["r"], s.sides))))
                j = np.array([q for q in dict.fromkeys(e.ravel().tolist()) if q not in done])
                done.update(dict.fromkeys(j.tolist()))
                if len(j):
                    v, n_, f_ = balls(C[j], w["r"] * 1.3)
                    parts[p].append((w["wire"], v, n_, None, f_))
        if s.part is None:
            n.rows = parts.get(None, [])
        else:
            for p in sorted(parts, key=lambda p: rank.get(p, 99)):
                c = Node(p, n)
                c.rows = parts[p]
                s.nodes.append(c)
        return n


def shade(nodes, reach=0.6, strength=0.8, rays=48):
    """darken every facet by how much of its view is blocked nearby: chin, armpits, the floor beside things.
    A phone draws no such soft shadows by itself, so they are painted into the facets once."""
    from mathutils.bvhtree import BVHTree

    def place(n, P):
        while n is not None:
            P = (P * np.array(n.scale)) @ np.array(Euler(n.rotation_euler, "XYZ").to_matrix()).T + np.array(n.location)
            n = n.parent
        return P

    V_, F_, todo, o = [], [], [], 0
    for n in nodes:
        for r, (m, v, nr, c, f) in enumerate(n.rows):
            w = place(n, v)
            V_.append(w)
            F_.append(f + o)
            o += len(v)
            if c is not None:
                todo.append((n, r, w.reshape(-1, 3, 3)))
    tree = BVHTree.FromPolygons(np.concatenate(V_).tolist(), np.concatenate(F_).tolist())
    i = np.arange(rays) + 0.5
    h, a = np.sqrt(1 - i / rays), i * math.pi * (3 - math.sqrt(5))
    s_ = np.sqrt(1 - h * h)
    fan = np.stack([np.cos(a) * s_, np.sin(a) * s_, h], 1)  # more rays straight up than sideways, as light counts
    for n, r, t in todo:
        nr = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-9)
        x = np.cross(nr, np.where(np.abs(nr[:, 2:]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]]))
        x /= np.linalg.norm(x, axis=1, keepdims=True)
        y = np.cross(nr, x)
        d = fan[None, :, :1] * x[:, None] + fan[None, :, 1:2] * y[:, None] + fan[None, :, 2:] * nr[:, None]
        p = t.mean(1) + nr * 0.012
        hit = np.zeros(len(t))
        for j in range(len(t)):
            for k in range(rays):
                q = tree.ray_cast(p[j].tolist(), d[j, k].tolist(), reach)
                if q[0] is not None:
                    hit[j] += 1 - q[3] / reach
        m, v, nn, c, f = n.rows[r]
        n.rows[r] = (m, v, nn, c * np.repeat(1 - strength * hit / rays, 3)[:, None], f)


def pbr(m, tint):
    """a Blender material as glTF; colours that come from the facets stay in the file as vertex colours"""
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs
    get = lambda k, other: other if b[k].is_linked else b[k].default_value
    clear = b["Transmission Weight"].default_value > 0.5
    base = [1, 1, 1] if b["Base Color"].is_linked else [float(x) for x in b["Base Color"].default_value[:3]]
    num = lambda x: round(float(x), 4)
    d = dict(name=m.name, doubleSided=True, pbrMetallicRoughness=dict(baseColorFactor=[*map(num, base), 0.34 if clear else 1], metallicFactor=num(get("Metallic", 0.30)), roughnessFactor=num(get("Roughness", 0.13))))
    coat = get("Coat Weight", 0.9)
    if coat > 0.2:
        d["extensions"] = {"KHR_materials_clearcoat": dict(clearcoatFactor=num(coat), clearcoatRoughnessFactor=num(b["Coat Roughness"].default_value))}
    dull = float(b["Specular IOR Level"].default_value) / 0.5
    if dull < 0.99:
        d.setdefault("extensions", {})["KHR_materials_specular"] = dict(specularFactor=num(dull))
    glow = b["Emission Strength"].default_value
    if glow > 0:
        c = tint if b["Emission Color"].is_linked else b["Emission Color"].default_value[:3]
        d["emissiveFactor"] = [num(min(1, float(x) * glow)) for x in c]
    if clear:
        d["alphaMode"] = "BLEND"
    return d


loc = lambda v: [float(v[0]), float(v[2]), float(-v[1])]


def quat(e):
    q = Euler(e, "XYZ").to_quaternion()
    return [q.x, q.z, -q.y, q.w]


def write(path, root, nodes, moves=None, clip="move"):
    """root: name of the whole model; nodes: list of Node; moves(track) adds the animation"""
    js = dict(asset=dict(version="2.0", copyright="Nemwer, CC BY-SA 4.0", generator="Nemwer stone figures (design/3d), Python with numpy and Blender " + bpy.app.version_string), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(name=root, children=[])], meshes=[], materials=[], accessors=[], bufferViews=[])
    blob, mats, used, count = bytearray(), {}, {}, {}

    def put(a, typ, comp, target=None, lim=False, norm=False):
        while len(blob) % 4:
            blob.append(0)
        v = dict(buffer=0, byteOffset=len(blob), byteLength=a.nbytes)
        if target:
            v["target"] = target
        js["bufferViews"].append(v)
        blob.extend(a.tobytes())
        d = dict(bufferView=len(js["bufferViews"]) - 1, componentType=comp, count=len(a), type=typ)
        if norm:
            d["normalized"] = True
        if lim:
            d["min"], d["max"] = (np.atleast_1d(a.min(0)).tolist(), np.atleast_1d(a.max(0)).tolist())
        js["accessors"].append(d)
        return len(js["accessors"]) - 1

    for n in nodes:  # mean tone of every tinted material, for stones that glow
        for m, V_, N_, C_, F_ in n.rows:
            if C_ is not None:
                used.setdefault(m.name, []).append(C_.mean(0))
    index = {}
    turn = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1).astype("<f4")
    for n in nodes:
        d = dict(name=n.name)
        if any(abs(x) > 1e-9 for x in n.location):
            d["translation"] = loc(n.location)
        if any(abs(x) > 1e-9 for x in n.rotation_euler):
            d["rotation"] = quat(n.rotation_euler)
        sc = tuple(n.scale)
        if any(abs(x - 1) > 1e-9 for x in sc):
            d["scale"] = [float(sc[0]), float(sc[2]), float(sc[1])]
        prims, tri = [], 0
        for m in dict.fromkeys(r[0].name for r in n.rows):
            R = [r for r in n.rows if r[0].name == m]
            if m not in mats:  # two materials that differ only in their name become one
                look = pbr(R[0][0], np.mean(used[m], 0) if m in used else (1, 1, 1))
                same = [i for i, x in enumerate(js["materials"]) if {**x, "name": m} == look]
                mats[m] = same[0] if same else len(js["materials"])
                if not same:
                    js["materials"].append(look)
            V_ = np.concatenate([r[1] for r in R])
            N_ = np.concatenate([r[2] for r in R])
            N_ = N_ / np.maximum(np.linalg.norm(N_, axis=1, keepdims=True), 1e-9)
            o = np.cumsum([0] + [len(r[1]) for r in R])
            F_ = np.concatenate([r[4] + k for r, k in zip(R, o)])
            tri += len(F_)
            a = dict(POSITION=put(turn(V_), "VEC3", 5126, 34962, True), NORMAL=put(turn(N_), "VEC3", 5126, 34962))
            if R[0][3] is not None:
                c = np.c_[np.concatenate([r[3] for r in R]), np.ones(len(V_))]
                a["COLOR_0"] = put(np.round(np.clip(c, 0, 1) * 65535).astype("<u2"), "VEC4", 5123, 34962, norm=True)
            small = len(V_) < 65535
            prims.append(dict(attributes=a, indices=put(F_.astype("<u2" if small else "<u4").ravel(), "SCALAR", 5123 if small else 5125, 34963), material=mats[m]))
        if prims:
            d["mesh"] = len(js["meshes"])
            js["meshes"].append(dict(name=n.name, primitives=prims))
        index[n.name] = len(js["nodes"])
        js["nodes"].append(d)
        count[n.name] = tri
        up = js["nodes"][index[n.parent.name] if n.parent else 0]
        up.setdefault("children", []).append(index[n.name])
    if moves:
        ch, sm = [], []

        def track(node, what, t, v, mode="LINEAR"):
            v = [loc(x) for x in v] if what == "translation" else [quat([math.radians(a) for a in x]) for x in v] if what == "rotation" else [[x[0], x[2], x[1]] for x in v]
            sm.append(dict(input=put(np.array(t, "<f4"), "SCALAR", 5126, lim=True), output=put(np.array(v, "<f4"), "VEC4" if what == "rotation" else "VEC3", 5126), interpolation=mode))
            ch.append(dict(sampler=len(sm) - 1, target=dict(node=index[node], path=what)))

        moves(track)
        js["animations"] = [dict(name=clip, channels=ch, samplers=sm)]
    js["extensionsUsed"] = sorted({e for m in js["materials"] for e in m.get("extensions", {})})
    if not js["extensionsUsed"]:
        del js["extensionsUsed"]
    while len(blob) % 4:
        blob.append(0)
    js["buffers"] = [dict(byteLength=len(blob))]
    head = json.dumps(js, separators=(",", ":")).encode()
    head += b" " * (-len(head) % 4)
    with open(path, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, 28 + len(head) + len(blob)) + struct.pack("<I4s", len(head), b"JSON") + head + struct.pack("<I4s", len(blob), b"BIN\0") + bytes(blob))
    print(path, "triangles", sum(count.values()), "size", round((28 + len(head) + len(blob)) / 1e6, 3), "MB", {k: v for k, v in count.items() if v})
    return count
