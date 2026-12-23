"""From what Blender draws to the pictures that the app and the website load."""

import io

from PIL import Image

LARGEST_PICTURE, LARGEST_SHEET = 300_000, 1_000_000


def save(picture, path, limit):
    """a transparent WebP picture, as good as the limit in bytes allows"""
    for quality in range(92, 40, -4):
        out = io.BytesIO()
        picture.save(out, "WEBP", quality=quality, method=6, alpha_quality=95)
        if out.tell() <= limit:
            break
    with open(path, "wb") as f:
        f.write(out.getvalue())
    print(f"{path}: {picture.width} × {picture.height}, {out.tell() / 1000:.0f} kB")


def convert(png, path):
    save(Image.open(png).convert("RGBA"), path, LARGEST_PICTURE)


def sheet(pngs, across, path):
    """many views on one sheet, from left to right and from top to bottom"""
    views = [Image.open(p).convert("RGBA") for p in pngs]
    w, h = views[0].size
    out = Image.new("RGBA", (across * w, -(-len(views) // across) * h))
    for i, v in enumerate(views):
        out.paste(v, (i % across * w, i // across * h))
    save(out, path, LARGEST_SHEET)
