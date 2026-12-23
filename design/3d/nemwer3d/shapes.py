"""Soft shapes, from which every figure is cut.

A shape is a function: give it points, and it says how far each point is from the surface, negative inside. Two shapes
can therefore be blended, so that a leg grows out of a body and isn't stuck on. `mesh` turns a shape into triangles.

The figures look towards -y, z points up, x to their left. A sitting animal is about 2.5 units high.
"""

import numpy as np
from skimage import measure


def vec(*a):
    return np.array(a, dtype=np.float32)


def length(p):
    return np.sqrt((p * p).sum(-1))


# --- moving shapes -------------------------------------------------------------------------------


def turn(axis, degrees):
    """a rotation round x, y or z, as a matrix"""
    a = np.radians(degrees)
    c, s = np.cos(a), np.sin(a)
    rows = {
        "x": [[1, 0, 0], [0, c, -s], [0, s, c]],
        "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]],
        "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]],
    }
    return np.array(rows[axis], dtype=np.float32)


def place(shape, at=(0, 0, 0), turned=None, size=1.0):
    """the shape, first turned, then scaled, then moved"""
    at = vec(*at)

    def f(p):
        q = p - at
        if turned is not None:
            q = q @ turned  # points are rows, so this is the turn backwards
        return shape(q / size) * size

    return f


def mirrored(shape):
    """the shape on the left, and the same on the right"""
    return lambda p: shape(np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1))


def flipped(shape):
    """the shape on the other side only"""
    return lambda p: shape(p * vec(-1, 1, 1))


# --- solids --------------------------------------------------------------------------------------


def sphere(centre, r):
    centre = vec(*centre)
    return lambda p: length(p - centre) - r


def ellipsoid(centre, radii):
    centre, radii = vec(*centre), vec(*radii)

    def f(p):
        q = p - centre
        k0 = length(q / radii)
        k1 = length(q / (radii * radii))
        return np.where(k1 > 1e-6, k0 * (k0 - 1) / np.maximum(k1, 1e-6), -radii.min())

    return f


def cone(a, b, ra, rb):
    """a limb with round ends, from a (radius ra) to b (radius rb)"""
    a, b = vec(*a), vec(*b)
    ba = b - a
    l2 = float(ba @ ba)
    rr = ra - rb
    a2 = l2 - rr * rr
    il2 = 1 / l2

    def f(p):
        pa = p - a
        y = pa @ ba
        z = y - l2
        x2 = ((pa * l2 - y[..., None] * ba) ** 2).sum(-1)
        y2 = y * y * l2
        z2 = z * z * l2
        k = np.sign(rr) * rr * rr * x2
        d = (np.sqrt(x2 * a2 * il2) + y * rr) * il2 - ra
        d = np.where(np.sign(z) * a2 * z2 > k, np.sqrt(x2 + z2) * il2 - rb, d)
        return np.where((np.sign(z) * a2 * z2 <= k) & (np.sign(y) * a2 * y2 < k), np.sqrt(x2 + y2) * il2 - ra, d)

    return f


def tube(points, radii):
    """a tail or a horn: a tube through points, with a radius at each"""
    limbs = [cone(points[i], points[i + 1], radii[i] + 1e-5 * (i % 2), radii[i + 1]) for i in range(len(points) - 1)]
    return union(*limbs)


def cylinder(centre, r, half, round_=0.0, axis=2):
    centre = vec(*centre)
    o = [i for i in range(3) if i != axis]

    def f(p):
        q = p - centre
        d = np.stack([np.sqrt(q[..., o[0]] ** 2 + q[..., o[1]] ** 2) - r + round_, np.abs(q[..., axis]) - half + round_], -1)
        return np.minimum(d.max(-1), 0) + length(np.maximum(d, 0)) - round_

    return f


def torus(centre, r, thick, axis=2):
    centre = vec(*centre)
    o = [i for i in range(3) if i != axis]

    def f(p):
        q = p - centre
        x = np.sqrt(q[..., o[0]] ** 2 + q[..., o[1]] ** 2) - r
        return np.sqrt(x * x + q[..., axis] ** 2) - thick

    return f


def leaf(u, w, long, wide):
    """the leaf of the logo, flat: half length `long` along w, half width `wide` along u"""
    r = (long * long + wide * wide) / (2 * wide)
    d = r - wide
    return np.maximum(np.sqrt(w * w + (u - d) ** 2) - r, np.sqrt(w * w + (u + d) ** 2) - r)


def leaf_ear(centre, long, wide, lean, turned=0, back=0, cup=1.7, thick=0.060, tip=0.026):
    """an ear in the shape of the leaf in the logo, leaning outwards and hollow in front.
    Returns the ear and its inside, both for the figure's left"""
    R = turn("z", turned) @ turn("y", lean) @ turn("x", back)

    def ear(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]
        k = np.clip((z + long) / (2 * long), 0, 1)
        t = thick + (tip - thick) * k
        r = 0.022
        d2 = leaf(x, z, long, wide) + r
        dy = np.abs(y + cup * x * x) - t + r
        return np.sqrt(np.maximum(d2, 0) ** 2 + np.maximum(dy, 0) ** 2) + np.minimum(np.maximum(d2, dy), 0) - r

    def inside(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]
        hollow = y + cup * x**2
        return np.maximum.reduce([leaf(x, z - 0.06 * long, long * 0.72, wide * 0.56), hollow + 0.012, -hollow - 0.16, -0.30 * long - z])

    return place(ear, centre, R), place(inside, centre, R)


# --- flat marks, seen from the front -------------------------------------------------------------


def almond(x, z, long, high, tilt=0):
    """the opening of an eye"""
    r = (long * long + high * high) / (2 * high)
    d = r - high
    a = np.radians(tilt)

    def f(p):
        px = p[..., 0] - x
        pz = p[..., 2] - z
        u = px * np.cos(a) + pz * np.sin(a)
        w = -px * np.sin(a) + pz * np.cos(a)
        return np.maximum(np.sqrt(u * u + (w - d) ** 2) - r, np.sqrt(u * u + (w + d) ** 2) - r)

    return f


def stroke(points, half, end=None):
    """a line through points (x, z), with its half width at the start and at the end"""
    end = half if end is None else end
    P = np.array(points, dtype=np.float32)
    n = len(P) - 1
    parts = np.hypot(*(P[1:] - P[:-1]).T)
    s = np.r_[0, np.cumsum(parts)] / parts.sum()

    def f(p):
        q = np.stack([p[..., 0], p[..., 2]], -1)
        best = None
        for i in range(n):
            a, b = P[i], P[i + 1]
            ba = b - a
            h = np.clip(((q - a) @ ba) / (ba @ ba), 0, 1)
            d = np.sqrt((((q - a) - h[..., None] * ba) ** 2).sum(-1)) - (half + (end - half) * (s[i] + h * (s[i + 1] - s[i])))
            best = d if best is None else np.minimum(best, d)
        return best

    return f


# --- putting shapes together ---------------------------------------------------------------------


def union(*shapes):
    return lambda p: np.minimum.reduce([f(p) for f in shapes])


def common(*shapes):
    """only where all shapes are"""
    return lambda p: np.maximum.reduce([f(p) for f in shapes])


def soft_min(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * h * k / 6


def blend(k, *shapes):
    """a union with soft seams, about k wide"""

    def f(p):
        d = shapes[0](p)
        for g in shapes[1:]:
            d = soft_min(d, g(p), k)
        return d

    return f


def carve(k, shape, hole):
    """the shape without the hole, with a soft rim"""
    return lambda p: -soft_min(-shape(p), hole(p), k)


def spline(points, n=24):
    """a smooth line of about n points through the given ones"""
    P = np.array(points, float)
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    m = len(P) - 3
    for i in range(m):
        for t in np.linspace(0, 1, max(2, n // m), endpoint=(i == m - 1)):
            a, b, c, d = P[i : i + 4]
            out.append(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t**3))
    return np.array(out)


# --- from a shape to triangles -------------------------------------------------------------------


def grid(shape, low, high, step):
    """the distances on a regular grid between two corners"""
    ax = [np.arange(low[i], high[i] + step, step, dtype=np.float32) for i in range(3)]
    out = np.empty([len(a) for a in ax], dtype=np.float32)
    Y, Z = np.meshgrid(ax[1], ax[2], indexing="ij")
    many = max(1, int(3e6 / Y.size))
    for i in range(0, len(ax[0]), many):
        xs = ax[0][i : i + many]
        p = np.empty((len(xs),) + Y.shape + (3,), dtype=np.float32)
        p[..., 0] = xs[:, None, None]
        p[..., 1] = Y
        p[..., 2] = Z
        out[i : i + many] = shape(p)
    return out


def slope(shape, p, e=0.004):
    """the direction away from the surface, at each point"""
    g = np.stack([shape(p + vec(*(e * (np.arange(3) == i)))) - shape(p - vec(*(e * (np.arange(3) == i)))) for i in range(3)], -1)
    return g / np.maximum(np.linalg.norm(g, axis=-1, keepdims=True), 1e-6)


def mesh(shape, low, high, step):
    """vertices and triangles of the surface between two corners. The corners must lie outside the shape"""
    v, f, _, _ = measure.marching_cubes(grid(shape, low, high, step), 0.0, spacing=(step,) * 3)
    v = v + np.array(low)
    e = step * 0.25
    for _ in range(2):  # settle every vertex exactly on the surface
        p = v.astype(np.float32)
        d = shape(p)
        g = np.stack([shape(p + vec(*(e * (np.arange(3) == i)))) - shape(p - vec(*(e * (np.arange(3) == i)))) for i in range(3)], -1) / (
            2 * e
        )
        v = v - (d / np.maximum((g * g).sum(-1), 1e-6))[:, None] * g * 0.9
    return v, f[:, ::-1]


def patch(shape, mark, low, high, step, lift=0.008):
    """the piece of the surface under a flat mark, slightly raised, such as a nose"""
    shell = lambda p: np.maximum.reduce([shape(p) - lift, -(shape(p) + lift * 1.5), mark(p)])
    v, f, _, _ = measure.marching_cubes(grid(shell, low, high, step), 0.0, spacing=(step,) * 3)
    v = v + np.array(low)
    f = f[:, ::-1]
    under = shape(v.astype(np.float32)) < -lift * 0.6
    f = f[~under[f].all(1)]
    used = np.unique(f)
    new = -np.ones(len(v), int)
    new[used] = np.arange(len(used))
    return v[used], new[f]
