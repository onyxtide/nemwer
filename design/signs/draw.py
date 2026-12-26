"""Draws the sign of every subject, the suns and the icons, and writes them as SVG files.

    python3 design/signs/draw.py

Needs only numpy. A sign sits on a grid of 64 x 64 and is made from the shapes of the logo: strokes that
get thinner, leaves, and exactly one disc. The disc is the learner's sun in that subject. It is hollow
before they start and gold once they have, so every sign is written twice: signs/<id>.svg is the one in
gold and signs/new/<id>.svg the hollow one.

To add a subject, add it to SIGNS and run the script again. Look at the result at 24 pixels too, because
that is the smallest size the app uses.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent

# ---------------------------------------------------------------------------------------------- curves


def number(x: float) -> str:
    text = f"{x:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


def point(p) -> str:
    return f"{number(p[0])} {number(p[1])}"


def _on_curve(p, t):
    t = np.atleast_1d(t)[:, None]
    return (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t * t * p[2] + t**3 * p[3]


def _fit_once(points, u, start, end):
    b0, b1, b2, b3 = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u**3
    a1, a2 = b1[:, None] * start, b2[:, None] * end
    matrix = np.array([[np.sum(a1 * a1), np.sum(a1 * a2)], [np.sum(a1 * a2), np.sum(a2 * a2)]])
    rest = points - ((b0 + b1)[:, None] * points[0] + (b2 + b3)[:, None] * points[-1])
    right = np.array([np.sum(a1 * rest), np.sum(a2 * rest)])
    length = np.hypot(*(points[-1] - points[0]))
    if abs(np.linalg.det(matrix)) > 1e-12:
        k1, k2 = np.linalg.solve(matrix, right)
    else:
        k1 = k2 = length / 3
    if k1 < 1e-6 * length or k2 < 1e-6 * length:
        k1 = k2 = length / 3
    return np.array([points[0], points[0] + start * k1, points[-1] + end * k2, points[-1]])


def _closer(p, points, u):
    """one step of Newton's method: move every parameter to the nearest place on the curve"""
    t = u[:, None]
    gap = _on_curve(p, u) - points
    first = 3 * (1 - t) ** 2 * (p[1] - p[0]) + 6 * (1 - t) * t * (p[2] - p[1]) + 3 * t * t * (p[3] - p[2])
    second = 6 * (1 - t) * (p[2] - 2 * p[1] + p[0]) + 6 * t * (p[3] - 2 * p[2] + p[1])
    top, bottom = np.sum(gap * first, 1), np.sum(first * first, 1) + np.sum(gap * second, 1)
    bottom[np.abs(bottom) < 1e-12] = 1e-12
    return np.clip(u - top / bottom, 0, 1)


def fit(points, tolerance, start=None, end=None, depth=0):
    """Schneider's algorithm: as few Bézier curves as possible through the points"""
    points = np.asarray(points, float)
    unit = lambda v: v / np.hypot(*v)
    start = unit(points[1] - points[0]) if start is None else start
    end = unit(points[-2] - points[-1]) if end is None else end
    if len(points) <= 3:
        length = np.hypot(*(points[-1] - points[0])) / 3
        return [np.array([points[0], points[0] + start * length, points[-1] + end * length, points[-1]])]
    way = np.r_[0, np.cumsum(np.hypot(*np.diff(points, axis=0).T))]
    u = way / way[-1]
    best = None
    for _ in range(40):
        curve = _fit_once(points, u, start, end)
        error = np.hypot(*(_on_curve(curve, u) - points).T)
        if best is None or error.max() < best[0]:
            best = (error.max(), curve, int(error.argmax()))
        if error.max() < tolerance:
            return [curve]
        u = np.maximum.accumulate(_closer(curve, points, u))
    if depth > 10:
        return [best[1]]
    i = min(max(best[2], 3), len(points) - 4)
    middle = unit(points[i + 1] - points[i - 1])
    return fit(points[: i + 1], tolerance, start, -middle, depth + 1) + fit(points[i:], tolerance, middle, end, depth + 1)


def path(curves, move=True) -> str:
    text = "M" + point(curves[0][0]) if move else ""
    return text + "".join("C" + " ".join(point(p) for p in curve[1:]) for curve in curves)


def spline(points, n=80):
    """a smooth line through all points (Catmull-Rom)"""
    p = np.array(points, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    pieces, out = len(p) - 3, []
    steps = max(8, n // pieces)
    for i in range(pieces):
        a, b, c, d = p[i : i + 4]
        for t in np.linspace(0, 1, steps, endpoint=(i == pieces - 1)):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t**3))
    return np.array(out)


# ---------------------------------------------------------------------------------------------- shapes


def stroke(points, *widths, smooth=True) -> str:
    """A stroke whose width changes along the way. An end wider than 1.2 is round, a thinner one is a point."""
    if smooth and len(points) > 2:
        line = spline(points)
    elif len(points) == 2:
        a, b = np.array(points[0]), np.array(points[1])
        line = np.array([a + (b - a) * t for t in np.linspace(0, 1, 12)])
    else:
        line = np.array(points, float)
    way = np.r_[0, np.cumsum(np.hypot(*np.diff(line, axis=0).T))]
    half = np.interp(way / way[-1], np.linspace(0, 1, len(widths)), widths) / 2
    along = np.gradient(line, axis=0)
    along /= np.hypot(*along.T)[:, None]
    across = np.c_[-along[:, 1], along[:, 0]] * half[:, None]
    left, right = line + across, line - across

    def cap(r, to):
        return f"A{number(r)} {number(r)} 0 0 0 {point(to)}" if r > 0.6 else None

    text = path(fit(left, 0.09)) + (cap(half[-1], right[-1]) or "L" + point(right[-1]))
    text += path(fit(right[::-1], 0.09), move=False) + (cap(half[0], left[0]) or "")
    return f'<path d="{text}Z"/>'


def leaf(tip, end, width, bend=0) -> str:
    """a leaf between two points; `bend` pushes its middle to one side"""
    a, b = np.array(tip, float), np.array(end, float)
    v = b - a
    side = np.array([-v[1], v[0]]) / np.hypot(*v)
    one, two = side * (width * 0.667 + bend), side * (-width * 0.667 + bend)
    there = f"C{point(a + v * 0.25 + one)} {point(a + v * 0.75 + one)} {point(b)}"
    back = f"C{point(b - v * 0.25 + two)} {point(b - v * 0.75 + two)} {point(a)}"
    return f'<path d="M{point(a)}{there}{back}Z"/>'


def arc(cx, cy, rx, ry, start, end, *widths, turn=0) -> str:
    t = np.radians(np.linspace(start, end, 60))
    x, y = rx * np.cos(t), ry * np.sin(t)
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return stroke(np.c_[cx + x * c - y * s, cy + x * s + y * c], *widths, smooth=False)


def outline(d, width) -> str:
    return f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{width}" stroke-linejoin="round"/>'


def hexagon(cx, cy, r, width, corner=5) -> str:
    corners = [(cx + r * math.sin(math.radians(60 * k)), cy - r * math.cos(math.radians(60 * k))) for k in range(6)]
    text = ""
    for i in range(6):
        p, a, b = np.array(corners[i]), np.array(corners[i - 1]), np.array(corners[(i + 1) % 6])
        before = p + (a - p) / np.hypot(*(a - p)) * corner
        after = p + (b - p) / np.hypot(*(b - p)) * corner
        text += ("M" if i == 0 else "L") + f"{point(before)}Q{point(p)} {point(after)}"
    return outline(text + "Z", width)


def bitten(cx, cy, r, bx, by, br) -> str:
    """a disc with a round bite out of it"""
    d = math.hypot(bx - cx, by - cy)
    a = (r * r - br * br + d * d) / (2 * d)
    h = math.sqrt(r * r - a * a)
    ux, uy = (bx - cx) / d, (by - cy) / d
    mx, my = cx + a * ux, cy + a * uy
    p, q = (mx - h * uy, my + h * ux), (mx + h * uy, my - h * ux)
    text = f"M{point(p)}A{r} {r} 0 1 1 {point(q)}A{br} {br} 0 0 0 {point(p)}Z"
    return f'<path d="{text}" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'


def wing_case(side) -> str:
    x = lambda a: number(32 + side * a)
    curve = f"C{x(9)} 32.6 {x(16.6)} 36.4 {x(16.6)} 45C{x(16.6)} 54 {x(9.6)} 60 {x(1.7)} 61.4Z"
    return f'<path d="M{x(1.7)} 33.4{curve}"/>'


def capsule() -> str:
    full = '<path d="M24.4 20.6H9.6a9.4 9.4 0 0 0 0 18.8H24.4Z"/>'
    return f'<g transform="rotate(-45 26 30)">{full}{outline("M29.8 23H42.4a7 7 0 0 1 0 14H29.8Z", 4.8)}</g>'


def gear() -> str:
    text = ""
    for tooth in range(8):
        for angle, r in ((-13.5, 22), (-8.2, 28.6), (8.2, 28.6), (13.5, 22)):
            t = math.radians(45 * tooth + angle)
            text += ("L" if text else "M") + point((32 + r * math.sin(t), 32 - r * math.cos(t)))
    hole = "ZM32 17.6a14.4 14.4 0 1 0 0 28.8a14.4 14.4 0 1 0 0-28.8Z"
    line = 'stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"'
    return f'<path fill-rule="evenodd" d="{text}{hole}" {line}/>'


def wave():
    """a wave packet, left half; the right half is the same turned round"""
    height = lambda x: 40 * math.exp(-(((x - 32) / 14.6) ** 2))
    return [(x, 33 - height(x) * math.sin((x - 32) * 0.262)) for x in np.linspace(1.5, 20.3, 40)]


def galaxy_arm(side):
    out = []
    for k in np.linspace(0, 1, 60):
        a, r = math.radians(205 * k - 60), 11.5 + 17.5 * k**1.15
        out.append((32 + side * r * math.cos(a), 32 + side * r * 0.92 * math.sin(a)))
    return out


def round_leaf(start) -> str:
    """a leaf on its stalk that bends round the middle of the sign and away from it"""
    k = np.linspace(0, 1, 60)
    t, r = np.radians(start + 116 * k), 18 + 11.5 * k
    blade = 11 * np.sin(np.pi * np.clip((k - 0.2) / 0.8, 0, 1)) ** 0.8
    return stroke(np.c_[32 + r * np.cos(t), 33 + r * np.sin(t)], *np.where(k < 0.5, np.maximum(blade, 3.2), blade), smooth=False)


def cell_wall() -> str:
    r = lambda t, size: size + 1.6 * math.sin(3 * t + 0.4)
    wall = [
        ((r(t, 26) + 0.1 * math.sin(3 * t + 0.4) + math.cos(2 * t)) * math.cos(t) + 32, r(t, 24) * math.sin(t) + 32.5)
        for t in np.linspace(0, 2 * math.pi, 73)
    ]
    return outline(path(fit(np.array(wall), 0.12)) + "Z", 4.8)


def strand(side, start, end):
    """one strand of the double helix"""
    return [(32 + side * 14.5 * math.sin((y - 32) / 26 * math.pi), y) for y in np.linspace(start, end, 50)]


def bars(*ends):
    return [stroke([a, b], 5, 5) for a, b in ends]


# ----------------------------------------------------------------------------------------------- signs

# subject: the disc (x, y, radius), then the shapes around it
SIGNS = {
    "mathematics": (
        (39, 28, 7),
        stroke([(12, 7), (12, 53.5)], 1.6, 5),
        stroke([(9.6, 52), (57, 52)], 5, 1.6),
        stroke([(18.5, 44.5), (24.5, 42.8), (30, 38.4)], 1, 4.6),
        stroke([(46, 17.8), (50, 11.5), (52.5, 6)], 4.6, 3.4),
    ),
    "physics": (
        (47, 43, 8.5),
        stroke([(17, 8.5), (47, 8.5)], 5, 5),
        stroke([(32, 10), (41.8, 32.2)], 3.4, 3.4),
        stroke([(11, 39), (15.5, 49), (24, 56), (36, 58.5)], 0.8, 4.4, 5),
    ),
    "quantum-mechanics": (
        (32, 33, 8.6),
        stroke(wave(), 1, 3.4, 4.8, 4.8, smooth=False),
        stroke([(64 - x, 66 - y) for x, y in wave()], 1, 3.4, 4.8, 4.8, smooth=False),
    ),
    "quantum-computing": (
        (48.6, 15.4, 7),
        arc(31, 35, 23.5, 23.5, -24, 280, 4.8, 4.8),
        arc(31, 35, 18.6, 6.8, 4, 176, 0.8, 4.4, 0.8),
        arc(31, 35, 18.6, 6.8, 192, 254, 0.8, 2.6, 2.2),
        stroke([(31, 35), (42.6, 22)], 6, 3.4),
    ),
    "astrophysics": (
        (32, 32, 7.6),
        stroke(galaxy_arm(1), 5.4, 6.4, 4.2, 0.8, smooth=False),
        stroke(galaxy_arm(-1), 5.4, 6.4, 4.2, 0.8, smooth=False),
    ),
    "space-science": (
        (32, 32, 13.5),
        arc(32, 32, 30, 9.5, 28, 152, 1.2, 5.4, 1.2, turn=-22),
        arc(32, 32, 30, 9.5, -30, 24, 0.8, 3.4, 1.2, turn=-22),
        arc(32, 32, 30, 9.5, 156, 210, 1.2, 3.4, 0.8, turn=-22),
    ),
    "chemistry": ((32, 32, 8.4), hexagon(32, 32, 25, 5)),
    "biochemistry": ((46.5, 17.5, 8.2), bitten(27, 36.5, 23.5, 46.5, 17.5, 12.6)),
    "biophysics": (
        (32, 14, 7.4),
        leaf((20, 14), (20, 58), 13.5, 2.4),
        leaf((44, 58), (44, 14), 13.5, 2.4),
        *[stroke([(x, y), (x + 8.1, y)], 4.4, 4.4) for x in (2.5, 53.4) for y in (29, 43)],
    ),
    "biology": (
        (50, 14, 7.2),
        stroke([(32, 60), (31.5, 50), (27, 40), (16.5, 29), (12, 8)], 6.4, 5.4, 4.6, 3.6, 1.4),
        stroke([(32.4, 46), (38, 38), (45.5, 32.5), (49, 25.4)], 5, 4.6, 4.2, 3.6),
        stroke([(20.6, 34.2), (28, 26), (30.5, 9)], 4.2, 3.6, 1.4),
    ),
    "cell-biology": (
        (26, 29, 8.6),
        cell_wall(),
        leaf((38, 46), (50, 36), 6.4),
        leaf((22, 49), (31, 46.2), 4.8),
        '<circle cx="44" cy="24.5" r="2.7"/>',
    ),
    "genetics": (
        (32, 19, 6.6),
        stroke(strand(1, 4, 60), 2, 5, 5, 5, 2, smooth=False),
        stroke(strand(-1, 4, 29.2), 2, 5, 4.8, smooth=False),
        stroke(strand(-1, 34.8, 60), 4.8, 5, 2, smooth=False),
        stroke([(24, 41), (40, 41)], 3.4, 3.4),
        stroke([(23, 49.5), (41, 49.5)], 3.4, 3.4),
    ),
    "neuroscience": (
        (25, 24, 8.2),
        stroke([(18.4, 15.6), (13.4, 12.6), (10.6, 5)], 4.4, 3.4, 1),
        stroke([(14.6, 24), (9, 25), (3.4, 21.5)], 4.4, 3.4, 1),
        stroke([(18.2, 32.2), (13, 36), (10.4, 43)], 4.4, 3.4, 1),
        stroke([(28.2, 14), (29.5, 9.5), (35.5, 4.8)], 4.4, 3.4, 1),
        stroke([(32.4, 31), (40, 38), (44, 45), (50.4, 50.6)], 5.2, 4.4, 4, 4),
        stroke([(49.4, 49.8), (54.6, 49.2), (60.4, 45)], 3.8, 3, 1),
        stroke([(49.8, 50.2), (52, 55), (51.6, 61)], 3.8, 3, 1),
    ),
    "bioinformatics": (
        (35.5, 41.5, 6.6),
        *bars(((8.5, 12), (30, 12)), ((40, 12), (55.5, 12)), ((8.5, 26.5), (16, 26.5)), ((26, 26.5), (55.5, 26.5))),
        *bars(((8.5, 41.5), (22.5, 41.5)), ((48.5, 41.5), (55.5, 41.5)), ((8.5, 56), (38, 56)), ((48, 56), (55.5, 56))),
    ),
    "marine-biology": (
        (53.4, 12.6, 7.2),
        leaf((26, 34.5), (2.5, 17.5), 13, -4.2),
        leaf((49.5, 24), (28, 34.5), 12, -3.6),
        stroke([(27, 31.5), (27.6, 48)], 6.6, 12.5),
        stroke([(3, 55), (12, 52.4), (21, 57.4), (32, 53.6), (43, 57.4), (52, 52.4), (61, 55)], 1, 4.6, 4.8, 4.6, 1),
    ),
    "botany": (
        (32, 12.5, 7.2),
        stroke([(32, 60), (32, 24.4)], 6, 3.6),
        leaf((30.4, 49), (6, 24), 14.5, 2.6),
        leaf((58, 24), (33.6, 49), 14.5, 2.6),
    ),
    "zoology": (
        (32, 9.5, 7),
        wing_case(-1),
        wing_case(1),
        arc(32, 31.8, 10.5, 9.5, 198, 342, 1.2, 6, 1.2),
        stroke([(17.4, 33.4), (9.4, 29), (8.4, 20.4)], 3.8, 3.2, 1),
        stroke([(46.6, 33.4), (54.6, 29), (55.6, 20.4)], 3.8, 3.2, 1),
        stroke([(15.4, 42), (5.4, 42.4)], 3.8, 1.2),
        stroke([(48.6, 42), (58.6, 42.4)], 3.8, 1.2),
        stroke([(17, 50.4), (10, 54.4), (8.4, 61.4)], 3.8, 3.2, 1),
        stroke([(47, 50.4), (54, 54.4), (55.6, 61.4)], 3.8, 3.2, 1),
    ),
    "medicine": (
        (49.5, 25, 8),
        stroke(
            [(9.5, 6.5), (8, 18), (12.5, 28.5), (22, 32), (31.5, 28.5), (36, 18), (34.5, 6.5)], 4.4, 4.8, 4.8, 4.8, 4.4
        ),
        stroke([(22, 33), (22.6, 46), (29, 55.6), (39.5, 56.4), (47.4, 49), (49.4, 35.8)], 5, 4.6, 4.4, 4.4, 4.2),
    ),
    "pharmacology": ((50, 48, 8.4), capsule()),
    "engineering": ((32, 32, 7.4), gear()),
    "agriculture": (
        (32, 14, 8),
        stroke([(4, 34.4), (18, 29.6), (32, 28.2), (46, 29.6), (60, 34.4)], 1, 4.4, 4.8, 4.4, 1),
        stroke([(32, 35.4), (32, 60)], 2.6, 6.6),
        stroke([(24.4, 36), (20.4, 47), (14.6, 59)], 2.4, 4.4, 6.4),
        stroke([(39.6, 36), (43.6, 47), (49.4, 59)], 2.4, 4.4, 6.4),
        stroke([(16.6, 38), (9.6, 45.4), (2.6, 51)], 2.2, 3.8, 5),
        stroke([(47.4, 38), (54.4, 45.4), (61.4, 51)], 2.2, 3.8, 5),
    ),
    # a NAND gate, from which every other gate can be built; the disc is the ring at its way out
    "computer-science": (
        (54, 32, 7),
        outline("M18 12H26A20 20 0 0 1 26 52H18Z", 5),
        stroke([(2.5, 23), (17, 23)], 1.6, 4.6),
        stroke([(2.5, 41), (17, 41)], 1.6, 4.6),
    ),
    # three things go in, two are made of them, and one comes out
    "ai-and-machine-learning": (
        (53.4, 32, 8),
        *[stroke([a, b], 2.4, 2.4) for a in ((8, 10), (8, 32), (8, 54)) for b in ((30, 20), (30, 44))],
        *[stroke([a, b], 2.8, 2.8) for a, b in (((30, 20), (45.4, 28)), ((30, 44), (45.4, 36)))],
        *[f'<circle cx="{x}" cy="{y}" r="4.6"/>' for x, y in ((8, 10), (8, 32), (8, 54), (30, 20), (30, 44))],
    ),
    # the Earth, cut open down to its core
    "earth-science": (
        (32, 32, 7.6),
        arc(32, 32, 27.4, 27.4, 0, 270, 4.8, 4.8),
        arc(32, 32, 17.4, 17.4, 0, 270, 4, 4),
        stroke([(43, 32), (59.4, 32)], 4, 4.8),
        stroke([(32, 21), (32, 4.6)], 4, 4.8),
    ),
    # three leaves that follow each other round: what dies feeds what grows
    "ecology": (
        (32, 33, 7.4),
        *[round_leaf(turn) for turn in (-100, 20, 140)],
    ),
    # a virus that lands on bacteria
    "microbiology-and-immunology": (
        (32, 18.4, 6.6),
        hexagon(32, 18.4, 15.6, 4.4, 3),
        stroke([(32, 36), (32, 49)], 6, 6),
        *[
            stroke([(32 + side * a, y), (32 + side * b, z)], *widths)
            for side in (-1, 1)
            for a, y, b, z, *widths in ((2, 49, 15.4, 40.4, 4, 3.8), (15.4, 40.4, 25, 60.4, 3.8, 1), (1, 50, 8.6, 60.4, 4, 1))
        ],
    ),
    # an arm that has picked something up
    "robotics": (
        (48.6, 42, 7),
        stroke([(5, 58.6), (31, 58.6)], 5, 5),
        stroke([(18, 56), (10.6, 29)], 7, 5),
        stroke([(10.6, 29), (29.6, 9)], 5, 5),
        stroke([(29.6, 9), (46.6, 20)], 5, 4.4),
        arc(48.6, 38, 11.6, 14, 156, 384, 1.2, 4.6, 5, 4.6, 1.2),
    ),
}

# ------------------------------------------------------------------------------------- suns and the menu

RAYS = "".join(
    stroke([(16 + math.sin(a) * r, 16 - math.cos(a) * r) for r in (9.8, 15.4)], 3.2, 0.9)
    for a in (math.radians(45 * k) for k in range(8))
)
GOLD, EDGE, INK, ACTION = "#E9B44C", "#7F93B5", "#F3EBDD", "#7DB4F0"
SUN = f'class="nw-sun" fill="{GOLD}"'


def _ground(y):
    return f'<path class="nw-ground-line" d="M2 {y}H30" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'


# where one idea stands; the grid is 32 x 32
SUNS = {
    "new": f'<circle class="nw-edge" cx="16" cy="16" r="8.6" fill="none" stroke="{EDGE}" stroke-width="2.6"/>',
    "ready": f'<circle class="nw-action" cx="16" cy="13.6" r="8.4" fill="none" stroke="{ACTION}" stroke-width="2.8"/>'
    + _ground(25.4),
    "half-way": f'<path {SUN} d="M6 21A10 10 0 0 1 26 21Z"/>' + _ground(22.4),
    "learned": f'<circle {SUN} cx="16" cy="16" r="10"/>',
    "sinking": f'<path {SUN} d="M6.4 14.6A9.6 9.6 0 0 1 25.6 14.6Z"/>'
    + f'<path class="nw-edge" d="M6.6 18.8A9.6 9.6 0 0 0 25.4 18.8" fill="none" stroke="{EDGE}" stroke-width="2.4"'
    + ' stroke-linecap="round"/>'
    + _ground(16.7),
    "mastered": f'<g {SUN}><circle cx="16" cy="16" r="7.4"/>{RAYS}</g>',
}


def _menu(cx, cy, r, *parts):
    """one entry of the menu: drawn in the colour of the text, and its sun turns gold on the open page"""
    ring = f'<circle cx="{cx}" cy="{cy}" r="{number(r - 2)}" fill="none" stroke="currentColor" stroke-width="4.4"/>'
    return "".join(parts), ring, f'<circle {SUN} cx="{cx}" cy="{cy}" r="{r}"/>'


HALF_SUN = "M17 38A15 15 0 0 1 47 38Z"
MENU = {
    "today": (
        stroke([(3, 47), (18, 44.4), (32, 43.6), (46, 44.4), (61, 47)], 1.4, 5, 5.4, 5, 1.4)
        + stroke([(20, 56), (32, 55.4), (44, 56)], 1.2, 4.4, 1.2),
        outline(HALF_SUN, 4.4),
        f'<path {SUN} d="{HALF_SUN}"/>',
    ),
    "subjects": _menu(47, 47, 11, *[leaf(a, b, 15) for a, b in (((6, 28), (28, 6)), ((36, 6), (58, 28)), ((6, 36), (28, 58)))]),
    "review": _menu(
        32, 33, 10.4, arc(32, 33, 23.5, 23.5, -28, 250, 5, 5, 5, 1.2), '<path d="M45.2 26.6L63.4 27.4L55.6 11.2Z"/>'
    ),
    "profile": _menu(32, 20, 12, stroke([(7, 58), (14, 47.5), (32, 40.5), (50, 47.5), (57, 58)], 1.4, 5.6, 8.6, 5.6, 1.4)),
}

# ------------------------------------------------------------------------------------------------ lines

# small icons for buttons: lines of 2.2 on a grid of 24 x 24, in the colour of the text
ICONS = {
    "back": '<path d="M15 5l-7 7 7 7"/>',
    "bell": '<path d="M5.5 17h13c-1.4-1.6-1.6-3-1.6-6a4.9 4.9 0 0 0-9.8 0c0 3-.2 4.4-1.6 6zM10.4 20.4h3.2"/>',
    "bin": '<path d="M5 7h14M10 7V4.2h4V7M7 7l.9 13h8.2L17 7"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "delete-back": '<path d="M9 6h11v12H9l-6-6zM12.5 9.5l5 5M17.5 9.5l-5 5"/>',
    "down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "flag": '<path d="M6 21V4h11l-2 4 2 4H6"/>',
    "hint": '<path d="M9.4 17.5h5.2M10.4 21h3.2M12 3.2a6.2 6.2 0 0 0-3.7 11.2c.8.6 1.1 1.4 1.1 3.1h5.2c0-1.7.3-2.5'
    ' 1.1-3.1A6.2 6.2 0 0 0 12 3.2z"/>',
    "look": '<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/>',
    "more": '<path d="M9 5l7 7-7 7"/>',
    "note": '<path d="M4.5 19.5l1-4.2L15.8 5l3.2 3.2L8.7 18.5z"/>',
    "open-outside": '<path d="M14 4h6v6M20 4l-9 9M18 14v5H5V6h5"/>',
    "play": '<path d="M8 5l11 7-11 7z"/>',
    "same": '<path d="M5 9h14M5 15h14"/>',
    "save": '<path d="M7 4h10v16l-5-4.4L7 20z"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "settings": '<path d="M4 7.5h7M17.5 7.5H20M4 16.5h2.5M13 16.5h7"/><circle cx="14.2" cy="7.5" r="2.7"/>'
    '<circle cx="9.8" cy="16.5" r="2.7"/>',
    "turn-round": '<path d="M4 12a8 8 0 1 0 2.5-5.8M4 4v4.5h4.5"/>',
    "undo": '<path d="M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3"/>',
    "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
}

# --------------------------------------------------------------------------------------------- the files


def write(file: str, size: int, inside: str, attributes: str) -> None:
    out = HERE.parent / file
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" {attributes}>{inside}</svg>\n')


def main() -> None:
    solid = 'class="nw-sign" fill="currentColor" color="#4F9AE8"'
    for name, ((cx, cy, r), *shapes) in SIGNS.items():
        parts = "".join(shapes)
        ring = f'<circle cx="{cx}" cy="{cy}" r="{number(r - 1.6)}" fill="none" stroke="currentColor" stroke-width="3.2"/>'
        write(f"signs/{name}.svg", 64, parts + f'<circle {SUN} cx="{cx}" cy="{cy}" r="{r}"/>', solid)
        write(f"signs/new/{name}.svg", 64, parts + ring, solid)
    for name, inside in SUNS.items():
        write(f"icons/suns/{name}.svg", 32, inside, 'class="nw-state"')
    for name, (parts, ring, sun) in MENU.items():
        write(f"icons/menu/{name}.svg", 64, parts + ring, 'fill="currentColor"')
        write(f"icons/menu/{name}-open.svg", 64, parts + sun, 'fill="currentColor"')
    line = 'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    for name, inside in ICONS.items():
        write(f"icons/{name}.svg", 24, inside, line)
    print(f"{len(SIGNS)} signs, {len(SUNS)} suns, {len(MENU)} menu entries and {len(ICONS)} icons written")


if __name__ == "__main__":
    main()
