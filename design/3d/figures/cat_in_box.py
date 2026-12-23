"""Schrödinger's cat: the box and its lid, the machine beside the cat, and the cat itself.

In the 3D file the lid comes down over everything. Inside, the atom decays: the needle of the detector jumps, the
hammer falls and the flask breaks. When the lid rises again, the cat is asleep. It is asleep and never hurt, because
the question is what we know about the box, and a sleeping cat asks it just as well."""

import math

import numpy as np

from nemwer3d.facets import BALL, BALL_SIDES
from nemwer3d.kit import circle
from nemwer3d.looks import AMBER, GLASS, NIGHT, RUBY, VIOLET, gem, plain
from nemwer3d.shapes import spline, turn
from nemwer3d.studio import WIDE, Camera

from . import cat

ID = "schrodinger-cat"
SIZE = WIDE
CAMERA = Camera((-0.155, 0.628, 1.24), 12.4, -17, 14, 80)
IN_FRONT = Camera((0, -0.05, 1.20), 11.2, -16, 15, 80)
LOOK = dict(scale=1.2, exposure=-0.05)
LAMPS = [
    ((-4.2, 3.8, 3.6), (0, 0, 1.2), 560, 1.8, (0.55, 0.75, 1)),
    ((4.6, 1.8, 2.2), (0, 0, 1.0), 520, 1.2, (1, 0.78, 0.42)),
    ((-1, -7, 3.2), (0, 0, 1.2), 190, 1.0, (1, 1, 1)),
]

# how far things are turned before the atom has decayed, and after
NEEDLE, HAMMER = (-38, 40), (-24, 38)
SIDES = 9
FLASK = [(0, 0.0), (0.22, 0.02), (0.23, 0.09), (0.085, 0.44), (0.085, 0.62), (0.105, 0.64)]  # radius and height
TORN = np.array([0.29, 0.15, 0.24, 0.13, 0.31, 0.18, 0.26, 0.14, 0.21])  # how high the broken flask still stands
SHARDS = [  # where its splinters lie, seen from its foot
    [(-0.13, -0.42, 0), (0.03, -0.37, 0), (-0.05, -0.27, 0.05)],
    [(-0.35, -0.17, 0), (-0.25, -0.31, 0), (-0.19, -0.20, 0.03)],
    [(0.05, -0.56, 0), (0.17, -0.47, 0), (0.03, -0.45, 0.04)],
    [(-0.64, -0.10, 0), (-0.53, -0.18, 0.02), (-0.55, -0.05, 0)],
]
AWAKE, ASLEEP = dict(at=(-0.70, 0.04, 0.10), size=0.80, turned=(0, 0, 8)), dict(at=(-0.56, 0.10, 0.10), size=0.80, turned=(0, 0, 0))
LID_BEHIND, LID_ABOVE = dict(at=(-0.37, 2.30, 0)), dict(at=(-0.30, 0.42, 2.90), turned=(-5, -8, 4))
FACETS = 0.8  # fewer on the cat than when it sits alone


# --- the box -------------------------------------------------------------------------------------


def wall(kit, name, corner, x, y, wide, high, out, tones, lift, r=0.012):
    """a side of the lid, cut like a stone. x and y run along it from its lower left corner"""
    P = wall_points(corner, x, y, out)
    C = [P(0, 0), P(wide, 0), P(wide, high), P(0, high), P(wide * 0.32, high * 0.5, lift), P(wide * 0.68, high * 0.5, lift)]
    T = [(0, 1, 5), (0, 5, 4), (1, 2, 5), (2, 3, 4), (2, 4, 5), (3, 0, 4)]
    kit.lay(name, C, T, r, 6, tones=tones, jitter=0.16)


def wall_points(corner, x, y, out):
    corner, x, y, out = (np.array(v, float) for v in (corner, x, y, out))
    return lambda u, v, d=0: corner + x * u + y * v + out * d


def wall_with_sun(kit, name, corner, x, y, wide, high, out, tones, lift, sun, r=0.012):
    """the front of the lid, with the sun of the logo in a round window. sun is (along, up, radius, sides)"""
    P = wall_points(corner, x, y, out)
    cu, cv, radius, n = sun
    angles = [math.radians(-90 + 360 * i / n) for i in range(n)]
    window = [P(cu + radius * math.cos(a), cv + radius * math.sin(a), lift) for a in angles]

    def edge(a):
        """where the ray from the sun meets the edge of the wall"""
        c, s = math.cos(a), math.sin(a)
        ways = [
            (wide - cu) / c if c > 1e-6 else 1e9,
            -cu / c if c < -1e-6 else 1e9,
            (high - cv) / s if s > 1e-6 else 1e9,
            -cv / s if s < -1e-6 else 1e9,
        ]
        return cu + c * min(ways), cv + s * min(ways)

    outside = [edge(a) for a in angles]
    for c in [(0, 0), (wide, 0), (wide, high), (0, high)]:  # the nearest ray goes into the corner
        outside[min(range(n), key=lambda i: (outside[i][0] - c[0]) ** 2 + (outside[i][1] - c[1]) ** 2)] = c
    T = [t for i in range(n) for t in ((i, n + i, n + (i + 1) % n), (i, n + (i + 1) % n, (i + 1) % n))]
    kit.lay(name, window + [P(*q) for q in outside], T, r * 0.62, 0.8, tones=tones, jitter=0.16)
    kit.line([P(0, 0), P(wide, 0), P(wide, high), P(0, high), P(0, 0)], r)
    bed = [(radius * 0.985 * math.cos(a), radius * 0.985 * math.sin(a)) for a in angles]
    kit.stone(name + "-bed", bed, P(cu, cv, lift * 0.2), out, y, lift * 0.18, kit.night, None, 0.98)
    C = [P(cu + radius * 0.80 * math.cos(a), cv + radius * 0.80 * math.sin(a), lift * 0.5) for a in angles] + [P(cu, cv, lift * 1.6)]
    kit.lay(
        name + "-sun", C, [(i, (i + 1) % n, n) for i in range(n)], 0.006, 4, tones=AMBER, mat=gem("sun", 0.10, 0.30, glow=0.16), jitter=0.10
    )
    kit.line([*window, window[0]], r * 1.9)


def tray(kit):
    wide, deep, high, t = 1.62, 0.98, 0.30, 0.05
    kit.box("floor", (0, 0, 0.05), (wide, deep, 0.05), 0.013, ("#081634", "#0B1E47", "#102A5E"))
    z = high / 2 + 0.10
    kit.box("back", (0, deep - t, z), (wide, t, high / 2), 0.012, NIGHT)
    kit.box("left", (-wide + t, 0, z), (t, deep - 2 * t, high / 2), 0.012, NIGHT)
    kit.box("right", (wide - t, 0, z), (t, deep - 2 * t, high / 2), 0.012, NIGHT)
    kit.box("front", (0, -deep + t, 0.155), (wide, t, 0.055), 0.012, NIGHT)  # low, so that everything can be seen


def lid(kit, high=2.70):
    w, d = 1.70, 1.05
    blue = ("#0D2350", "#16397A", "#2359A8")
    wall_with_sun(kit, "lid-front", (-w, -d, 0), (1, 0, 0), (0, 0, 1), 2 * w, high, (0, -1, 0), blue, 0.07, (w, 1.42, 0.46, 12))
    wall(kit, "lid-back", (w, d, 0), (-1, 0, 0), (0, 0, 1), 2 * w, high, (0, 1, 0), blue, 0.05)
    wall(kit, "lid-right", (w, -d, 0), (0, 1, 0), (0, 0, 1), 2 * d, high, (1, 0, 0), blue, 0.06)
    wall(kit, "lid-left", (-w, d, 0), (0, -1, 0), (0, 0, 1), 2 * d, high, (-1, 0, 0), blue, 0.06)
    wall(kit, "lid-top", (-w, -d, high), (1, 0, 0), (0, 1, 0), 2 * w, 2 * d, (0, 0, 1), blue, 0.08)
    profile = [(0, high + 0.04), (0.09, high + 0.05), (0.19, high + 0.17), (0.15, high + 0.26), (0, high + 0.28)]
    kit.lathe("knob", profile, 10, AMBER, gem("knob", 0.10, 0.30, glow=0.10), r=0.009)


# --- the machine: an atom decides whether the flask breaks ---------------------------------------


def machine(kit, decayed=False, both=False):
    """detector, needle, atom, hammer and flask, before or after the atom has decayed. With `both`, the flask is there
    whole and broken, for the 3D file, which shows one or the other"""
    X, Y = 0.86, 0.14
    here = lambda *at, turned=np.eye(3): lambda C: np.asarray(C) @ turned.T + np.array(at, float)
    kit.lathe("foot", [(0, 0.10), (0.31, 0.10), (0.31, 0.145), (0.20, 0.20), (0, 0.20)], 12, NIGHT, place=here(X, Y + 0.22, 0), r=0.010)
    kit.line([(X, Y + 0.22, 0.18), (X, Y + 0.22, 2.02)], 0.036, sides=8)
    kit.lathe("tip", [(0, -0.07), (0.055, 0), (0, 0.07)], 6, RUBY, gem("ruby"), here(X, Y + 0.22, 2.08), 0.006)

    tube = [(0, -0.34), (0.10, -0.34), (0.10, -0.27), (0.175, -0.25), (0.175, 0.27), (0.12, 0.32), (0, 0.32)]
    kit.lathe("tube", tube, 10, NIGHT, place=here(X - 0.02, Y, 1.72, turned=turn("y", 90)), r=0.011)
    kit.stone(
        "dial",
        circle(0.150, 16),
        (X + 0.03, Y - 0.185, 1.72),
        (0, -1, 0),
        (0, 0, 1),
        0.020,
        plain("dial", "#F3EBDD", 0.35, 0.4),
        0.016,
        0.94,
    )
    detector = kit.group("detector")
    kit.line([(0, 0, 0), (0, 0, 0.125)], 0.013, plain("needle", "#C2452D", 0.3, 0.5), "needle", taper=0.4)
    kit.group("needle", (X + 0.03, Y - 0.222, 1.665), 1, (0, NEEDLE[decayed], 0), detector)

    ax = X - 0.64
    amber = gem("atom", 0.08, 0.10, glow=0.55)
    kit.lay(
        "atom",
        BALL @ turn("x", 20).T * 0.135 + np.array([ax, Y, 1.75]),
        BALL_SIDES,
        0.0085,
        tones=("#E79A1E", "#F9BE45", "#FFE08A"),
        mat=amber,
        jitter=0.2,
    )
    kit.line(spline([(ax, Y, 1.60), (ax, Y + 0.08, 1.47), (ax + 0.24, Y + 0.20, 1.41), (X, Y + 0.22, 1.41)], 18), 0.022)
    kit.ring((ax, Y, 1.605), 0.075, 0.016)
    kit.group("atom")

    kit.line([(-0.14, 0, 0), (0.58, 0, 0)], 0.030, sides=8)
    kit.lathe("pin", [(0, -0.10), (0.06, -0.10), (0.06, 0.26), (0, 0.26)], 8, NIGHT, place=here(0, 0, 0, turned=turn("x", -90)), r=0.007)
    kit.lathe(
        "hammer",
        [(0, -0.19), (0.085, -0.19), (0.125, -0.12), (0.125, 0.12), (0.085, 0.19), (0, 0.19)],
        8,
        RUBY,
        gem("ruby"),
        here(0.60, 0, -0.02),
        0.010,
        start=0.5,
    )
    kit.group("hammer", (X, Y, 1.12), 1, (0, HAMMER[decayed], 0))

    flask = kit.group("flask", (1.30, 0.08, 0.105))
    if both or not decayed:
        glass = gem("glass", 0.04, 0, 0.95)
        kit.lathe("flask", FLASK, SIDES, GLASS, glass, r=0.0085)
        whole = kit.group("flask-whole", parent=flask)
        liquid = [(0, 0.025), (0.198, 0.035), (0.204, 0.09), (0.140, 0.255), (0, 0.255)]
        kit.lathe("liquid", liquid, SIDES, VIOLET, gem("liquid", 0.10, 0.05, glow=0.25), wire=False)
        kit.group("liquid", parent=whole)
    if both or decayed:
        broken_flask(kit)
        kit.group("flask-broken", parent=flask)


def broken_flask(kit):
    """what the hammer leaves of the flask: its foot, the neck on the floor, a few splinters and a puddle"""
    glass = gem("glass", 0.04, 0, 0.95)
    _, (wide, low), (narrow, high) = FLASK[1:4]
    at = lambda z: wide + (narrow - wide) * (z - low) / (high - low)  # the radius of the glass at this height

    def torn(ring, heights, then=lambda C: C):
        """puts the corners of one ring at different heights, so that the edge is jagged"""

        def place(C):
            C = np.array(C)
            around = np.arctan2(C[ring, 1], C[ring, 0])
            C[ring] = np.stack([at(heights) * np.cos(around), at(heights) * np.sin(around), heights], 1)
            return then(C)

        return place

    lie_down = lambda C: (C - (0, 0, 0.5)) @ (turn("z", 152) @ turn("y", 90)).T + (-0.44, -0.44, 0.105)
    kit.lathe("flask", [*FLASK[:3], (at(0.2), 0.2)], SIDES, GLASS, glass, torn(slice(-SIDES, None), TORN), 0.0085)
    kit.lathe("neck", [(at(0.4), 0.4), *FLASK[3:]], SIDES, GLASS, glass, torn(slice(0, SIDES), 0.36 + TORN[::-1] / 5, lie_down), 0.0085)
    for i, shard in enumerate(SHARDS):
        kit.lay(f"shard-{i}", shard, [(0, 1, 2)], 0.0085, tones=GLASS, mat=glass)
    violet = gem("spill", 0.06, 0.05, glow=0.25)
    kit.lathe("rest", [(0, 0.025), (0.198, 0.035), (0.204, 0.085), (0, 0.09)], SIDES, VIOLET, violet, wire=False)
    a = np.linspace(0, 2 * np.pi, SIDES + 1)[:-1]
    rim = np.stack([0.38 * (1 + 0.16 * np.sin(3 * a)) * np.cos(a), 0.21 * (1 + 0.12 * np.cos(2 * a)) * np.sin(a), 0 * a], 1)
    puddle = np.vstack([rim, (0, 0, 0.023)]) + (-0.18, -0.34, 0.007)
    kit.lay("spill", puddle, [(i, (i + 1) % SIDES, SIDES) for i in range(SIDES)], 0.008, 3, tones=VIOLET, mat=violet, jitter=0.2)


# --- pictures ------------------------------------------------------------------------------------


def box(kit, asleep, lid_at):
    tray(kit)
    kit.group("box")
    lid(kit)
    kit.group("lid", **lid_at)
    machine(kit, asleep)
    (cat.sleep if asleep else cat.sit)(kit, FACETS)
    kit.group("cat", **(ASLEEP if asleep else AWAKE))


def closed(kit):
    tray(kit)
    kit.group("box")
    lid(kit)
    kit.group("lid", (0, 0, 0.02))


SHOTS = dict(
    poster=dict(build=lambda kit: box(kit, False, LID_BEHIND)),
    awake=dict(camera=IN_FRONT, build=lambda kit: box(kit, False, LID_ABOVE)),
    asleep=dict(camera=IN_FRONT, build=lambda kit: box(kit, True, LID_ABOVE)),
    closed=dict(camera=IN_FRONT, build=closed),
)


# --- the 3D file, with both cats and the movement ------------------------------------------------

CLIP, SECONDS = "fall-asleep", 5.6
SHUT = 2.1  # seconds until the lid is down. What happens inside, happens after that
GONE = 1e-4  # the size of what isn't there at the moment


def build(kit):
    tray(kit)
    kit.group("box")
    lid(kit)
    kit.group("lid", **LID_BEHIND)
    machine(kit, both=True)
    kit.nodes[-1].scale = (GONE,) * 3  # the broken flask
    both = kit.group("cat")
    kit.part, kit.order = cat.part, cat.PARTS
    cat.sit(kit, FACETS)
    kit.group("cat-awake", **AWAKE, parent=both)
    kit.part = None
    cat.sleep(kit, FACETS)
    kit.group("cat-asleep", **{**ASLEEP, "size": GONE}, parent=both)


def shadows(kit):
    """things that move cast no painted shadow on others, so each group is shaded for itself"""
    below = lambda top: [n for n in kit.nodes if n is top or n.parent is top]
    return [below(n) for n in kit.nodes if n.parent is None or n.parent.name == "cat"]


def moves(track):
    slow = lambda u: u * u * (3 - 2 * u)  # starts and ends gently
    falling = lambda u: u * u
    step = lambda a, b, u: slow(min(max((u - a) / (b - a), 0), 1))

    def lid_place(u):
        """u = 0: behind the box. The lid rises, passes over the cat and comes down, until it is shut at u = 1"""
        x, y, _ = LID_BEHIND["at"]
        k = step(0.30, 0.66, u)
        return x * (1 - k), y * (1 - k), 2.72 * step(0, 0.40, u) - 2.70 * step(0.60, 1, u)

    def go(node, what, keys, pace=slow, n=14):
        """from one (second, value) to the next"""
        seconds, values = [], []
        for (a, p), (b, q) in zip(keys, keys[1:]):
            m = 1 if p == q else n
            for i in range(m):
                w = pace(i / m)
                seconds.append(a + (b - a) * i / m)
                values.append([x + (y - x) * w for x, y in zip(p, q)])
        track(node, what, seconds + [keys[-1][0]], values + [list(keys[-1][1])])

    way = [i / 26 for i in range(27)]
    seconds = [0, *(0.4 + (SHUT - 0.4) * u for u in way), *(3.5 + 1.7 * u for u in way), SECONDS]
    track("lid", "translation", seconds, [lid_place(u) for u in [0, *way, *way[::-1], 0]])
    needle, hammer = ([(0, d, 0) for d in x] for x in (NEEDLE, HAMMER))
    go("needle", "rotation", [(0, needle[0]), (2.2, needle[0]), (2.4, needle[1]), (SECONDS, needle[1])])
    go("hammer", "rotation", [(0, hammer[0]), (2.4, hammer[0]), (2.65, hammer[1]), (SECONDS, hammer[1])], falling)
    here, gone, size = [1] * 3, [GONE] * 3, [AWAKE["size"]] * 3
    track("flask-whole", "scale", [0, 2.6], [here, gone], "STEP")
    track("flask-broken", "scale", [0, 2.6], [gone, here], "STEP")
    track("cat-awake", "scale", [0, 3.0], [size, gone], "STEP")
    track("cat-asleep", "scale", [0, 3.0], [gone, size], "STEP")
