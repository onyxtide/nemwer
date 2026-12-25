"""A small made-up repository that passes every check. Tests change one thing and look at what the checks say."""

import copy
import json
import textwrap
from pathlib import Path

import pytest
import yaml

SOURCES = {
    "open-book": {"use": "adapt", "licence": "CC-BY-4.0", "ai_terms": "none-seen", "kind": "textbook"},
    "share-alike-course": {"use": "adapt", "licence": "CC-BY-SA-4.0", "ai_terms": "none-seen", "kind": "course"},
    "nc-course": {"use": "adapt-nc", "licence": "CC-BY-NC-SA-4.0", "ai_terms": "allowed-noncommercial", "kind": "course"},
    "closed-paper": {"use": "cite-only", "licence": "LicenseRef-none-shown", "ai_terms": "not-checked", "kind": "paper"},
    "new-preprint": {"use": "adapt", "licence": "CC-BY-4.0", "ai_terms": "none-seen", "kind": "preprint"},
    "asks-first": {"use": "ask-first", "licence": "CC-BY-NC-SA-4.0", "ai_terms": "ask-first", "kind": "textbook"},
    "unclear-ai": {"use": "adapt", "licence": "CC-BY-4.0", "ai_terms": "unclear", "kind": "textbook"},
}

SUBJECTS = {
    "format": "subjects/1",
    "subjects": [
        {"id": "physics", "title": "Physics", "area": "Maths and physics", "line": "How things move, push and glow."},
        {"id": "biology", "title": "Biology", "area": "Life sciences", "line": "How living things work."},
        {
            "id": "medicine",
            "title": "Medicine",
            "area": "Medicine",
            "line": "How the body works and fails.",
            "expert_review": True,
        },
    ],
}

UNIT = {
    "format": "unit/1",
    "id": "falling",
    "title": "Falling things",
    "question": "Why do things fall together?",
    "summary": "Speed, time and distance for things that fall.",
    "animal": {
        "model": "blue-ibis",
        "name": "Ibis",
        "story": "An ibis folds its wings and falls, and it lands on its feet without counting.",
        "source": "open-book",
        "where": "Chapter 1",
    },
    "concepts": [
        {"id": "speed", "title": "Speed", "summary": "Distance per time.", "level": "foundations", "sources": ["open-book"]},
        {
            "id": "free-fall",
            "title": "Free fall",
            "summary": "Falling with nothing in the way.",
            "level": "foundations",
            "needs": ["speed"],
            "sources": ["open-book"],
        },
    ],
    "lessons": [
        {
            "id": "drop-a-stone",
            "title": "Drop a stone",
            "short": "Drop a stone",
            "goal": "Work out how far a stone falls.",
            "teaches": ["speed", "free-fall"],
        }
    ],
    "checkpoint": {
        "id": "falling-checkpoint",
        "title": "Everything falls",
        "short": "Checkpoint",
        "goal": "Use speed and free fall together.",
    },
}

LESSON = {
    "format": "lesson/1",
    "id": "drop-a-stone",
    "title": "Drop a stone",
    "language": "en",
    "licence": "CC-BY-SA-4.0",
    "written_by": "ai",
    "outcomes": ["Say what free fall is", "Work out how far a stone falls"],
    "terms": [{"id": "free-fall", "term": "free fall", "means": "Falling with nothing in the way."}],
    "steps": [
        {
            "id": "look-down",
            "title": "Look down",
            "text": "Drop a stone from a bridge. This is [free fall](#free-fall).[@fall]",
            "visual": {
                "type": "image",
                "file": "figures/bridge.svg",
                "alt": "A stone falls from a bridge towards the water.",
            },
            "analogy": {
                "picture": "A slide that gets steeper",
                "stands_for": [{"here": "the slope", "means": "the speed"}],
                "stops_working": "A slide ends, and a stone in free fall keeps getting faster.",
            },
        },
        {
            "id": "how-far",
            "title": "How far?",
            "about": "free-fall",
            "text": "The distance grows with the square of the time.[@fall]",
            "exercise": {
                "type": "number",
                "ask": "How far does the stone fall in 2 seconds?",
                "hints": ["What is 2 seconds squared?"],
                "answer": 19.6,
                "unit": "m",
                "tolerance": 0.1,
                "given": {"g": "9.8 m/s^2", "t": "2 s"},
                "check": "g*t^2/2",
                "right": "Half of 9.8 times 4 is 19.6.",
                "wrong": [
                    {"answer": 39.2, "say": "You left out the one half."},
                    {"answer": 9.8, "say": "That fits a time of 1 second and the whole of g, or you forgot the square."},
                ],
                "otherwise": "Square the time first.",
            },
        },
        {
            "id": "which-first",
            "title": "Which lands first?",
            "about": "free-fall",
            "text": "Now drop a big stone and a small one together.[@fall]",
            "exercise": {
                "type": "choice",
                "ask": "Which one lands first without air?",
                "hints": ["On the Moon, a hammer and a feather landed together."],
                "options": [
                    {"text": "Both together", "correct": True, "say": "Yes. Weight makes no difference."},
                    {"text": "The big stone", "say": "It is heavier, but also harder to speed up."},
                    {"text": "The small stone", "say": "Being light gives it no lead."},
                ],
            },
        },
        {
            "id": "in-order",
            "title": "Put it in order",
            "about": "speed",
            "text": "A stone passes three marks on its way down.[@fall]",
            "exercise": {
                "type": "order",
                "ask": "Sort the marks from slowest to fastest.",
                "hints": ["Where has the stone been falling for the longest time?"],
                "items": [
                    "Top mark",
                    {"text": "Middle mark", "say": "The stone has fallen for longer here than at the top."},
                    {"text": "Bottom mark", "say": "The stone gets faster all the way, so the last mark comes last."},
                ],
                "right": "The stone gets faster all the way.",
            },
        },
        {
            "id": "what-changes",
            "title": "What changes?",
            "about": "speed",
            "text": "Take the stone to the Moon, where things fall more slowly.[@fall]",
            "exercise": {
                "type": "predict",
                "ask": "What happens to each of these?",
                "hints": ["Does the stone itself change on the way to the Moon?"],
                "change": "The stone falls on the Moon instead of on Earth.",
                "items": [
                    {"text": "Time to land", "goes": "up", "say": "Slower falling takes longer."},
                    {"text": "Mass of the stone", "goes": "same", "say": "The stone is still the same stone."},
                ],
            },
        },
        {
            "id": "the-rule",
            "title": "The rule",
            "about": "free-fall",
            "text": "Here is the rule as a formula: $d = \\frac{1}{2} g t^2$.[@fall]",
            "exercise": {
                "type": "formula",
                "ask": "Write the distance after $t$ seconds, with $g$ for gravity.",
                "hints": ["The step above shows it with a fraction."],
                "answer": "g*t^2/2",
                "symbols": {
                    "g": {"means": "how fast gravity speeds things up", "from": 1, "to": 20},
                    "t": {"means": "time in seconds", "from": 0, "to": 10},
                },
                "check": "integrate(g*x, x, 0, t)",
                "right": "Speed grows evenly, so distance grows with the square.",
                "wrong": [
                    {"answer": "g*t^2", "say": "The one half is missing."},
                    {"answer": "g*t", "say": "That is the speed, not the distance."},
                ],
                "otherwise": "Try it for one second.",
            },
        },
    ],
    "recap": [
        "Free fall is falling with nothing in the way.[@fall]",
        "Distance grows with the square of the time.[@fall]",
        "Weight makes no difference without air.[@fall]",
    ],
    "cards": [
        {"id": "what-is-it", "concept": "free-fall", "ask": "What is free fall?", "answer": "Falling with nothing in the way.[@fall]"},
        {"id": "how-far-2", "concept": "free-fall", "ask": "How far in 1 second on Earth?", "answer": "About 4.9 metres.[@fall]"},
        {"id": "heavier", "concept": "speed", "ask": "Do heavy stones fall faster?", "answer": "Not without air.[@fall]"},
    ],
    "adapted_from": [{"source": "open-book", "parts": "the rule for free fall", "changes": "New words and new numbers."}],
    "evidence": [
        {
            "id": "fall",
            "source": "open-book",
            "where": "Chapter 2",
            "says": "Without air all things fall alike, and the distance is half g times the time squared.",
        }
    ],
}

FIGURE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 280" font-size="14">
  <title>A bridge</title>
  <g id="bridge"><rect x="20" y="40" width="200" height="20" fill="var(--nw-ink, #0B1730)"/></g>
  <circle id="stone" cx="250" cy="150" r="12" fill="var(--nw-blue, #2F7FD6)" stroke="var(--nw-ink)"/>
  <text x="120" y="30" fill="var(--nw-ink)">Bridge</text>
</svg>
"""


class PlainDumper(yaml.SafeDumper):
    """Writes a part that is used twice in full both times, as a person would."""

    def ignore_aliases(self, data) -> bool:
        return True


def write_yaml(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = yaml.dump(data, Dumper=PlainDumper, sort_keys=False, allow_unicode=True, width=100)
    path.write_text(text, encoding="utf-8")


class SmallRepo:
    """The files of the made-up repository, and a way to change them."""

    def __init__(self, root: Path):
        self.root = root
        self.lesson = copy.deepcopy(LESSON)
        self.unit = copy.deepcopy(UNIT)
        self.subjects = copy.deepcopy(SUBJECTS)
        self.lesson_dir = root / "lessons" / "physics" / "drop-a-stone"
        for name, facts in SOURCES.items():
            self.source(name, **facts)
        self.figure("bridge.svg", FIGURE)
        self.save()

    def source(self, name: str, **facts) -> None:
        record = {
            "id": name,
            "title": name.replace("-", " ").title(),
            "authors": ["A. Writer"],
            "year": 2020,
            "subjects": ["physics"],
            "level": "foundations",
            "link": f"https://example.org/{name}",
            "licence_page": f"https://example.org/{name}",
            "checked_on": "2026-12-22",
            "checked_how": "own-site",
            **facts,
        }
        path = self.root / "sources" / "records" / f"{name}.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in record.items()), encoding="utf-8")

    def figure(self, name: str, svg: str) -> None:
        path = self.lesson_dir / "figures" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(svg, encoding="utf-8")

    def step(self, name: str) -> dict:
        return next(step for step in self.lesson["steps"] if step["id"] == name)

    def exercise(self, name: str) -> dict:
        return self.step(name)["exercise"]

    def save(self) -> None:
        write_yaml(self.root / "curriculum" / "subjects.yaml", self.subjects)
        write_yaml(
            self.root / "curriculum" / "physics" / "map.yaml",
            {"format": "map/1", "subject": "physics", "complete": False, "units": [self.unit["id"]]},
        )
        write_yaml(self.root / "curriculum" / "physics" / f"{self.unit['id']}.yaml", self.unit)
        write_yaml(self.lesson_dir / "lesson.yaml", self.lesson)

    def problems(self, level: str | None = None, rule: str = "") -> list:
        """Everything the checks say about the lesson, leaving out the reviews it still needs, and that nothing in it moves."""
        from nemwer.checks import check_lesson
        from nemwer.repo import Repo

        self.save()
        repo = Repo(self.root)
        found = check_lesson(repo, "physics/drop-a-stone", reviews=False)
        left_out = set() if rule else {"style/nothing-to-move"}
        return [p for p in found if (level is None or p.level == level) and p.rule.startswith(rule) and p.rule not in left_out]

    def rules(self, level: str | None = "error") -> list[str]:
        return [p.rule for p in self.problems(level)]


@pytest.fixture
def small(tmp_path) -> SmallRepo:
    return SmallRepo(tmp_path)


def dedent(source: str) -> str:
    return textwrap.dedent(source).lstrip("\n")
