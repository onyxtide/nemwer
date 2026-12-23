"""The rabbit of Fibonacci's puzzle, sitting up."""

import numpy as np

from nemwer3d.shapes import blend, cone, ellipsoid, flipped, leaf_ear, mirrored, sphere, turn, union, vec
from nemwer3d.studio import Camera

ID = "rabbit"
CAMERA = Camera((0, 0, 1.35), 9.4, -24, 7, 104)
PARTS = [
    "rabbit-paws",
    "rabbit-haunches",
    "rabbit-back",
    "rabbit-forelegs",
    "rabbit-chest",
    "rabbit-collar",
    "rabbit-face",
    "rabbit-crown",
    "rabbit-ears",
    "rabbit-eyes",
]

HEAD_AT, HEAD_SIZE, HEAD_TURNED = (0, -0.16, 1.36), 1.06, turn("z", -14) @ turn("x", 2)
EAR = dict(centre=(0.175, 0.10, 0.80), long=0.60, wide=0.165, lean=9, turned=-14, back=-7, cup=2.1, thick=0.085, tip=0.040)


def build(kit):
    R = HEAD_TURNED
    to_body = lambda p: (np.asarray(p, float) * HEAD_SIZE) @ R.T.astype(float) + np.array(HEAD_AT)
    skull = ellipsoid((0, 0, 0), (0.43, 0.42, 0.385))
    cheeks = mirrored(sphere((0.17, -0.20, -0.11), 0.225))
    muzzle = mirrored(ellipsoid((0.072, -0.385, -0.120), (0.105, 0.095, 0.088)))
    head = blend(0.08, blend(0.14, skull, cheeks), muzzle)
    small = lambda v: 1 + 1.6 * np.exp(-((v - np.array([0, -0.42, -0.12])) ** 2).sum(1) / 0.04)
    kit.facet("head", head, (-0.55, -0.60, -0.50), (0.55, 0.52, 0.50), 0.018, 120, small, place=to_body)
    ear, _ = leaf_ear(**EAR)
    for d in (1, -1):
        kit.facet(
            f"ear{d}",
            ear if d > 0 else flipped(ear),
            (min(-0.1 * d, 0.6 * d), -0.35, 0.1),
            (max(-0.1 * d, 0.6 * d), 0.45, 1.5),
            0.018,
            34,
            symmetric=False,
            place=to_body,
        )
    trunk = cone((0, -0.02, 0.92), (0, 0.17, 0.50), 0.335, 0.50)
    haunches = mirrored(ellipsoid((0.315, 0.10, 0.40), (0.265, 0.44, 0.39)))
    kit.facet("torso", blend(0.09, trunk, haunches), (-0.72, -0.72, -0.02), (0.72, 0.90, 1.35), 0.022, 150)
    for d in (1, -1):
        arm = union(
            cone((0.170 * d, -0.26, 0.82), (0.140 * d, -0.38, 0.12), 0.125, 0.095),
            ellipsoid((0.140 * d, -0.44, 0.080), (0.105, 0.155, 0.080)),
        )
        kit.facet(f"arm{d}", arm, (min(0, 0.36 * d), -0.66, -0.02), (max(0, 0.36 * d), 0, 1.0), 0.015, 38, symmetric=False)
        foot = ellipsoid((0.375 * d, -0.32, 0.080), (0.130, 0.330, 0.082))
        kit.facet(f"foot{d}", foot, (min(0.2 * d, 0.55 * d), -0.70, -0.02), (max(0.2 * d, 0.55 * d), 0.06, 0.2), 0.014, 24, symmetric=False)
    kit.facet("tail", sphere((0, 0.68, 0.34), 0.175), (-0.2, 0.45, 0.12), (0.2, 0.9, 0.55), 0.016, 24, symmetric=False)
    kit.eyes(0.215, -0.358, 0.078, 0.76, to_body, R, side=0.58, tilt=0.10, lid=0.85)
    at = to_body((0, -0.505, -0.075))
    polished = kit.polished("nose", at)[0]
    outline = [(-0.050, 0.022), (0.050, 0.022), (0.014, -0.032), (-0.014, -0.032)]
    kit.stone(
        "nose",
        outline,
        at,
        R @ vec(0, -1, 0.25),
        R @ vec(0, 0, 1),
        0.018,
        kit.citrine if polished else kit.night,
        0.006 if polished else None,
    )
    kit.ring((0, -0.075, 1.02), 0.350, 0.034, None, (-8, 0), 22, "collar", 5)
    kit.coin((0, -0.46, 0.86), 0.105, normal=(0, -1, 0.14), depth=0.034, rim=0.010)
    return kit.group("rabbit-figure")


def part(name, P):
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    all_ = lambda p: np.full(len(P), p)
    if name.startswith("foot"):
        return all_("rabbit-paws")
    if name.startswith("arm"):
        return np.where(z < 0.20, "rabbit-paws", "rabbit-forelegs")
    if name == "tail":  # from the front nobody sees it, so it shines together with the haunches
        return all_("rabbit-haunches")
    if name.startswith("ear"):
        return all_("rabbit-ears")
    if name.startswith(("collar", "sun")):
        return all_("rabbit-collar")
    if name.startswith("eye"):
        return all_("rabbit-eyes")
    if name == "torso":
        chest = (y < -0.10) & ((z > 0.62) | (x < 0.16))
        return np.where(chest, "rabbit-chest", np.where((z < 0.62) & (x > 0.12), "rabbit-haunches", "rabbit-back"))
    if name == "head":
        up = (((P - np.array(HEAD_AT)) @ HEAD_TURNED) / HEAD_SIZE)[:, 2]
        return np.where(up > 0.14, "rabbit-crown", "rabbit-face")
    return all_("rabbit-face")
