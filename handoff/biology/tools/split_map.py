"""Splits the sheet of a map among several readers: each gets some units in full, and the list of all the others."""
import re, sys
from pathlib import Path

sheet, out, count = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3])
t = sheet.read_text(encoding="utf-8")
head, rest = t.split("\n## ", 1)
parts = re.split(r"\n(?=## )", "## " + rest)
units = [p for p in parts if not p.startswith("## map:") and not p.startswith("## Your answers")]
whole = next((p for p in parts if p.startswith("## map:")), None)
answers = next(p for p in parts if p.startswith("## Your answers"))
name = lambda p: re.match(r"## ([a-z0-9-]+):", p)[1]
title = lambda p: re.match(r"## [a-z0-9-]+: (.*)", p)[1]
seals = dict(re.findall(r"^  ([a-z0-9-]+): ([0-9a-f]{12})$", answers, re.M))


def short(p):
    found = re.findall(r"^- \*\*(.+?)\*\* \(`([a-z0-9-]+)`, (\w+), needs ([^)]*)\): (.*)$", p, re.M)
    return f"- {title(p)} (`{name(p)}`): " + "; ".join(f"{c[0]} (`{c[1]}`)" for c in found)


def longer(p):
    keep = p.split("\nAnimal:")[0]
    return keep.rstrip()


def form(names):
    before, _ = answers.rsplit("```yaml", 1)
    lines = ["sheet: map", re.search(r"^subject: .*$", answers, re.M)[0], "seals:"] + [f"  {n}: {seals[n]}" for n in names] + ["units:"]
    for n in names:
        lines += [f"  {n}:", "    verdict:", "    note: >-"]
    return before + "```yaml\n" + "\n".join(lines) + "\n```\n"


size, extra = divmod(len(units), count)
start = 0
for k in range(count):
    stop = start + size + (k < extra)
    mine = units[start:stop]
    others = "\n".join(["## All units in their order", "", "Several readers share this map. You judge only the units that follow in full below. This list shows what the learner has met before them and what comes later.", ""]
                       + [short(p) + (" **(yours, see below)**" if p in mine else "") for p in units])
    text = head + "\n\n" + others + "\n\n" + "\n".join(mine) + "\n" + form([name(p) for p in mine])
    (out / f"map-{k + 1}.md").write_text(text, encoding="utf-8")
    print(f"map-{k + 1}.md", len(text), [name(p) for p in mine])
    start = stop
if whole:
    text = head + "\n\nOther readers check the stories of the animals and each unit by itself. You judge the map as a whole, so the stories are left out here.\n\n" \
        + "\n\n".join(longer(p) for p in units) + "\n\n" + whole + "\n" + form(["map"])
    (out / "map-whole.md").write_text(text, encoding="utf-8")
    print("map-whole.md", len(text))
