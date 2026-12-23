"""An animal cell, cut open. The arrangement is true, the shapes are simplified and not to scale.

The two rows of beads on the rim stand for the double layer of the membrane, the two gold rings round the nucleus for
its double envelope. The parts carry the names that lessons use."""

import math

import numpy as np
from scipy.spatial import Delaunay

from nemwer3d.facets import BALL, BALL_SIDES
from nemwer3d.looks import EMERALD, IVORY, VIOLET, gem, plain, surface
from nemwer3d.shapes import sphere, spline, turn
from nemwer3d.studio import WIDE, Camera

ID = "animal-cell"
SIZE = WIDE
CAMERA = Camera((0, 0, -0.16), 10.4, -14, 44, 85)
LOOK = dict(scale=1.1, exposure=-0.05)
LAMPS = [
    ((-3.6, 3.6, 3.3), (0, 0, 0), 420, 1.8, (0.55, 0.75, 1)),
    ((4.4, 2.2, 1.5), (0, 0, 0), 420, 1.2, (1, 0.78, 0.42)),
    ((-0.8, -5.5, 4.1), (0, 0, 0), 120, 1.0, (1, 1, 1)),
]
REACH = 0.75  # how far the painted shadows reach

LONG, WIDE_, RIM = 1.62, 1.30, 0.125  # half length, half width and the thickness of the cut edge
BLUE = ("#123C8C", "#2A78D2", "#5FA9F2", "#A9D4FF")
FLOOR = ("#0A1A40", "#0F2857", "#173B7A")
EMBER = ("#7E1F14", "#C2452D", "#E8694B")
LILAC = ("#8E74DA", "#B9A5F2", "#DDD0FF")


# --- outlines and the shapes made from them ------------------------------------------------------
#
# An outline is a function: outline(n, inset, start) gives n points round it, `inset` further in.


def membrane_outline(n, inset, start=0.0):
    """an oval that isn't quite regular"""
    a = 2 * np.pi * (np.arange(n) + start) / n
    k = 1 + (0.018 * np.sin(2 * a + 0.5) + 0.012 * np.sin(3 * a + 1.1))
    return np.c_[np.cos(a) * (LONG - inset) * k, np.sin(a) * (WIDE_ - inset) * k]


def bean(half, radius):
    """two half circles, joined by straight lines"""

    def outline(n, inset, start=0.0):
        r = radius - inset
        way = (4 * half + 2 * np.pi * r) * ((np.arange(n) + start) / n)
        out = []
        for q in way:
            if q < 2 * half:
                out.append((-half + q, -r))
            elif q < 2 * half + np.pi * r:
                t = (q - 2 * half) / r - np.pi / 2
                out.append((half + r * np.cos(t), r * np.sin(t)))
            elif q < 4 * half + np.pi * r:
                out.append((half - (q - 2 * half - np.pi * r), r))
            else:
                t = (q - 4 * half - np.pi * r) / r + np.pi / 2
                out.append((-half + r * np.cos(t), r * np.sin(t)))
        return np.array(out)

    return outline


at_height = lambda P, z: np.c_[P, np.full(len(P), z)]
closed = lambda P: np.vstack([P, P[:1]])


def even_steps(P, step):
    """points at equal distances along a closed line"""
    Q = closed(P)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    n = int(s[-1] / step)
    t = np.arange(n) * s[-1] / n
    return np.c_[np.interp(t, s, Q[:, 0]), np.interp(t, s, Q[:, 1])]


def between(a, b, na, nb):
    """triangles between two rings with different numbers of points, which start at a and at b"""
    T, i, j = [], 0, 0
    while i < na or j < nb:
        if j >= nb or (i < na and (i + 1) / na <= (j + 1) / nb):
            T.append((a + i % na, b + j % nb, a + (i + 1) % na))
            i += 1
        else:
            T.append((a + i % na, b + j % nb, b + (j + 1) % nb))
            j += 1
    return T


def closed_bowl(C, rings, bottom):
    """triangles of a bowl from its rings (start, number of points), closed with one more corner at the bottom"""
    T = [t for (a, na), (b, nb) in zip(rings, rings[1:]) for t in between(a, b, na, nb)]
    a, n = rings[-1]
    C.append(bottom)
    return T + [(a + i, len(C) - 1, a + (i + 1) % n) for i in range(n)]


def bowl(kit, name, outline, levels, r=0.008, seed=3, uneven=0.0, place=np.asarray, **look):
    """a cut stone bowl. The levels are (points, inset, height), from the rim to the bottom"""
    g = np.random.default_rng(seed)
    C, rings = [], []
    for k, (n, inset, z) in enumerate(levels):
        shift = np.zeros((n, 3)) if k == 0 else g.normal(0, uneven, (n, 3))
        rings.append((len(C), n))
        C += (at_height(outline(n, inset, 0.5 * (k % 2)), z) + shift).tolist()
    a, n = rings[-1]
    T = closed_bowl(C, rings, np.mean(C[a : a + n], 0).tolist())
    kit.lay(name, place(np.array(C)), T, r, **look)


def quads(kit, name, C, Q, r, angle=9, **look):
    kit.lay(name, C, [t for a, b, c, d in Q for t in ((a, b, c), (a, c, d))], r, angle, pairs=True, **look)


def band(kit, name, A, B, **look):
    """a ribbon between two closed lines with the same number of points"""
    n = len(A)
    quads(kit, name, [*A, *B], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 0.006, **look)


def sideways(P):
    """for every point of a line, the direction to its left"""
    d = np.gradient(P, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    return np.c_[-d[:, 1], d[:, 0], d[:, 0] * 0]


def wall(kit, name, P, profile, r, around=True, angle=9, wide=None, end=None, **look):
    """a wall along a line. profile(i) lists its cross-section at point i as (to the left, up). With `around`, the
    cross-section is closed at the bottom"""
    P = np.asarray(P, float)
    N = sideways(P)
    w = np.ones(len(P)) if wide is None else wide
    C = [P[i] + N[i] * a * w[i] + np.array([0, 0, u]) for i in range(len(P)) for a, u in profile(i)]
    n, m = len(P), len(profile(0))
    sides = m if around else m - 1
    Q = [(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n - 1) for j in range(sides)]
    quads(kit, name, C, Q, r, angle, **look)
    for e, first in ((0, around), (n - 1, not around)):
        T = [(0, j, j + 1) if first else (0, j + 1, j) for j in range(1, m - 1)]
        kit.lay(f"{name}-end{e}", C[e * m : e * m + m], T, r if end is None else end, **{**look, "jitter": 0})


def spread(P, n, g):
    """n points, spread evenly among many"""
    C = P[g.choice(len(P), n, replace=False)]
    for _ in range(25):
        nearest = np.argmin(((P[:, None] - C[None]) ** 2).sum(-1), 1)
        C = np.array([P[nearest == k].mean(0) if (nearest == k).any() else C[k] for k in range(n)])
    return C


# --- the parts -----------------------------------------------------------------------------------


def membrane(kit):
    levels = [(44, 0, 0), (40, 0.03, -0.17), (32, 0.15, -0.40), (22, 0.42, -0.62), (12, 0.85, -0.80)]
    bowl(kit, "wall", membrane_outline, levels, 0.009, 5, 0.012)
    line = lambda n, inset, z=0: at_height(membrane_outline(n, inset), z)
    band(kit, "rim", line(160, 0.0), line(160, RIM), tones=("#1A4FA8", "#2A78D2", "#4F9AE8"), wire=False, jitter=0.03)
    band(kit, "inner", line(56, RIM), line(56, RIM + 0.03, -0.17), jitter=0.10)
    for inset in (0.026, RIM - 0.026):
        kit.beads("lipids", at_height(even_steps(membrane_outline(400, inset), 0.060), 0.012), 0.0265, kit.gold)
    kit.group("cell-membrane")


def cytoplasm(kit, top=-0.135):
    """a polished floor, but a quiet one, without bright mirrors behind the parts"""
    g = np.random.default_rng(8)
    P = g.uniform(-1, 1, (6000, 2))
    n = 120
    C = spread(P[(P**2).sum(1) < 0.985], n, g)
    edge = membrane_outline(56, RIM + 0.028)
    C = np.vstack([C * 0.94 * np.array([LONG - RIM, WIDE_ - RIM]), edge])
    z = np.r_[top + g.normal(0, 0.016, n), np.full(len(edge), top)]
    floor = gem("floor", 0.42, 0)
    b = surface(floor).inputs
    b["Coat Weight"].default_value, b["Coat Roughness"].default_value, b["Specular IOR Level"].default_value = 0.25, 0.30, 0.30
    kit.lay("floor", np.c_[C, z], Delaunay(C).simplices, 0.003, tones=FLOOR, mat=floor, wire=False, jitter=0.20)
    kit.group("cytoplasm")


def nucleus(kit, centre=(-0.42, 0.14, 0.02), R=0.52):
    """a ball with its cap cut off, so that one can look in from above"""
    centre = np.array(centre)
    n = np.array([0.52, -0.34, 0.78])  # the direction it opens to
    n /= np.linalg.norm(n)
    d = 0.15  # how far from the middle it is cut
    opening = math.sqrt(R * R - d * d)
    x = np.cross([0, 0, 1], n)
    x /= np.linalg.norm(x)
    y = np.cross(n, x)
    in_place = lambda Q: centre + n * d + Q[:, :1] * x + Q[:, 1:2] * y + Q[:, 2:] * n
    angles = lambda m, start=0: 2 * np.pi * (np.arange(m) + start) / m
    ring = lambda m, r, h=0: np.c_[np.cos(angles(m)) * r, np.sin(angles(m)) * r, np.full(m, h)]

    first = math.acos(d / R)
    C, rings, g = [], [], np.random.default_rng(2)
    for k, (m, more) in enumerate(((26, 0), (26, 0.30), (24, 0.62), (19, 0.96), (13, 1.32), (6, 1.66))):
        a, th = angles(m, 0.5 * (k % 2)), first + more
        P = np.c_[np.cos(a) * R * math.sin(th), np.sin(a) * R * math.sin(th), np.full(m, R * math.cos(th) - d)]
        if k:
            P = P + g.normal(0, 0.014, P.shape)
        P = P + np.array([0, 0, d])
        P = P / np.linalg.norm(P, axis=1, keepdims=True) * R - np.array([0, 0, d])
        rings.append((len(C), m))
        C += P.tolist()
    T = closed_bowl(C, rings, [0, 0, -R - d])
    kit.lay("shell", in_place(np.array(C)), T, 0.0075, tones=VIOLET, mat=gem("envelope", 0.10, 0.10))
    w = 0.062
    band(
        kit,
        "envelope-rim",
        in_place(ring(64, opening)),
        in_place(ring(64, opening - w)),
        tones=("#5A3FB0", "#7656C9", "#9C80E6"),
        mat=gem("envelope-rim", 0.12, 0.10),
        wire=False,
        jitter=0.03,
    )
    band(
        kit,
        "envelope-inside",
        in_place(ring(32, opening - w)),
        in_place(ring(32, opening - w - 0.01, -0.05)),
        tones=VIOLET,
        mat=gem("envelope-inside", 0.14, 0.08),
        wire=False,
        jitter=0.10,
    )
    for r in (opening, opening - w):
        kit.line(closed(in_place(ring(64, r, 0.004))), 0.0125)

    g = np.random.default_rng(9)
    m = 46
    P = g.uniform(-1, 1, (3000, 2))
    Q = spread(P[(P**2).sum(1) < 0.97], m, g)
    Q = np.vstack([Q * (opening - w) * 0.92, ring(32, opening - w - 0.008)[:, :2]])
    z = np.r_[-0.045 + g.normal(0, 0.010, m), np.full(32, -0.048)]
    kit.lay(
        "plasm", in_place(np.c_[Q, z]), Delaunay(Q).simplices, 0.003, tones=LILAC, mat=gem("plasm", 0.16, 0.06), wire=False, jitter=0.18
    )
    kit.group("nucleus")

    c = in_place(np.array([[-0.07, 0.03, 0.03]]))[0]
    kit.facet(
        "ball",
        sphere(tuple(c), 0.150),
        tuple(c - 0.18),
        tuple(c + 0.18),
        0.012,
        26,
        symmetric=False,
        r=0.0062,
        tones=("#2E1D6E", "#4A33A0", "#7656C9"),
        mat=gem("nucleolus", 0.08, 0.10),
    )
    kit.group("nucleolus")

    t = np.linspace(0, 6 * np.pi, 420)  # a thread that winds round the nucleolus three times
    k = 0.292 + 0.060 * np.sin(2.3333 * t + 0.4) + 0.034 * np.sin(5.6667 * t + 1.9) + 0.020 * np.sin(9.3333 * t)
    a = t + 0.16 * np.sin(3.6667 * t)
    thread = np.c_[np.cos(a) * k, np.sin(a) * k, -0.030 + 0.012 * np.sin(4.3333 * t)]
    thread[-1] = thread[0]
    kit.line(in_place(thread), 0.0070, sides=5)
    kit.group("dna")


def rough_er(kit, c=(-0.42, 0.14)):
    """one folded sheet that grows out of the envelope of the nucleus and winds round it, dotted with ribosomes"""
    arc = lambda r, a, b, m: [(c[0] + r * math.cos(t), c[1] + r * 0.985 * math.sin(t)) for t in np.radians(np.linspace(a, b, m))]

    def fold(r0, r1, a, s, m=5):
        """a half circle from one arc to the next"""
        middle, half, a = (r0 + r1) / 2, abs(r1 - r0) / 2, math.radians(a)
        at = np.array([c[0] + middle * math.cos(a), c[1] + middle * 0.985 * math.sin(a)])
        u = np.array([math.cos(a), math.sin(a)])
        v = np.array([-u[1], u[0]]) * s
        k = -1 if r0 < r1 else 1
        return [tuple(at + half * (u * k * math.cos(q) + v * math.sin(q))) for q in np.linspace(0, np.pi, m + 2)[1:-1]]

    r1, r2, r3 = 0.655, 0.790, 0.925
    root = [arc(r, a, a, 1)[0] for r, a in ((0.470, -174), (0.565, -169), (0.632, -161))]
    P = root + arc(r1, -150, 58, 19) + fold(r1, r2, 58, 1) + arc(r2, 58, -140, 19) + fold(r2, r3, -140, -1) + arc(r3, -140, 34, 18)
    P = np.array([(x, y, 0) for x, y in P])
    high = np.interp(np.arange(len(P)), [0, len(P) - 1], [0.20, 0.135])
    w = 0.034
    profile = lambda i: [(-w, -0.15), (-w, high[i] - 0.030), (-w * 0.42, high[i]), (w * 0.42, high[i]), (w, high[i] - 0.030), (w, -0.15)]
    wall(kit, "sheets", P, profile, 0.0070, around=False, angle=11, tones=BLUE, mat=gem("sheets", 0.10, 0.10), jitter=0.12)
    kit.group("rough-er")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    t = np.arange(0.09, s[-1] - 0.02, 0.155)
    beads = np.c_[np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1]), np.interp(t, s, high) + 0.016]
    kit.beads("ribosomes", beads, 0.030, plain("pearl", "#F8F1E2", 0.18, 1.0))
    kit.group("ribosomes")


def golgi(kit):
    """five curved sacs. The side that bulges looks to the ER and receives, the hollow side sends vesicles to the membrane"""
    green = gem("golgi", 0.09, 0.10)
    for i in range(5):
        half = 0.315 - 0.024 * abs(i - 1.6)
        u = np.linspace(-half, half, 9)
        P = np.c_[0.74 + 0.088 * i - 0.060 * (1 - (u / half) ** 2), 0.60 + u * 0.98, u * 0]
        w, t = 0.034, 0.125 + 0.022 * i - 0.006 * i * i
        profile = lambda _: [(-w, -0.15), (-w, t - 0.026), (-w * 0.4, t), (w * 0.4, t), (w, t - 0.026), (w, -0.15)]
        wall(kit, f"sac{i}", P, profile, 0.0050, angle=11, wide=1 + 0.55 * (np.abs(u) / half) ** 4, tones=EMERALD, mat=green, jitter=0.12)
    kit.group("golgi-apparatus")
    for i, (at, r) in enumerate(
        (((0.585, 0.40, 0.03), 0.044), ((1.21, 0.56, -0.03), 0.052), ((1.27, 0.38, -0.02), 0.046), ((1.12, 0.24, -0.05), 0.044))
    ):
        kit.lay(f"vesicle{i}", BALL @ turn("x", 20 * i).T * r + np.array(at), BALL_SIDES, 0.0055, tones=EMERALD, mat=green)
    kit.group("vesicles")


def mitochondria(kit):
    """cut open lengthwise, so that the folds of the inner membrane show"""
    outside, inside, fold = gem("mitochondrion", 0.09, 0.10), gem("mitochondrion-inside", 0.20, 0.05), gem("fold", 0.16, 0.05)
    R, top, w = 0.150, 0.075, 0.034
    for i, (at, angle, half) in enumerate((((0.60, -0.68), 20, 0.25), ((-0.78, -0.86), -24, 0.21), ((1.22, -0.16), 80, 0.20))):
        turned = turn("z", angle).T.astype(float)
        place = lambda C: np.asarray(C, float) @ turned + np.array([*at, 0])
        outline = bean(half, R)
        line = lambda n, inset, z: place(at_height(outline(n, inset), z))
        levels = [(22, 0.012, top), (22, -0.004, top - 0.075), (18, 0.045, top - 0.165), (10, 0.10, top - 0.225)]
        bowl(kit, f"mito{i}", outline, levels, 0.0070, 4 + i, 0.004, place, tones=EMBER, mat=outside)
        band(
            kit,
            f"mito-rim{i}",
            line(72, 0.012, top),
            line(72, 0.012 + w, top),
            tones=("#D9583C", "#E8694B", "#F58C6E"),
            mat=outside,
            wire=False,
            jitter=0.03,
        )
        band(
            kit,
            f"mito-inside{i}",
            line(40, 0.012 + w, top),
            line(40, 0.012 + w + 0.006, top - 0.070),
            tones=EMBER,
            mat=inside,
            wire=False,
            jitter=0.10,
        )
        C = np.vstack([line(40, 0.012 + w, top - 0.068), place([[0, 0, top - 0.068]])])
        kit.lay(
            f"mito-floor{i}",
            C,
            [(k, (k + 1) % 40, 40) for k in range(40)],
            0.003,
            tones=("#5E140C", "#7E1F14", "#9A2C1D"),
            mat=inside,
            wire=False,
            jitter=0.1,
        )
        for inset in (0.012, 0.012 + w):
            kit.line(closed(line(72, inset, top + 0.003)), 0.0088, sides=5)
        k, a = 9, R - 0.012 - w - 0.004
        zigzag = [
            (-half - 0.035 + (2 * half + 0.07) * j / (k - 1), (a if j % 2 else -a) * (0.80 if j in (0, k - 1) else 1), 0) for j in range(k)
        ]
        P = place(spline(zigzag, 40))
        P[:, 2] = 0
        profile = lambda _: [
            (-0.0165, top - 0.07),
            (-0.0165, top - 0.004),
            (-0.007, top + 0.010),
            (0.007, top + 0.010),
            (0.0165, top - 0.004),
            (0.0165, top - 0.07),
        ]
        wall(kit, f"crista{i}", P, profile, 0.003, tones=IVORY, mat=fold, wire=False, jitter=0.05)
    kit.group("mitochondria")


def small_parts(kit):
    for i, (at, r, count) in enumerate(
        (
            ((0.16, -0.92, -0.03), 0.112, 26),
            ((-0.02, 1.0, -0.03), 0.095, 22),
            ((0.42, 0.98, -0.05), 0.074, 18),
            ((-1.22, 0.30, -0.05), 0.080, 18),
        )
    ):
        at = np.array(at)
        kit.facet(
            f"lysosome{i}",
            sphere(tuple(at), r),
            tuple(at - r - 0.03),
            tuple(at + r + 0.03),
            r / 9,
            count,
            symmetric=False,
            r=0.0060,
            tones=("#5A3FB0", "#8E74DA", "#C9B8FA"),
            mat=gem("lysosome", 0.08, 0.10),
        )
    kit.group("lysosomes")
    for c, axis in (((0.60, -0.06, 0.00), 0), ((0.775, 0.055, 0.00), 1)):  # two centrioles, at a right angle
        across = [i for i in range(3) if i != axis]
        for k in range(9):
            t = 2 * math.pi * k / 9
            a = np.array(c, float)
            a[across] += np.array([math.cos(t), math.sin(t)]) * 0.062
            b = a.copy()
            a[axis] -= 0.10
            b[axis] += 0.10
            kit.line([a, b], 0.0185, plain("rod", "#F3EBDD", 0.25, 0.6))
        for s in (-0.055, 0.055):
            at = np.array(c, float)
            at[axis] += s
            kit.ring(at, 0.083, 0.008, None, (0, 90) if axis == 0 else (90, 0), 20, sides=5)
    kit.group("centrosome")


def build(kit):
    for part in (membrane, cytoplasm, nucleus, rough_er, golgi, mitochondria, small_parts):
        part(kit)
