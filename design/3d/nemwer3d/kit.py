"""The stone kit. Every figure is made of the same few things: facets cut from soft shapes, gold wires along their
edges, set stones, and a coin that stands for the sun."""

import math

import numpy as np

from . import facets, looks, studio
from .looks import LAPIS, RAW_LINE, RAW_STONE, SHUT_EYE
from .shapes import mesh, turn, vec


def circle(r, n, high=None):
    """n points round a circle, or round an oval"""
    return [(math.cos(a) * r, math.sin(a) * (high or r)) for a in np.linspace(0, 2 * np.pi, n + 1)[:-1]]


class Kit:
    """Collects the pieces of a figure.

    part(name, points) says for points of a piece to which part of the figure they belong. `order` lists the parts as
    they get polished, and `done` says how many of them are polished. Without `done`, everything is."""

    def __init__(self, part=None, order=(), done=None, seed=11):
        self.part, self.order, self.done = part, list(order), done
        self.rng = np.random.default_rng(seed)
        self.pieces = []
        self.lapis = looks.lapis()
        self.gold = looks.gold()
        self.raw_line = looks.plain("raw-line", RAW_LINE, 0.7)
        self.citrine = looks.plain("citrine", "#F2B233", 0.06, 1.0, 0.25, glow=0.35)
        self.night = looks.plain("night", "#070F22", 0.08, 1.0)
        self.shut = looks.plain("shut-eye", SHUT_EYE, 0.6)
        self.glint = looks.plain("glint", "#FFFFFF", 0.2, glow=0.6)

    def polished(self, name, points):
        """whether each of the points belongs to a part that is polished"""
        points = np.atleast_2d(points)
        if self.done is None:
            return np.ones(len(points), bool)
        if self.part is None:
            return np.full(len(points), self.done > 0)
        return np.array([self.order.index(p) < self.done for p in self.part(name, points)])

    def group(self, name, at=(0, 0, 0), size=1.0, turned=(0, 0, 0), parent=None):
        """everything that was made since the last group, as one thing that can be placed"""
        o = studio.group(name, parent)
        for piece in self.pieces:
            piece.parent = o
        self.pieces = []
        o.location, o.scale = at, (size,) * 3
        o.rotation_euler = tuple(math.radians(a) for a in turned)
        return o

    # --- facets ---

    def facet(self, name, shape, low, high, step, count, weight=None, symmetric=True, place=None, **how):
        """a soft shape between two corners, cut into facets. `count` is the number of their corners, `step` the
        fineness of the grid it is cut from, and place(points) moves the finished piece"""
        v, f = mesh(shape, low, high, step)
        C, T = facets.cut(v, f, shape, count, weight, symmetric)
        return self.lay(name, C, T, place=place, **how)

    def lay(self, name, C, T, r=0.0068, angle=9, place=None, tones=LAPIS, mat=None, wire=None, jitter=0.19, pairs=False):
        """facets from given corners and triangles. r is the thickness of the lines between them, wire their material,
        or False for none. No line is drawn between two facets that are less than `angle` degrees apart"""
        C, T = np.asarray(C, float), np.asarray(T)
        colour, light = self.shades(C, T, tones, jitter, pairs)
        if place is not None:
            C = place(C)
        on = self.polished(name, C[T].mean(1))
        rough = np.array(looks.linear(RAW_STONE)) * (1 + 0.55 * (light[:, None] - 0.4))
        o = facets.add_facets(name, C, T, np.where(on[:, None], colour, rough), on, mat or self.lapis)
        self.pieces.append(o)
        if wire is not False:
            E = facets.edges(C, T, angle)
            shining = [e for e in E if on[e[2]].any()]
            dull = [e for e in E if not on[e[2]].any()]
            if shining:
                self.pieces.append(facets.add_wires(name + "-gold", C, shining, wire or self.gold, r))
            if dull:
                self.pieces.append(facets.add_wires(name + "-line", C, dull, self.raw_line, r * 0.8))
        return o

    def shades(self, C, T, tones, jitter, pairs=False):
        """a colour for every facet: lighter towards the lamp above on the left, and each a little different.
        With `pairs`, two triangles that follow each other are the halves of one facet"""
        tone = np.array([looks.linear(c) for c in tones])
        n = facets.normals(C, T)
        differ = np.repeat(self.rng.normal(0, jitter, len(T) // 2 + 1), 2)[: len(T)] if pairs else self.rng.normal(0, jitter, len(T))
        k = np.clip(0.42 + 0.24 * n[:, 2] - 0.16 * n[:, 0] + differ, 0, 0.999) * (len(tone) - 1)
        i = k.astype(int)
        colour = tone[i] * (1 - (k - i))[:, None] + tone[np.minimum(i + 1, len(tone) - 1)] * (k - i)[:, None]
        return colour, k / max(1, len(tone) - 1)

    def box(self, name, centre, half, r=0.011, tones=("#0A1B40", "#102A5E", "#173A7C")):
        """a block with polished sides"""
        C = np.array([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float) * np.array(half, float) + np.array(
            centre, float
        )
        sides = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        T = np.array([t for q in sides for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3]))])
        return self.lay(name, C, T, r, tones=tones, jitter=0)

    def lathe(self, name, profile, sides, tones, mat=None, place=None, r=0.008, wire=None, start=0.0):
        """a turned piece with flat sides: a knob, a flask, a hammer head. The profile is (radius, height), from the
        bottom to the top, and `start` turns the first side, in parts of a side"""
        C, rings = [], []
        for radius, z in profile:
            if radius < 1e-6:
                rings.append([len(C)] * sides)
                C.append((0, 0, z))
                continue
            rings.append([len(C) + i for i in range(sides)])
            C += [
                (radius * math.cos(2 * math.pi * (i + start) / sides), radius * math.sin(2 * math.pi * (i + start) / sides), z)
                for i in range(sides)
            ]
        T = []
        for a, b in zip(rings, rings[1:]):
            for i in range(sides):
                j = (i + 1) % sides
                if a[i] != a[j]:
                    T.append((a[i], a[j], b[j]))
                if b[i] != b[j]:
                    T.append((a[i], b[j], b[i]))
        return self.lay(name, C, T, r, place=place, tones=tones, mat=mat, wire=wire, jitter=0.10)

    # --- set stones ---

    def stone(self, name, outline, centre, normal, up, depth, mat, rim=None, crown=0.55):
        """a flat stone with a bevelled edge. The outline is (right, up), seen from the front, and rim is the
        thickness of the gold wire round it"""
        low, high, normal = self.bevel(outline, centre, normal, up, depth, crown)
        n = len(low)
        back = np.array(centre, float) - normal * depth * 1.2
        F = (
            [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
            + [list(range(n, 2 * n))]
            + [[(i + 1) % n, i, 2 * n] for i in range(n)]
        )
        o = facets.add_mesh(name, np.vstack([low, high, back]), F, mat)
        self.pieces.append(o)
        if rim:
            self.line([*low, low[0]], rim, self.gold, name + "-rim")
        return o

    @staticmethod
    def bevel(outline, centre, normal, up, depth, crown):
        normal = np.array(normal, float)
        normal /= np.linalg.norm(normal)
        x = np.cross(up, normal)
        x /= np.linalg.norm(x)
        y = np.cross(normal, x)
        P, centre = np.array(outline, float), np.array(centre, float)
        low = centre + P[:, :1] * x + P[:, 1:] * y
        high = centre + P[:, :1] * x * crown + P[:, 1:] * y * crown + normal * depth
        return low, high, normal

    def coin(self, centre, r, n=12, normal=(0, -1, 0.18), up=(0, 0, 1), depth=0.04, rim=0.012, crown=0.62, name="sun"):
        """the sun: on every collar, and between the horns of the bull"""
        on = self.polished(name, centre)[0]
        return self.stone(name, circle(r, n), centre, normal, up, depth, self.citrine if on else self.shut, rim if on else None, crown)

    def eyes(self, x, y, z, size, place, R, side=0.46, tilt=0.04, rim=0.0095, pupil=(0.060, 0.082), lid=1.0):
        """two cut eyes, awake once they are polished. x, y, z is the middle of the left one before place(points) moves
        the head, R is how the head is turned, side how far the eyes look apart, tilt how far they look up, and
        lid < 1 lowers the upper lid. Every corner of the eye has to stand out of the head"""
        almond = np.array(
            [
                (-0.150, -0.030),
                (-0.105, 0.080),
                (-0.010, 0.136),
                (0.095, 0.128),
                (0.190, 0.062),
                (0.128, -0.062),
                (0.028, -0.118),
                (-0.080, -0.100),
            ]
        )
        almond[:, 1] = np.where(almond[:, 1] > 0, almond[:, 1] * lid, almond[:, 1])
        for d in (1, -1):
            out = almond * size * [d, 1]
            out = out if d > 0 else out[::-1]
            c = np.array([x * d, y, z])
            n = np.array([side * d, -1, tilt])
            n = n / np.linalg.norm(n)
            ahead, up = R @ vec(*n), R @ vec(0, 0, 1)
            on = self.polished(f"eye{d}", place(c))[0]
            self.stone(f"eye-bed{d}", out * 1.17, place(c), ahead, up, 0.022 * size, self.night, rim * size if on else None, 0.93)
            self.stone(
                f"eye{d}", out * 0.93, place(c + n * 0.020 * size), ahead, up, 0.040 * size, self.citrine if on else self.shut, None, 0.66
            )
            if on:
                black = [(px * size, py * size) for px, py in circle(pupil[0], 8, pupil[1])]
                self.stone(f"eye-pupil{d}", black, place(c + n * 0.059 * size), ahead, up, 0.008 * size, self.night, None, 0.85)
                light = c + n * 0.068 * size + np.array([-0.026 * size, 0, 0.036 * size])
                self.stone(f"eye-glint{d}", circle(0.021 * size, 5), place(light), ahead, up, 0.004 * size, self.glint, None, 0.9)

    # --- wires ---

    def line(self, points, r, mat=None, name="line", sides=6, taper=1.0):
        """a round wire. Without a material it is gold, or dull while its part is still raw"""
        P = np.asarray(points, float)
        rings, _ = self.pipe(P, np.gradient(P, axis=0), r, sides, taper)
        n = len(P)
        F = [
            [i * sides + j, i * sides + (j + 1) % sides, (i + 1) * sides + (j + 1) % sides, (i + 1) * sides + j]
            for i in range(n - 1)
            for j in range(sides)
        ]
        if not is_closed(P):
            F += [list(range(sides))[::-1], list(range((n - 1) * sides, n * sides))]
        mat = mat or (self.gold if self.polished(name, P.mean(0))[0] else self.raw_line)
        o = facets.add_mesh(name, rings.reshape(-1, 3), F, mat, smooth=True)
        self.pieces.append(o)
        return o

    @staticmethod
    def pipe(P, d, r, sides, taper):
        """rings of points round a line, and the directions they stick out to"""
        d = d / np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        if is_closed(P):
            t = P[1] - P[-2]
            d[0] = d[-1] = t / np.linalg.norm(t)
        u = np.cross(d[0], [0, 0, 1] if abs(d[0][2]) < 0.9 else [1, 0, 0])
        u /= np.linalg.norm(u)
        q = np.linspace(0, 2 * np.pi, sides + 1)[:-1]
        rings, out = [], []
        for i in range(len(P)):
            u = u - d[i] * (u @ d[i])
            u /= np.linalg.norm(u)
            m = np.cos(q)[:, None] * u + np.sin(q)[:, None] * np.cross(d[i], u)
            rings.append(P[i] + m * r * (1 - (1 - taper) * i / max(1, len(P) - 1)))
            out.append(m)
        return np.array(rings), np.array(out)

    def ring(self, centre, radius, r, mat=None, tilt=(0, 0), n=28, name="ring", sides=6):
        """a wire bent to a circle, tilted round x and y"""
        a = np.linspace(0, 2 * np.pi, n + 1)
        P = np.stack([np.cos(a) * radius, np.sin(a) * radius, a * 0], -1) @ (turn("x", tilt[0]) @ turn("y", tilt[1])).T + np.array(
            centre, float
        )
        P[-1] = P[0]
        return self.line(P, r, mat, name, sides)

    def beads(self, name, points, r, mat):
        """many small balls"""
        V = (np.asarray(points, float)[:, None] + facets.BALL * r).reshape(-1, 3)
        F = (facets.BALL_SIDES[None] + (np.arange(len(points)) * 12)[:, None, None]).reshape(-1, 3)
        o = facets.add_mesh(name, V, F, mat, smooth=True)
        self.pieces.append(o)
        return o


def is_closed(P):
    return np.linalg.norm(P[0] - P[-1]) < 1e-6
