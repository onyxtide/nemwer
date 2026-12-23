"""The living cat: a blue shorthair with golden eyes. It sits exactly where the stone cat sat."""

from types import SimpleNamespace

import numpy as np
from scipy.spatial import cKDTree

from nemwer3d import fur
from nemwer3d.facets import add_mesh
from nemwer3d.looks import gold, linear, living_eye, plain
from nemwer3d.shapes import (
    almond,
    blend,
    cone,
    cylinder,
    ellipsoid,
    leaf,
    mesh,
    mirrored,
    patch,
    place,
    slope,
    sphere,
    spline,
    stroke,
    torus,
    turn,
    union,
    vec,
)

from .cat import CAMERA, EYE, EYEBALL, ID, TAIL, head_shape, tail_shape

LOOK = dict(exposure=-0.55)
LAMPS = [((-3.4, 3.0, 3.6), (0, 0, 1.4), 520, 1.6, (0.60, 0.78, 1)), ((3.6, 2.2, 2.2), (0, 0, 1.2), 330, 1.4, (1, 0.80, 0.48))]

BLUE, DARK, LIGHT = (np.array(linear(c)) for c in ("#46699E", "#111F40", "#C3D6EF"))
ROUND_EARS = dict(centre=(0.335, 0.03, 0.415), long=0.335, wide=0.215, lean=21, turned=-14, back=5)
OPEN, TILT = (0.152, 0.100), 15  # the eyes: half length, half height, and how far they slant

# the head is built on its own and then put onto the body
AT, SIZE, R = vec(0, -0.12, 1.78), 1.13, turn("z", -13) @ turn("y", 3) @ turn("x", 3)
to_head = lambda P: ((P - AT) @ R) / SIZE
to_body = lambda p: (np.asarray(p) * SIZE) @ R.T + AT
COLLAR_AT, COLLAR_TILT = vec(0, -0.05, 1.335), turn("x", -9)


def toes(centre, size=1.0, turned=0):
    """four toes in front of a paw"""
    T, out = turn("z", turned), []
    for x, y, r in ((-0.078, -0.085, 0.036), (-0.027, -0.112, 0.040), (0.027, -0.112, 0.040), (0.078, -0.085, 0.036)):
        o = T @ vec(x * size, y * size, 0)
        out.append(ellipsoid((centre[0] + o[0], centre[1] + o[1], centre[2] - 0.012 * size), (r * size, 0.062 * size, 0.050 * size)))
    return union(*out)


def body_shape():
    ribs = cone((0, -0.03, 1.12), (0, 0.17, 0.62), 0.325 * 1.10, 0.40 * 1.10)
    hips = ellipsoid((0, 0.30, 0.44), (0.43, 0.41, 0.43))
    neck = cone((0, -0.01, 1.22), (0, -0.04, 1.62), 0.33, 0.33 * 1.02)
    shoulders = mirrored(ellipsoid((0.215, -0.105, 0.98), (0.165, 0.215, 0.27)))
    chest = ellipsoid((0, -0.265, 1.12), (0.19, 0.13, 0.27))
    thighs = mirrored(place(ellipsoid((0, 0, 0), (0.205, 0.43, 0.325)), (0.335, 0.115, 0.37), turn("x", -14)))
    legs = mirrored(
        blend(
            0.05,
            cone((0.195, -0.215, 0.88), (0.168, -0.315, 0.44), 0.128, 0.088),
            cone((0.168, -0.315, 0.44), (0.160, -0.325, 0.12), 0.088, 0.080),
        )
    )
    paws = mirrored(blend(0.022, ellipsoid((0.160, -0.385, 0.082), (0.116, 0.150, 0.080)), toes((0.160, -0.425, 0.075))))
    feet = mirrored(blend(0.022, cone((0.40, 0.12, 0.075), (0.425, -0.27, 0.078), 0.080, 0.100), toes((0.425, -0.335, 0.075), 0.98, -8)))
    body = blend(0.12, blend(0.20, ribs, hips, neck), shoulders)
    return blend(0.035, blend(0.07, blend(0.085, blend(0.14, body, chest), thighs), legs), paws, feet)


HEAD, INSIDE_EAR = head_shape(ROUND_EARS, lids=True, opening=OPEN, tilt=TILT)
TAIL_SHAPE = tail_shape(0.125, 0.092)
WHOLE = blend(0.045, blend(0.10, body_shape(), place(HEAD, AT, R, SIZE)), TAIL_SHAPE)

# marks on the face, seen from the front
EYES = almond(EYE[0], EYE[2], *OPEN, TILT)
NOSE = lambda p: leaf(p[..., 0], p[..., 2] + 0.085, 0.072, 0.044)
MOUTH = union(
    stroke([(0, -0.12), (0, -0.205)], 0.010),
    stroke(spline([(0, -0.205), (0.05, -0.243), (0.105, -0.232), (0.142, -0.195)], 16), 0.010, 0.006),
)
COLLAR_GAP = place(torus((0, 0, 0), 0.375, 0.040), COLLAR_AT, COLLAR_TILT)

ALONG_TAIL = spline(TAIL, 80)
TAIL_WAY = np.gradient(ALONG_TAIL, axis=0)


# --- the coat: how long, which way and which colour, for every hair ------------------------------


def zones(P):
    """where on the cat the points P are"""
    p = to_head(P)
    m = np.stack([np.abs(p[:, 0]), p[:, 1], p[:, 2]], -1)
    head = np.clip((P[:, 2] - 1.36 + 0.25 * np.clip(-P[:, 1], 0, 1)) / 0.14, 0, 1) * (np.linalg.norm(p, axis=1) < 1.0)
    inside = INSIDE_EAR(m)
    ear = (inside < 0.05) | ((m[:, 2] > 0.42) & (np.linalg.norm((m - vec(*ROUND_EARS["centre"])) * vec(1, 1, 0.8), axis=1) < 0.36))
    tail = TAIL_SHAPE(P) < 0.012
    return SimpleNamespace(
        p=p,
        m=m,
        head=head,
        face=head > 0.5,
        from_nose=np.linalg.norm(p - vec(0, -0.50, -0.08), axis=1),
        ear=ear,
        in_ear=inside < 0,
        tail=tail,
        along_tail=cKDTree(ALONG_TAIL).query(P)[1],
        paw=(P[:, 2] < 0.22) & ~tail,
        cheek=(head > 0.5) & (np.abs(p[:, 0]) > 0.36) & (p[:, 2] < 0.05),
        ruff=(np.abs(P[:, 0]) < 0.30) & (P[:, 1] < -0.18) & (P[:, 2] > 0.85) & (P[:, 2] < 1.52),
    )


def density(P):
    """short hairs stand closer together: on the face, the paws and the ears"""
    z = zones(P)
    return 1 + 7.0 * z.head * np.clip((0.62 - z.from_nose) / 0.35, 0, 1) + 3.0 * (P[:, 2] < 0.22) + 1.5 * z.ear


def coat(P):
    z = zones(P)
    long = np.full(len(P), 0.115)
    face_long = 0.040 + 0.075 * np.clip((z.from_nose - 0.18) / 0.55, 0, 1)
    lies = [
        (z.face, face_long),
        (z.paw, 0.042),
        (z.ruff, 0.165),
        (z.cheek, 0.125),
        (z.ear, 0.040),
        (z.in_ear, 0.10),
        (z.tail, 0.125),
        ((z.from_nose < 0.20) & z.face, 0.026),
    ]
    for where, value in lies:  # the last one that fits wins
        long = np.where(where, value, long)

    comb = np.stack([np.sign(P[:, 0]) * 0.25, P[:, 1] * 0 + 0.35, -np.ones(len(P))], -1)
    from_the_nose = ((z.p - vec(0, -0.62, -0.05)) * vec(1, 1.4, 1) + vec(0, 0.25, 0)) @ R.T
    for where, way in [(z.face, from_the_nose), (z.paw, vec(0, -1, -0.2)), (z.ear, vec(0, 0.1, 1) @ R.T), (z.tail, TAIL_WAY[z.along_tail])]:
        comb = np.where(where[:, None], way, comb)

    lift = np.where(z.face, 0.34, 0.40)
    for where, value in [(z.cheek, 0.46), (z.tail, 0.52), (z.in_ear, 0.7), (z.paw, 0.30)]:
        lift = np.where(where, value, lift)

    bare = (EYES(z.m) < 0.016) & (z.p[:, 1] < -0.1)
    bare |= (NOSE(z.p) < 0.004) & (z.p[:, 1] < -0.4)
    bare |= (MOUTH(z.m) < 0.004) & (z.p[:, 1] < -0.36)
    bare |= (P[:, 2] <= 0.012) | (COLLAR_GAP(P) <= 0)
    return dict(
        keep=~bare,
        long=long.astype(np.float32),
        comb=comb.astype(np.float32),
        lift=lift,
        wild=np.where(z.face, 0.07, 0.11),
        lean=np.where(z.face, 0.30, 0.50),
        thick=np.where(z.face, 0.0024, 0.0030),
        colour=colours(P, z),
    )


def colours(P, z):
    """slate blue, light on the muzzle, the chest and the paws, with dark tabby marks"""
    x, y, h = z.m[:, 0], z.p[:, 1], z.p[:, 2]
    ramp = lambda a: np.clip(a, 0, 1)
    round_eyes = EYES(z.m)
    light = np.maximum.reduce(
        [
            z.face * ramp(1.25 - np.linalg.norm((z.p - vec(0, -0.50, -0.24)) * vec(1, 1, 1.25), axis=1) / 0.24),
            ramp(1.2 - np.linalg.norm((P - vec(0, -0.36, 1.18)) * vec(1.25, 1, 0.62), axis=1) / 0.28) * 0.8,
            ~z.tail * ramp((0.17 - P[:, 2]) / 0.05) * 0.85,
            z.face * ramp(1 - np.abs(round_eyes - 0.035) / 0.03) * (y < -0.15) * 0.55,
            z.in_ear * 0.75,
        ]
    )
    c = BLUE * (1 - light[:, None]) + LIGHT * light[:, None]

    marks = [z.face * (y < -0.12) * ramp(1.3 - round_eyes / 0.026)]  # a dark line round the eyes
    for x0, lean, low in ((0, 0, 0.21), (0.115, 0.22, 0.23), (0.235, 0.34, 0.27)):  # stripes on the forehead
        marks.append(z.face * (h > 0.16) * (y < 0.30) * ramp(1 - np.abs(x - x0 - lean * (h - 0.21)) / 0.034) * ramp((h - low) / 0.05))
    for h0, lean, x0 in ((0.075, 0.16, 0.345), (-0.115, -0.22, 0.36)):  # and on the cheeks
        marks.append(z.face * (x > x0) * ramp(1.25 - np.abs(h - h0 - lean * (x - x0)) / 0.037) * (y < 0.12))
    body = (z.head < 0.5) & ~z.tail
    marks.append(body * ramp((0.084 - cKDTree(SPOTS).query(P)[0]) / 0.020))
    legs = body & (P[:, 1] < -0.20) & (np.abs(P[:, 0]) < 0.32) & (P[:, 2] > 0.20) & (P[:, 2] < 0.80)
    marks.append(legs * ramp(np.sin(P[:, 2] * 36 + 0.6) * 1.7 - 0.6) * 0.8)
    along = z.along_tail / len(ALONG_TAIL)
    marks.append(z.tail * np.maximum(ramp(np.sin(along * 46) * 1.8 - 0.4), along > 0.93))
    dark = 0.92 * np.maximum.reduce(marks)[:, None]
    uneven = np.sin(P[:, 0] * 7 + 1.3) * np.sin(P[:, 1] * 6 + 0.4) * np.sin(P[:, 2] * 5)
    return (c * (1 - dark) + DARK * dark) * (1 + 0.10 * uneven[:, None])


def spots(v, apart=0.215):
    """places for the spots on back and flanks, none closer than `apart` to another"""
    P = v[np.random.default_rng(8).choice(len(v), 5000)]
    front = (P[:, 1] < -0.20) & (np.abs(P[:, 0]) < 0.32)
    P = P[(P[:, 2] > 0.24) & (P[:, 2] < 1.22) & ~front & (TAIL_SHAPE(P.astype(np.float32)) > 0.03)]
    out = []
    for p in P:
        if all(np.linalg.norm(p - q) > apart for q in out):
            out.append(p)
    return np.array(out)


SPOTS = None


# --- everything that isn't fur -------------------------------------------------------------------


def eyes():
    seen_from = np.array(CAMERA.place())
    r = (EYEBALL - 0.004) * SIZE
    for d in (1, -1):
        c = to_body((EYE[0] * d, EYE[1], EYE[2]))
        ahead = (seen_from - c) / np.linalg.norm(seen_from - c) + R @ vec(0.10 * d, -0.55, 0)  # towards us, and a little ahead
        v, f = mesh(sphere(c, r), c - r - 0.025, c + r + 0.025, 0.012)
        add_mesh(f"eye{d}", v, f, living_eye(f"eye{d}", tuple(c), tuple(ahead)), smooth=True)


def whiskers():
    g = np.random.default_rng(5)
    lines, t = [], np.linspace(0, 1, 9)[:, None]
    for d in (1, -1):
        for i in range(7):
            start = vec(d * (0.13 + 0.05 * (i % 3) / 2), -0.575 + 0.03 * (i % 3), -0.150 - 0.035 * (i // 2.4))
            way = vec(d, -0.30 + 0.12 * (i % 3), 0.16 - 0.085 * i + 0.02 * g.random())
            long = 0.62 + 0.16 * g.random()
            lines.append(to_body(start + way * long * t + vec(0, 0, -1) * 0.16 * t * t * long))
        for i in range(3):  # above the eyes
            start, way = vec(d * (0.17 + 0.05 * i), -0.40 + 0.03 * i, 0.235), vec(d * (0.25 + 0.2 * i), -0.25, 0.9)
            lines.append(to_body(start + way * 0.30 * t + vec(d * 0.12, 0, -0.10) * t * t))
    fur.curves("whiskers", lines, 0.0040 * (1 - 0.9 * np.linspace(0, 1, 9)), plain("whiskers", "#F4F7FC", 0.4))


def nose_and_collar():
    v, f = patch(HEAD, NOSE, (-0.09, -0.72, -0.15), (0.09, -0.40, -0.02), 0.006, 0.013)
    add_mesh("nose", to_body(v), f, plain("nose", "#1A2440", 0.38, 0.35), smooth=True)
    metal = gold(rough=0.24)
    v, f = mesh(place(torus((0, 0, 0), 0.395, 0.032), COLLAR_AT, COLLAR_TILT), (-0.46, -0.52, 1.18), (0.46, 0.44, 1.50), 0.010)
    add_mesh("collar", v, f, metal, smooth=True)
    v, f = mesh(
        place(cylinder((0, 0, 0), 0.112, 0.020, 0.014, 1), (-0.02, -0.555, 1.165), turn("x", -12)),
        (-0.17, -0.62, 1.02),
        (0.14, -0.48, 1.32),
        0.007,
    )
    add_mesh("sun", v, f, metal, smooth=True)


def build(quick=False):
    global SPOTS
    v, f = mesh(WHOLE, (-1.05, -0.98, -0.01), (1.12, 0.98, 2.80), 0.020 if quick else 0.014)
    SPOTS = spots(v)
    at = v.astype(np.float32)
    z = zones(at)
    dark = ((EYES(z.m) < 0.012) & (z.p[:, 1] < -0.1)) | ((MOUTH(z.m) < 0.010) & (z.p[:, 1] < -0.36))
    fur.skin(v, f, colours(at, z) * np.where(dark, 0.10, 0.62)[:, None])
    fur.grow("fur", v, f, WHOLE, density, coat, 200_000 if quick else 620_000, fur.hair())
    eyes()
    nose_and_collar()
    whiskers()
