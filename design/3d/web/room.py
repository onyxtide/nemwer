"""Paints the room that the figures mirror, for viewers that can't build it themselves, such as <model-viewer>.

    python web/room.py        writes web/room.hdr

It is the room of `stoneLight` in stone.js: the same walls and the same six lamps, as a picture of everything that can be
seen from the middle. The same input gives the same file."""

from pathlib import Path

import numpy as np

WIDTH, HEIGHT, FINER = 256, 128, 6  # each point is the middle of 6 × 6 looks into the room
WALLS = np.array([0.8, 0.88, 1]) * 0.55
LAMPS = (  # colour, power, size and place, as in stone.js
    ((1, 0.96, 0.9), 620, 3.2, (-4, 6, 4.5)),
    ((0.82, 0.9, 1), 170, 4, (5.5, 2.2, 3.5)),
    ((1, 1, 1), 420, 2.4, (2.5, 5, -5)),
    ((0.55, 0.75, 1), 380, 1.6, (-3.2, 2, -3.2)),
    ((1, 0.78, 0.42), 420, 1, (3.8, 0.3, -1.6)),
    ((1, 1, 1), 170, 0.8, (-0.6, 3.1, 6)),
)


def room():
    """What each direction shows, from the top row to the bottom row."""
    across = ((np.arange(WIDTH * FINER) + 0.5) / (WIDTH * FINER) - 0.5) * 2 * np.pi
    up = (0.5 - (np.arange(HEIGHT * FINER) + 0.5) / (HEIGHT * FINER)) * np.pi
    across, up = np.meshgrid(across, up)
    way = np.stack([np.cos(up) * np.cos(across), np.sin(up), np.cos(up) * np.sin(across)], axis=-1)
    seen = np.broadcast_to(WALLS, way.shape).copy()
    nearest = np.full(way.shape[:2], np.inf)
    for colour, power, size, place in LAMPS:
        place = np.array(place, float)
        front = -place / np.linalg.norm(place)  # every lamp looks at the middle
        right = np.cross((0, 1, 0), front)
        right /= np.linalg.norm(right)
        above = np.cross(front, right)
        towards = way @ front
        with np.errstate(divide="ignore"):
            far = (place @ front) / towards
        hit = way * far[..., None] - place
        lit = (towards < 0) & (abs(hit @ right) < size / 2) & (abs(hit @ above) < size / 2) & (far < nearest)
        seen[lit] = np.array(colour) * power / (np.pi * size * size)
        nearest[lit] = far[lit]
    return seen.reshape(HEIGHT, FINER, WIDTH, FINER, 3).mean(axis=(1, 3))


def hdr(picture):
    """A Radiance file: three bytes of colour and one for how bright it is, with repeated bytes counted."""
    brightest = picture.max(axis=-1)
    share, power = np.frexp(brightest)
    points = np.dstack([picture * (share * 256 / brightest)[..., None], power + 128]).astype(np.uint8)
    out = bytearray(b"#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n" + f"-Y {HEIGHT} +X {WIDTH}\n".encode())
    for row in points:
        out += bytes([2, 2, WIDTH >> 8, WIDTH & 255])
        for channel in row.T.tolist():
            out += packed(channel)
    return bytes(out)


def packed(values):
    """`3, 3, 3, 3, 7, 8` becomes `4 times 3, then 2 single ones`."""
    out, single, at = bytearray(), [], 0
    while at < len(values):
        same = 1
        while at + same < len(values) and same < 127 and values[at + same] == values[at]:
            same += 1
        if same >= 3 or len(single) == 128:
            if single:
                out += bytes([len(single), *single])
                single = []
        if same >= 3:
            out += bytes([128 + same, values[at]])
        else:
            same = 1
            single.append(values[at])
        at += same
    if single:
        out += bytes([len(single), *single])
    return out


if __name__ == "__main__":
    file = Path(__file__).with_name("room.hdr")
    file.write_bytes(hdr(room()))
    print(f"{file.name}: {file.stat().st_size / 1000:.1f} kB")
