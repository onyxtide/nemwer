"""The Nemwer bull, from the logo, with the sun between its horns. It stands for Nemwer and isn't the animal of a chapter.

The licence of this figure is different: see design/README.md."""

import numpy as np

from nemwer3d.shapes import blend, common, cone, ellipsoid, flipped, leaf_ear, mirrored, sphere, spline, tube, turn, union, vec
from nemwer3d.studio import Camera

ID = "mnevis-bull"
CAMERA = Camera((0.26, 0.09, 1.51), 12.2, -30, 11, 122)
PARTS = [
    "bull-hooves",
    "bull-legs",
    "bull-belly",
    "bull-back",
    "bull-shoulders",
    "bull-chest",
    "bull-muzzle",
    "bull-face",
    "bull-ears",
    "bull-horns",
    "bull-sun",
    "bull-eyes",
]

HEAD_AT, LOOKS_ASIDE = (0, -0.62, 1.62), -10
HORN = [
    (0, 0.06, 0.44),
    (0.30, 0.06, 0.475),
    (0.60, 0.05, 0.62),
    (0.765, 0.03, 0.90),
    (0.79, 0.01, 1.17),
    (0.865, -0.01, 1.42),
    (0.975, -0.03, 1.60),
]
TAIL = [(0.0, 1.50, 1.12), (0.10, 1.68, 0.98), (0.20, 1.70, 0.70), (0.22, 1.62, 0.46)]


def head_place(aside):
    R = turn("z", aside)
    return R, lambda p: np.asarray(p, float) @ R.T.astype(float) + np.array(HEAD_AT)


def sun(kit, aside=LOOKS_ASIDE):
    R, to_body = head_place(aside)
    kit.coin(to_body((0, -0.02, 1.05)), 0.440, 18, R @ vec(0, -1, 0), R @ vec(0, 0, 1), 0.095, 0.017, 0.68)


def animal(kit, aside=LOOKS_ASIDE):
    """the bull without the sun"""
    R, to_body = head_place(aside)
    top = ellipsoid((0, 0.02, 0.10), (0.40, 0.36, 0.34))
    muzzle = ellipsoid((0, -0.30, -0.40), (0.275, 0.235, 0.215))
    middle = cone((0, -0.02, 0.02), (0, -0.25, -0.32), 0.33, 0.245)
    brow = mirrored(sphere((0.20, -0.20, 0.10), 0.17))
    poll = ellipsoid((0, 0.05, 0.38), (0.30, 0.22, 0.16))
    head = blend(0.08, blend(0.10, top, middle, brow), muzzle, poll)
    kit.facet("head", head, (-0.55, -0.72, -0.72), (0.55, 0.50, 0.66), 0.020, 150, lambda v: 1 + 0.9 * (v[:, 1] < -0.2), place=to_body)
    ear, _ = leaf_ear((0.72, 0.06, 0.17), 0.37, 0.165, 97, -10, 0, cup=1.0, thick=0.075, tip=0.035)
    line = spline(HORN, 46)
    horn = tube(line, np.maximum(0.185 * (1 - np.linspace(0, 1, len(line)) ** 2.2) ** 0.85, 0.020))
    for d in (1, -1):
        side = lambda f: f if d > 0 else flipped(f)
        kit.facet(
            f"ear{d}",
            side(ear),
            (min(0.2 * d, 1.2 * d), -0.30, -0.15),
            (max(0.2 * d, 1.2 * d), 0.40, 0.45),
            0.018,
            20,
            symmetric=False,
            place=to_body,
        )
        kit.facet(
            f"horn{d}",
            side(horn),
            (min(-0.2 * d, 1.2 * d), -0.30, 0.15),
            (max(-0.2 * d, 1.2 * d), 0.40, 1.75),
            0.022,
            40,
            symmetric=False,
            place=to_body,
        )
    trunk = cone((0, -0.02, 1.02), (0, 1.02, 0.96), 0.52, 0.50)
    belly = ellipsoid((0, 0.52, 0.86), (0.53, 0.78, 0.46))
    hump = ellipsoid((0, 0.02, 1.32), (0.33, 0.40, 0.30))
    neck = cone((0, 0.02, 1.20), (0, -0.48, 1.60), 0.42, 0.32)
    dewlap = ellipsoid((0, -0.36, 1.10), (0.15, 0.24, 0.40))
    kit.facet("trunk", blend(0.10, blend(0.16, trunk, belly, hump, neck), dewlap), (-0.75, -1.0, 0.25), (0.75, 1.75, 2.15), 0.028, 190)
    for d in (1, -1):
        for y0, y1, r, which in ((-0.06, -0.12, 0.235, "front"), (1.05, 1.09, 0.27, "back")):
            leg = union(
                cone((0.27 * d, y0, 0.86), (0.268 * d, y1, 0.20), r, 0.150),
                cone((0.268 * d, y1, 0.13), (0.268 * d, y1, 0.02), 0.160, 0.175),
            )
            leg = common(leg, lambda p: -p[..., 2])  # flat hooves
            kit.facet(
                f"leg-{which}{d}", leg, (min(0, 0.6 * d), y0 - 0.36, -0.02), (max(0, 0.6 * d), y0 + 0.36, 1.18), 0.022, 34, symmetric=False
            )
    line = spline(TAIL, 24)
    tail = union(tube(line, np.linspace(0.080, 0.050, len(line))), ellipsoid((0.225, 1.60, 0.36), (0.10, 0.10, 0.19)))
    kit.facet("tail", tail, (-0.2, 1.3, 0.1), (0.45, 1.9, 1.3), 0.018, 34, symmetric=False)
    kit.eyes(0.222, -0.350, 0.075, 0.86, to_body, R, pupil=(0.082, 0.084), lid=0.72)
    for d in (1, -1):
        at = to_body((0.115 * d, -0.545, -0.365))
        outline = [(-0.050, 0.0), (-0.01, 0.034), (0.045, 0.018), (0.03, -0.030), (-0.02, -0.034)]
        kit.stone(
            f"nostril{d}",
            outline,
            at,
            R @ vec(0.2 * d, -1, 0.1),
            R @ vec(0, 0, 1),
            0.012,
            kit.night,
            0.006 if kit.polished("nostril", at)[0] else None,
        )


def build(kit):
    animal(kit)
    sun(kit)
    return kit.group("bull-figure")


FROM_THE_FRONT = Camera((0, 0.10, 1.62), 12.0, 0, 9, 85)
SHOTS = dict(  # the two pictures of the daily goal, in which the sun rises between the horns
    front=dict(camera=FROM_THE_FRONT, build=lambda kit: animal(kit, 0)),
    sun=dict(camera=FROM_THE_FRONT, build=lambda kit: sun(kit, 0)),
)


def part(name, P):
    y, z = P[:, 1], P[:, 2]
    all_ = lambda p: np.full(len(P), p)
    if name.startswith("leg"):
        return np.where(z < 0.24, "bull-hooves", "bull-legs")
    if name == "tail":  # from the front nobody sees it, so it shines together with the back
        return all_("bull-back")
    if name.startswith("ear"):
        return all_("bull-ears")
    if name.startswith("horn"):
        return all_("bull-horns")
    if name.startswith("sun"):
        return all_("bull-sun")
    if name.startswith("eye"):
        return all_("bull-eyes")
    if name.startswith("nostril"):
        return all_("bull-muzzle")
    if name == "trunk":
        lower = np.where(z < 0.82, "bull-belly", "bull-back")
        return np.where(y < -0.18, "bull-chest", np.where((z > 1.12) & (y < 0.45), "bull-shoulders", lower))
    up = ((P - np.array(HEAD_AT)) @ turn("z", LOOKS_ASIDE))[:, 2]
    return np.where(up < -0.24, "bull-muzzle", "bull-face")
