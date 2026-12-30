"""Compares the colours in nemwer.css with nemwer.json and measures how well they can be told apart.

    python3 design/tokens/check.py            # only look
    python3 design/tokens/check.py --write    # copy the colours of nemwer.json into nemwer.css, then look

The limits are those of WCAG 2.2: 4.5 to 1 for words, 3 to 1 for edges, suns and shapes in pictures.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
COLOURS = json.loads((HERE / "nemwer.json").read_text(encoding="utf-8"))["colours"]
CSS = HERE / "nemwer.css"

# each block of colours in nemwer.css, by the line that opens it
BLOCKS = {":root {": "dark", ':root[data-look="light"] {': "light", ':root[data-look="device"] {': "light"}

BACKGROUNDS = ("ground", "sky", "sky-high")
WORDS = [(word, back) for word in ("ink", "ink-soft", "action", "ember-text") for back in BACKGROUNDS[:2]]
WORDS += [("ink", "sky-high"), ("ink-soft", "sky-high"), ("action", "sky-high")]
WORDS += [("on-action", "action"), ("on-gold", "gold"), ("on-gold", "white"), ("ink", "gold-wash")]
WORDS += [("ink", "ember-wash"), ("ember-text", "ember-wash")]
SHAPES = [(shape, back) for shape in ("edge", "sun", "blue", "ember", "leaf", "violet") for back in BACKGROUNDS[:2]]


def css_with_colours(css: str) -> str:
    """nemwer.css with every colour as it is in nemwer.json"""
    lines, look = css.split("\n"), None
    for i, line in enumerate(lines):
        look = BLOCKS.get(line.strip(), look)
        found = re.match(r"(\s*--nw-)([a-z-]+): ([^;]+);(.*)$", line)
        if found and look and found[2] in COLOURS:
            lines[i] = f"{found[1]}{found[2]}: {COLOURS[found[2]][look].lower()};{found[4]}"
    return "\n".join(lines)


def missing(css: str) -> list[str]:
    counts = {name: len(re.findall(rf"--nw-{name}: ", css)) for name in COLOURS}
    return [f"--nw-{name} stands {n} times in nemwer.css instead of 3" for name, n in counts.items() if n != 3]


def light_of(colour: str) -> float:
    parts = [int(colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    red, green, blue = (p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(one: str, other: str) -> float:
    low, high = sorted((light_of(one), light_of(other)))
    return (high + 0.05) / (low + 0.05)


def colour(name: str, look: str) -> str:
    if name == "sun":  # what counts is its edge, and without one the gold itself
        edge = COLOURS["gold-line"][look]
        return COLOURS["gold"][look] if edge == "transparent" else edge
    return COLOURS[name][look]


def too_close() -> list[str]:
    out = []
    for look in ("dark", "light"):
        for pairs, limit in ((WORDS, 4.5), (SHAPES, 3.0)):
            for front, back in pairs:
                ratio = contrast(colour(front, look), colour(back, look))
                if ratio < limit:
                    out.append(f"{look}: {front} on {back} is {ratio:.2f} to 1, and needs {limit}")
    return out


def main() -> int:
    css = CSS.read_text(encoding="utf-8")
    if "--write" in sys.argv[1:]:
        css = css_with_colours(css)
        CSS.write_text(css, encoding="utf-8")
    problems = missing(css) + too_close()
    if css != css_with_colours(css):
        problems.append("nemwer.css has other colours than nemwer.json. Run this again with --write")
    print("\n".join(problems) or f"{len(COLOURS)} colours: the files agree, and everything can be told apart")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
