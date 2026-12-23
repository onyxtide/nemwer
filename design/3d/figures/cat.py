"""The cat of quantum mechanics, sitting or asleep, cut from stone."""

import numpy as np

from nemwer3d.shapes import blend, almond, carve, common, cone, ellipsoid, leaf_ear, mirrored, place, sphere, spline, tube, turn, union, vec
from nemwer3d.studio import Camera

ID = "cat"
CAMERA = Camera((0.16, -0.07, 1.32), 9.8, -24, 7, 108)
PARTS = [
    "cat-paws",
    "cat-tail",
    "cat-haunches",
    "cat-back",
    "cat-forelegs",
    "cat-chest",
    "cat-collar",
    "cat-face",
    "cat-crown",
    "cat-ears",
    "cat-eyes",
]

# --- its shape, also used by the living cat ------------------------------------------------------

TAIL = [
    (0.02, 0.64, 0.17),
    (0.40, 0.74, 0.12),
    (0.76, 0.50, 0.11),
    (0.88, 0.06, 0.11),
    (0.80, -0.36, 0.11),
    (0.50, -0.66, 0.11),
    (0.14, -0.78, 0.105),
]
EYE, EYEBALL = (0.215, -0.335, 0.045), 0.168


def head_shape(ears, slim=0.0, lids=False, opening=(0.152, 0.100), tilt=15):
    """skull, cheeks, muzzle, brow and ears, looking towards -y. Returns the head and the inside of the left ear.
    lids cuts the opening of the eyes, for the living cat"""
    skull = ellipsoid((0, 0, 0.02), (0.545 - 0.10 * slim, 0.50, 0.455))
    cheeks = mirrored(ellipsoid((0.275 - 0.07 * slim, -0.17, -0.145), (0.265 - 0.05 * slim, 0.27, 0.215)))
    whisker_pads = mirrored(ellipsoid((0.105, -0.485, -0.175), (0.128, 0.105, 0.092)))
    chin = ellipsoid((0, -0.435, -0.285), (0.105, 0.085, 0.075))
    nose_bridge = cone((0, -0.34, 0.16), (0, -0.555, -0.055), 0.13, 0.062)
    brow = mirrored(cone((0.09, -0.415, 0.215), (0.33, -0.27, 0.225), 0.050, 0.040))
    ear, inside = leaf_ear(cup=2.0, thick=0.052, tip=0.018, **ears)
    head = blend(0.10, blend(0.17, skull, cheeks), nose_bridge)
    head = blend(0.10, blend(0.055, head, whisker_pads, chin), brow)
    head = blend(0.06, head, mirrored(ear))
    if lids:
        flat = mirrored(almond(EYE[0], EYE[2], *opening, tilt))
        head = blend(0.045, head, mirrored(sphere(EYE, EYEBALL + 0.016)))
        head = carve(0.014, head, lambda p: np.maximum(flat(p), p[..., 1] + 0.12))
        head = union(head, mirrored(sphere(EYE, EYEBALL - 0.02)))
    return head, inside


def tail_shape(start, end, n=48):
    line = spline(TAIL, n)
    k = np.linspace(0, 1, len(line))
    return tube(line, start * (1 - k) + end * k - 0.022 * np.clip((k - 0.86) / 0.14, 0, 1) ** 2)


# --- cut from stone ------------------------------------------------------------------------------

SLIM = 0.10
POINTED_EARS = dict(centre=(0.29 - 0.06 * SLIM, 0.05, 0.47), long=0.45, wide=0.215, lean=14, turned=-12, back=4)
HEAD_AT, HEAD_SIZE, HEAD_TURNED = (0, -0.12, 1.86), 1.10, turn("z", -14) @ turn("x", 2)


def head(kit, at, size, turned, awake=True, count=170):
    """the head, placed; count is the number of corners of its facets"""
    to_body = lambda p: (np.asarray(p, float) * size) @ turned.T.astype(float) + np.array(at)
    shape, _ = head_shape(POINTED_EARS, SLIM)
    small = lambda v: 1 + 3.0 * np.exp(-((v - np.array([0, -0.5, -0.14])) ** 2).sum(1) / 0.05)  # smaller facets round the muzzle
    kit.facet(
        "head",
        shape,
        (-0.78, -0.72, -0.50),
        (0.78, 0.62, 1.02),
        0.020,
        count,
        lambda v: small(v) * np.where(v[:, 2] > 0.50, 0.42, 1.0),
        place=to_body,
    )

    def on_face(points, lift=0.026):
        """points in front of the face, moved back until they lie on it"""
        p = np.asarray(points, np.float32).copy()
        for _ in range(10):
            p[:, 1] += shape(p) * 0.9
        return to_body(p + np.array([0, -lift, 0]))

    if awake:
        kit.eyes(0.232, -0.425, 0.045, 1.0, to_body, turned)
    else:
        for d in (1, -1):
            lid = [
                (0.085 * d, -0.6, 0.050),
                (0.150 * d, -0.6, -0.012),
                (0.235 * d, -0.6, -0.026),
                (0.320 * d, -0.6, 0.006),
                (0.372 * d, -0.6, 0.062),
            ]
            kit.line(on_face(spline(lid, 14), 0.030), 0.0135, name="eye-lid")
            for x, z in ((0.225, -0.028), (0.300, -0.006)):
                kit.line(on_face([(x * d, -0.6, z), (x * d + 0.030 * d, -0.6, z - 0.052)], 0.030), 0.0085, name="eye-lash")
    polished = kit.polished("nose", to_body((0, -0.618, -0.078)))[0]
    outline = [(-0.066, 0.028), (0.066, 0.028), (0.018, -0.040), (-0.018, -0.040)]
    kit.stone(
        "nose",
        outline,
        to_body((0, -0.618, -0.078)),
        turned @ vec(0, -1, 0.25),
        turned @ vec(0, 0, 1),
        0.024,
        kit.citrine if polished else kit.night,
        0.007 if polished else None,
    )
    kit.line(on_face([(0, -0.7, -0.125), (0, -0.7, -0.185)]), 0.0085, name="mouth")
    for d in (1, -1):
        smile = [(0, -0.7, -0.185), (0.045 * d, -0.7, -0.222), (0.10 * d, -0.7, -0.216), (0.138 * d, -0.7, -0.176)]
        kit.line(on_face(spline(smile, 12)), 0.0085, name="mouth")


def sit(kit, detail=1.0):
    """sitting upright, with the tail round its feet"""
    many = lambda n: max(12, int(n * detail))
    head(kit, HEAD_AT, HEAD_SIZE, HEAD_TURNED, True, many(170))
    ribs = cone((0, -0.03, 1.14), (0, 0.17, 0.62), 0.335, 0.41)
    hips = ellipsoid((0, 0.30, 0.45), (0.43, 0.41, 0.43))
    neck = cone((0, -0.01, 1.22), (0, -0.04, 1.62), 0.285, 0.29)
    shoulders = mirrored(ellipsoid((0.20, -0.09, 0.98), (0.165, 0.22, 0.27)))
    chest = ellipsoid((0, -0.265, 1.12), (0.19, 0.13, 0.27))
    thighs = mirrored(place(ellipsoid((0, 0, 0), (0.215, 0.44, 0.335)), (0.335, 0.115, 0.38), turn("x", -14)))
    torso = blend(0.07, blend(0.12, blend(0.18, ribs, hips, neck), shoulders, chest), thighs)
    kit.facet("torso", torso, (-0.72, -0.72, 0.02), (0.72, 0.86, 1.72), 0.022, many(176), lambda v: 1 + 0.7 * (v[:, 1] < -0.10))
    for d in (1, -1):
        leg = blend(
            0.05,
            cone((0.190 * d, -0.235, 0.92), (0.172 * d, -0.345, 0.44), 0.132, 0.098),
            cone((0.172 * d, -0.345, 0.44), (0.165 * d, -0.350, 0.13), 0.098, 0.088),
        )
        leg = union(leg, ellipsoid((0.165 * d, -0.43, 0.085), (0.122, 0.185, 0.085)))
        leg = blend(0.03, leg, sphere((0.165 * d, -0.36, 0.12), 0.05))
        kit.facet(
            f"arm{d}",
            leg,
            (min(0.0, 0.36 * d), -0.66, -0.01),
            (max(0.0, 0.36 * d), -0.02, 1.12),
            0.015,
            many(46),
            lambda v: 1 + 1.2 * (v[:, 2] < 0.2),
            symmetric=False,
        )
        foot = cone((0.41 * d, 0.10, 0.085), (0.435 * d, -0.33, 0.082), 0.085, 0.112)
        kit.facet(
            f"foot{d}",
            foot,
            (min(0.27 * d, 0.57 * d), -0.47, -0.04),
            (max(0.27 * d, 0.57 * d), 0.21, 0.22),
            0.014,
            many(22),
            symmetric=False,
        )
    kit.facet("tail", tail_shape(0.14, 0.085), (-0.20, -0.98, -0.01), (1.12, 0.98, 0.40), 0.020, many(66), symmetric=False)
    kit.ring((0, -0.045, 1.425), 0.335, 0.036, None, (-10, 0), 22, "collar", 5)
    kit.coin((0, -0.445, 1.225), 0.125)


def sleep(kit, detail=1.0):
    """curled up, with the head on the paws and the tail round the front"""
    many = lambda n: max(12, int(n * detail))
    head(kit, (-0.50, -0.32, 0.56), 1.0, turn("z", -16) @ turn("y", -9) @ turn("x", 14), False, many(150))
    body = blend(
        0.20,
        ellipsoid((0.12, 0.14, 0.40), (0.84, 0.58, 0.40)),
        ellipsoid((0.52, 0.04, 0.39), (0.42, 0.50, 0.385)),
        ellipsoid((-0.30, 0.10, 0.37), (0.42, 0.44, 0.36)),
    )
    kit.facet("body", body, (-0.95, -0.70, -0.02), (1.12, 0.86, 0.92), 0.024, many(150), symmetric=False)
    paws = union(ellipsoid((-0.18, -0.62, 0.085), (0.22, 0.125, 0.085)), ellipsoid((-0.52, -0.78, 0.075), (0.21, 0.120, 0.080)))
    kit.facet("paw", paws, (-0.78, -0.94, -0.02), (0.08, -0.46, 0.2), 0.014, many(34), symmetric=False)
    line = spline(
        [(0.86, 0.24, 0.17), (1.03, -0.18, 0.12), (0.86, -0.56, 0.11), (0.50, -0.80, 0.105), (0.12, -0.94, 0.10), (-0.20, -1.02, 0.095)], 40
    )
    kit.facet(
        "tail",
        tube(line, np.linspace(0.125, 0.080, len(line))),
        (-0.36, -1.16, -0.02),
        (1.20, 0.42, 0.34),
        0.018,
        many(58),
        symmetric=False,
    )
    kit.coin((-0.16, -0.755, 0.215), 0.095, normal=(-0.1, -1, 0.5))


def build(kit):
    sit(kit)
    return kit.group("cat-figure")


def part(name, P):
    """which part of the sitting cat the points of a piece belong to"""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    all_ = lambda p: np.full(len(P), p)
    if name.startswith("foot"):
        return all_("cat-paws")
    if name.startswith("arm"):
        return np.where(z < 0.20, "cat-paws", "cat-forelegs")
    if name == "tail":
        return all_("cat-tail")
    if name.startswith(("collar", "sun")):
        return all_("cat-collar")
    if name.startswith("eye"):
        return all_("cat-eyes")
    if name == "torso":
        chest = (y < -0.12) & ((z > 0.66) | (x < 0.16))
        return np.where(chest, "cat-chest", np.where((z < 0.64) & (x > 0.10), "cat-haunches", "cat-back"))
    if name == "head":
        up = (((P - np.array(HEAD_AT)) @ HEAD_TURNED) / HEAD_SIZE)[:, 2]
        return np.where(up > 0.47, "cat-ears", np.where(up > 0.20, "cat-crown", "cat-face"))
    return all_("cat-face")  # nose and mouth
