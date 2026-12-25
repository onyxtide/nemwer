"""Writes the biology map from the unit descriptions in units_*.py, in the shape of docs/format.md."""
import json, re, sys, textwrap
from pathlib import Path

OUT = Path(__file__).resolve().parents[3] / "curriculum" / "biology"
UNITS = []


def C(id, title, summary, needs=(), related=(), aliases=(), sources=(), level=None):
    return dict(id=id, title=title, summary=summary, needs=list(needs), related=list(related), aliases=list(aliases), sources=list(sources), level=level)


def L(id, title, goal, *concepts, short=None):
    return dict(id=id, title=title, short=short or title, goal=goal, concepts=concepts)


def unit(id, title, question, summary, level, animal, lessons, checkpoint):
    UNITS.append(dict(id=id, title=title, question=question, summary=summary, level=level, animal=animal, lessons=lessons, checkpoint=checkpoint))


def text(value):
    plain = re.match(r"^[A-Za-z0-9À-ž]", value) and ": " not in value and " #" not in value and not value.endswith(":") \
        and value.lower() not in ("yes", "no", "true", "false", "null", "on", "off") and not re.fullmatch(r"[\d.]+", value)
    return value if plain else json.dumps(value, ensure_ascii=False)


def row(items):
    return "[" + ", ".join(items) + "]"


def write():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.yaml"):
        if old.name != "review.yaml":  # the verdicts of the readers
            old.unlink()
    for u in UNITS:
        a = u["animal"]
        out = ["format: unit/1", f"id: {u['id']}", f"title: {text(u['title'])}", f"question: {text(u['question'])}", f"summary: {text(u['summary'])}", "",
               "animal:", f"  model: {a['model']}", f"  name: {text(a['name'])}", "  story: >-",
               *textwrap.wrap(a["story"], 112, initial_indent="    ", subsequent_indent="    ", break_long_words=False, break_on_hyphens=False),
               f"  source: {a['source']}", f"  where: {text(a['where'])}", f"  link: {a['link']}", "", "concepts:"]
        for lesson in u["lessons"]:
            for c in lesson["concepts"]:
                out += [f"  - id: {c['id']}", f"    title: {text(c['title'])}", f"    summary: {text(c['summary'])}",
                        f"    level: {c['level'] or u['level']}", f"    needs: {row(c['needs'])}"]
                for name in ("related", "aliases", "sources"):
                    if c[name]:
                        out.append(f"    {name}: {row(c[name])}")
                out.append("")
        out.append("lessons:")
        for lesson in u["lessons"]:
            out += [f"  - id: {lesson['id']}", f"    title: {text(lesson['title'])}", f"    short: {text(lesson['short'])}", f"    goal: {text(lesson['goal'])}",
                    f"    teaches: {row([c['id'] for c in lesson['concepts']])}", ""]
        title, goal = u["checkpoint"]
        out += ["checkpoint:", f"  id: {u['id']}-checkpoint", f"  title: {text(title)}", "  short: Checkpoint", f"  goal: {text(goal)}"]
        (OUT / f"{u['id']}.yaml").write_text("\n".join(out) + "\n", encoding="utf-8")
    lines = ["format: map/1", "subject: biology", "complete: true", "units:", *[f"  - {u['id']}" for u in UNITS]]
    (OUT / "map.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    n = sum(len(l["concepts"]) for u in UNITS for l in u["lessons"])
    print(len(UNITS), "units,", n, "concepts,", sum(len(u["lessons"]) for u in UNITS), "lessons,", len(UNITS), "checkpoints")
