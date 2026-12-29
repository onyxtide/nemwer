"""A little round robot, which the lessons of robotics use again and again. Its lid is open, so that its parts can be
seen: two eyes that sense, a computer that decides, two motors with a wheel each that move it, and a battery that feeds
them all. Gold wires show which part talks to which.

To make it, put this file into design/3d/figures/ and run `python make.py little_robot all` there.

import math

import numpy as np

from nemwer3d.kit import circle
from nemwer3d.looks import AMBER, EMERALD, LAPIS, NIGHT, RUBY, VIOLET, gem, plain
from nemwer3d.shapes import spline, turn
from nemwer3d.studio import WIDE, Camera

ID = "little-robot"
SIZE = WIDE
CAMERA = Camera((0.03, 0.22, 0.80), 12.2, -26, 40, 100)
LOOK = dict(scale=1.2, exposure=-0.02)
LAMPS = [
    ((-4.0, 3.6, 3.8), (0, 0, 0.8), 520, 1.8, (0.55, 0.75, 1)),
    ((4.6, 1.8, 2.4), (0, 0, 0.8), 460, 1.2, (1, 0.78, 0.42)),
    ((-1.5, -6.5, 5.2), (0, 0, 0.6), 260, 1.2, (1, 1, 1)),
]
REACH = 0.7

SIDES = 16
FLOOR = 0.30  # the height of the floor inside
RIM = 0.98  # the height of the wall
WHEEL = (1.50, 0.18, 0.50)  # the place of the left wheel, and its radius is its height
LID_OPEN = dict(at=(0, 1.02, 1.22), turned=(-62, 0, 0))
LID_SHUT = dict(at=(0, 0, 1.005), turned=(0, 0, 0))


def shell(kit):
    """the round body, open at the top"""
    outside = [(0, 0.20), (1.12, 0.20), (1.30, 0.34), (1.32, 0.80), (1.26, RIM), (1.13, RIM), (1.13, FLOOR), (0, FLOOR)]
    kit.lathe("shell", outside, SIDES, LAPIS, start=0.5, r=0.011)
    # the third point on which it stands: a small ball in front
    kit.lathe("ball", [(0, 0), (0.09, 0.03), (0.13, 0.12), (0.09, 0.21), (0, 0.24)], 10, NIGHT, place=lambda C: C + (0, -0.92, 0), r=0.007)
    kit.group("body")


def eyes(kit):
    """two round eyes on a dark plate. They look out over the wall, a little upwards"""
    ahead, up = (0, -1, 0.20), (0, 0, 1)
    y = -1.37
    plate = [(x, z) for x, z in rounded(0.66, 0.29, 0.25)]
    kit.stone("plate", plate, (0, y + 0.03, 0.92), ahead, up, 0.055, kit.night, 0.022, 0.95)
    for d in (1, -1):
        c = np.array([0.31 * d, y - 0.02, 0.93])
        n = np.array(ahead) / np.linalg.norm(ahead)
        kit.stone(f"eye{d}", circle(0.215, 14), c, ahead, up, 0.050, kit.citrine, 0.016, 0.78)
        kit.stone(f"pupil{d}", circle(0.098, 12), c + n * 0.050, ahead, up, 0.012, kit.night, None, 0.9)
        kit.stone(f"glint{d}", circle(0.032, 6), c + n * 0.063 + (-0.04, 0, 0.045), ahead, up, 0.005, kit.glint, None, 0.9)
    kit.group("sensors")


def rounded(w, h, r, n=5):
    """a rectangle with round corners"""
    out = []
    for cx, cy, a in ((w - r, -h + r, -90), (w - r, h - r, 0), (-w + r, h - r, 90), (-w + r, -h + r, 180)):
        out += [(cx + r * math.cos(math.radians(a + 90 * i / n)), cy + r * math.sin(math.radians(a + 90 * i / n))) for i in range(n + 1)]
    return out


def computer(kit):
    """a green board with a dark chip and gold feet, tilted towards us"""
    tilt = turn("x", 24)
    here = lambda C: np.asarray(C, float) @ tilt.T + (0, -0.52, 0.60)
    board = plate_of(0.60, 0.30, 0.035)
    kit.lay("board", *board, 0.010, place=here, tones=EMERALD, mat=gem("board", 0.16, 0.10), jitter=0)
    chip = plate_of(0.20, 0.155, 0.045, (0, 0.0, 0.075))
    kit.lay("chip", *chip, 0.008, place=here, tones=NIGHT, jitter=0)
    for d in (1, -1):
        for y in (-0.10, 0, 0.10):
            kit.line(here([(0.20 * d, y, 0.085), (0.29 * d, y, 0.085), (0.32 * d, y, 0.042)]), 0.013)
    kit.stone("lamp", circle(0.05, 8), here([(0.47, 0.17, 0.040)])[0], tilt @ np.array([0, 0, 1.0]), tilt @ np.array([0, 1.0, 0]), 0.025, kit.citrine, 0.008, 0.8)
    kit.group("computer")


def plate_of(x, y, z, at=(0, 0, 0)):
    """a flat block, as corners and triangles"""
    C = np.array([(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float) * (x, y, z) + np.array(at, float)
    sides = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return C, np.array([t for q in sides for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3]))])


def motors(kit):
    """two red motors, one for each wheel"""
    x, y, r = WHEEL
    ruby = gem("motor", 0.12, 0.25)
    for d in (1, -1):
        sideways = lambda C, d=d: (np.asarray(C) @ turn("y", 90 * d).T) + (0, y, r + 0.05)
        kit.lathe(f"motor{d}", [(0, 0.30), (0.20, 0.30), (0.235, 0.36), (0.235, 0.86), (0.20, 0.92), (0, 0.92)], 12, RUBY, ruby, sideways, 0.009)
        kit.line([(0.92 * d, y, r + 0.05), (1.36 * d, y, r)], 0.045, sides=8)
        for q in (0.46, 0.61, 0.76):
            kit.ring((q * d, y, r + 0.05), 0.238, 0.011, tilt=(0, 90))
    kit.group("motors")


def wheel(kit, d):
    x, y, r = WHEEL
    sideways = lambda C: np.asarray(C) @ turn("y", 90 * d).T
    tyre = [(0, -0.07), (0.30, -0.10), (r - 0.05, -0.13), (r, -0.08), (r, 0.08), (r - 0.05, 0.13), (0.30, 0.10), (0, 0.07)]
    kit.lathe(f"tyre{d}", tyre, 18, NIGHT, place=sideways, r=0.010)
    kit.ring((0.115 * d, 0, 0), 0.30, 0.024, tilt=(0, 90))
    for a in range(0, 360, 60):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        kit.line([(0.10 * d, 0.05 * c, 0.05 * s), (0.115 * d, 0.29 * c, 0.29 * s)], 0.017)
    kit.stone(f"hub{d}", circle(0.085, 10), (0.085 * d, 0, 0), (d, 0, 0), (0, 0, 1), 0.05, kit.citrine, 0.010, 0.8)


def wheels(kit):
    x, y, r = WHEEL
    both = kit.group("wheels")
    for d, name in ((1, "wheel-left"), (-1, "wheel-right")):
        wheel(kit, d)
        kit.group(name, (x * d, y, r), parent=both)


def battery(kit):
    """a violet block with two gold poles, right at the back"""
    violet = gem("battery", 0.12, 0.12, glow=0.10)
    C, T = plate_of(0.50, 0.17, 0.19, (0, 0.74, FLOOR + 0.24))
    kit.lay("battery", C, T, 0.012, tones=VIOLET, mat=violet, jitter=0)
    for d in (1, -1):
        kit.lathe(f"pole{d}", [(0, 0), (0.075, 0), (0.075, 0.09), (0, 0.09)], 10, AMBER, gem("pole", 0.14, 0.6), lambda C, d=d: C + (0.30 * d, 0.74, FLOOR + 0.43), 0.007)
    bolt = [(0.03, 0.13), (-0.075, -0.02), (-0.005, -0.02), (-0.03, -0.13), (0.075, 0.02), (0.005, 0.02)]
    kit.stone("bolt", bolt[::-1], (0, 0.565, FLOOR + 0.24), (0, -1, 0), (0, 0, 1), 0.015, kit.citrine, None, 0.92)
    kit.group("battery")


def wires(kit):
    """from the eyes to the computer, from there to the motors, and from the battery to the computer"""
    for d in (1, -1):
        kit.line(spline([(0.30 * d, -1.10, 0.86), (0.34 * d, -1.0, 0.78), (0.34 * d, -0.90, 0.60), (0.32 * d, -0.80, 0.52)], 14), 0.020)
        kit.line(spline([(0.50 * d, -0.28, 0.72), (0.62 * d, -0.12, 0.80), (0.62 * d, 0.04, 0.80), (0.61 * d, 0.12, 0.76)], 14), 0.020)
    kit.line(spline([(0.30, 0.72, 0.86), (0.22, 0.52, 0.98), (0.10, 0.10, 0.84), (0.10, -0.24, 0.74)], 18), 0.020)
    kit.line(spline([(-0.30, 0.72, 0.86), (-0.22, 0.52, 0.98), (-0.10, 0.10, 0.84), (-0.10, -0.24, 0.74)], 18), 0.020)
    kit.group("wires")


def lid(kit):
    """a flat dome with the sun on top. Its own middle is where it lies on the wall"""
    dome = [(1.06, 0.0), (1.27, 0.0), (1.22, 0.15), (0.98, 0.33), (0.60, 0.45), (0.22, 0.50), (0, 0.50)]
    kit.lathe("dome", dome, SIDES, LAPIS, start=0.5, r=0.011)
    inside = [(0, 0.40), (0.55, 0.36), (0.92, 0.24), (1.06, 0.0)]
    kit.lathe("inside", inside, SIDES, NIGHT, start=0.5, r=0.007)
    kit.lathe("collar", [(0.30, 0.47), (0.30, 0.54), (0.24, 0.57), (0, 0.57)], 12, NIGHT, r=0.009)
    kit.stone("sun", circle(0.21, 12), (0, 0, 0.57), (0, 0, 1), (0, 1, 0), 0.06, kit.citrine, 0.014, 0.62)


def build(kit, shut=False):
    """everything hangs on one node, so that the robot can turn as a whole"""
    robot = kit.group("robot")
    made = kit.group
    kit.group = lambda name, *a, parent=None, **k: made(name, *a, parent=parent or robot, **k)
    for piece in (shell, eyes, wheels) if shut else (shell, eyes, computer, motors, wheels, battery, wires):
        piece(kit)
    lid(kit)
    kit.group("lid", **(LID_SHUT if shut else LID_OPEN))
    kit.group = made


SHOTS = dict(closed=dict(build=lambda kit: build(kit, shut=True)))


# --- the 3D file, with its movement --------------------------------------------------------------

CLIP, SECONDS = "look-around", 7.6
ROLL = WHEEL[0] / WHEEL[2]  # how far a wheel turns for each degree that the robot turns on the spot


def shadows(kit):
    """the lid moves, so it is shaded for itself"""
    return [[n for n in kit.nodes if n.name != "lid"], [n for n in kit.nodes if n.name == "lid"]]


def moves(track):
    """the lid closes, the robot looks to one side and to the other, and the lid opens again"""
    slow = lambda u: u * u * (3 - 2 * u)  # starts and ends gently

    def go(node, what, keys, n=16):
        """from one (second, value) to the next"""
        seconds, values = [], []
        for (a, p), (b, q) in zip(keys, keys[1:]):
            m = 1 if p == q else n
            for i in range(m):
                w = slow(i / m)
                seconds.append(a + (b - a) * i / m)
                values.append([x + (y - x) * w for x, y in zip(p, q)])
        track(node, what, seconds + [keys[-1][0]], values + [list(keys[-1][1])])

    for what, key in (("translation", "at"), ("rotation", "turned")):
        far, near = LID_OPEN[key], LID_SHUT[key]
        go("lid", what, [(0, far), (0.4, far), (1.7, near), (5.9, near), (7.2, far), (SECONDS, far)])
    way = [(0, 0), (2.0, 0), (3.0, 34), (3.5, 34), (5.0, -30), (5.4, -30), (6.2, 0), (SECONDS, 0)]
    go("robot", "rotation", [(s, (0, 0, d)) for s, d in way])
    go("wheel-left", "rotation", [(s, (-d * ROLL, 0, 0)) for s, d in way])
    go("wheel-right", "rotation", [(s, (d * ROLL, 0, 0)) for s, d in way])
