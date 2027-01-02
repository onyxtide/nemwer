"""Turns lessons into JSON for the app and the website. `docs/app-data.md` describes the result.

The app never reads marks, looks up sources or works out a level: everything is done here.
"""

from __future__ import annotations

import json
import math
import shutil
import struct
from pathlib import Path
from typing import Any

from . import formulas, marking, schema
from .checks import check_lesson, state
from .checks.licence import adapted_sources
from .checks.maps import aliases, concepts, full
from .checks.models import Scene
from .checks.style import level_of
from .repo import Repo
from .text import Text, parse

READING_SPEED = 160  # words per minute: calm, on a phone, with formulas in between
PER_EXERCISE = 0.5  # minutes


class BuildError(Exception):
    """The lessons can't be written there."""


def lesson_json(repo: Repo, ref: str) -> dict:
    """One lesson, complete with its sources."""
    return _Lesson(repo, ref).content()


class _Lesson:
    def __init__(self, repo: Repo, ref: str):
        self.repo = repo
        self.ref = ref
        self.subject = ref.split("/")[0]
        self.lesson: schema.Lesson = repo.lesson(ref).model
        self.unit, self.entry = repo.lesson_on_map(ref) or (None, None)
        self.numbers = self._number_sources()
        self.words = 0
        self.used_files: list[str] = []

    def _number_sources(self) -> dict[str, int]:
        """Sources get numbers in the order in which a learner meets them."""
        home = {item.id: item.source for item in self.lesson.evidence}
        # the word list comes first in the file, but is opened from a step
        texts = sorted(schema.texts(self.lesson), key=lambda found: found.where[0] != "steps")
        met = [cite for found in texts for cite in parse(found.text, gaps=True).cites]
        met += [getattr(step.exercise, "from_", None) for step in self.lesson.steps]
        ordered = [home[cite] for cite in met if cite in home]
        ordered += [source for source, _ in adapted_sources(self.lesson)]
        ordered += [item.source for item in self.lesson.evidence]
        return {source: n for n, source in enumerate(dict.fromkeys(ordered), 1)}

    # --- texts ---

    def blocks(self, source: str, gaps: bool = False, count: bool = True) -> list[dict]:
        text = parse(source, gaps=gaps)
        if count:
            self.words += text.words
        drawn = {(tex, block): formula for (tex, block), formula in _draw(text)}
        home = {item.id: item.source for item in self.lesson.evidence}

        def finish(piece: dict) -> dict:
            if piece["type"] == "maths":
                return _with_formula(piece, drawn[piece["tex"], False])
            if piece["type"] == "cite":
                return {**piece, "source": self.numbers[home[piece["evidence"]]]}
            if "content" in piece:
                return {**piece, "content": [finish(item) for item in piece["content"]]}
            return piece

        out = []
        for block in text.blocks:
            if block["type"] == "formula":
                out.append(_with_formula(block, drawn[block["tex"], True]))
            elif block["type"] == "list":
                out.append({"type": "list", "items": [[finish(piece) for piece in item] for item in block["items"]]})
            else:
                out.append(finish(block))
        return out

    def part(self, part: schema.Part, without: tuple[str, ...] = (), count: bool = False) -> dict:
        """A part of the file with its texts as blocks. Plain texts, such as alt texts, stay as they are."""
        out = {}
        for name, info in type(part).model_fields.items():
            value = getattr(part, name)
            if name in without or value is None or value == []:
                continue
            if name == "mixes_up":
                value = self.concept(value)
            rule = part.TEXTS.get(name)
            out[info.alias or name] = self._value(value, bool(rule and rule.marks), count)
        return out

    def _value(self, value: Any, is_text: bool, count: bool) -> Any:
        if isinstance(value, schema.Picture):
            return self.picture(value, count)
        if isinstance(value, schema.Part):
            return self.part(value, count=count)
        if isinstance(value, list):
            return [self._value(item, is_text, count) for item in value]
        if isinstance(value, dict):
            return {key: self._value(item, is_text, count) for key, item in value.items()}
        if isinstance(value, str) and is_text:
            return self.blocks(value, count=count)
        return value

    def concept(self, name: str) -> str:
        """The full name that a concept has today, such as physics/speed."""
        ref = full(name, self.subject)
        return aliases(concepts(self.repo)).get(ref, ref)

    # --- pictures and exercises ---

    def picture(self, picture: schema.Picture, count: bool = False) -> dict:
        out = self.part(picture, without=("credit", "file"), count=count)
        self.used_files.append(picture.file)
        out["file"] = f"lessons/{self.ref}/{picture.file.removeprefix('figures/')}"
        if picture.credit:
            out["credit"] = {**self.part(picture.credit), "source": self.numbers[picture.credit.source]}
        return out

    def visual(self, visual: Any) -> dict:
        if isinstance(visual, schema.Picture):
            return self.picture(visual)
        out = self.part(visual)
        if isinstance(visual, schema.Model3D):
            file = self.repo.model_files.get(visual.model)
            if file and file.model:
                out.update(model_json(self.repo, file.model))
        return out

    def exercise(self, exercise: Any) -> dict:
        out = self.part(exercise, without=("check", "given", "from_", "text", "values", "goal", "ask"))
        out["ask"] = self.blocks(exercise.ask)
        for name in ("options", "items", "lines"):
            for item in out.get(name, []):
                if isinstance(item, dict):
                    item.pop("check", None)
        match exercise:
            case schema.Number():
                out["tolerance"] = marking.tolerance(exercise)
            case schema.Fill():
                out["text"] = self.blocks(exercise.text, gaps=True)
                out["gaps"] = parse(exercise.text, gaps=True).gaps
                out["tiles"] = marking.tiles(exercise)
            case schema.Order():
                items = [item if isinstance(item, schema.OrderItem) else schema.OrderItem(text=item) for item in exercise.items]
                out["items"] = [self.part(item, without=("value",)) for item in items]
            case schema.Sort():
                # an answer names the items by their text, and the text itself has become blocks
                for made, group in zip(out["groups"], exercise.groups, strict=True):
                    for item, source in zip(made["items"], group.items, strict=True):
                        item["key"] = source.text
            case schema.Explore():
                out["values"] = [{"name": name, "formula": formula} for name, formula in exercise.values.items()]
                out["goal"] = marking.goals(exercise)
        return out

    # --- the whole lesson ---

    def content(self) -> dict:
        lesson = self.lesson
        taught = getattr(self.entry, "teaches", [])
        steps = []
        for step in lesson.steps:
            made: dict[str, Any] = {"id": step.id, "title": step.title, "text": self.blocks(step.text)}
            about = step.about or (taught[0] if step.exercise and len(taught) == 1 else None)
            if about:
                made["about"] = f"{self.subject}/{about}"
            if step.visual:
                made["visual"] = self.visual(step.visual)
            if step.analogy:
                made["analogy"] = self.part(step.analogy, count=True)
            if step.exercise:
                made["exercise"] = self.exercise(step.exercise)
            made["challenge"], made["unsettled"] = step.challenge, step.unsettled
            steps.append(made)
        return {
            "format": "nemwer-lesson/1",
            **self.facts(steps),
            "language": lesson.language,
            "licence": lesson.licence,
            "written_by": lesson.written_by,
            "outcomes": [self.blocks(text, count=False) for text in lesson.outcomes],
            "terms": {term.id: {"term": term.term, "means": self.blocks(term.means, count=False)} for term in lesson.terms},
            "steps": steps,
            "recap": [self.blocks(text) for text in lesson.recap],
            "cards": [
                {
                    "id": card.id,
                    "concept": f"{self.subject}/{card.concept}",
                    "ask": self.blocks(card.ask, count=False),
                    "answer": self.blocks(card.answer, count=False),
                }
                for card in lesson.cards
            ],
            "sources": self.sources(),
            "credit_lines": [item.credit_line for item in lesson.adapted_from if item.credit_line],
        }

    def facts(self, steps: list[dict]) -> dict:
        """What the map says about this lesson."""
        exercises = sum("exercise" in step for step in steps)
        minutes = math.ceil(self.words / READING_SPEED + exercises * PER_EXERCISE)
        facts = {"id": self.ref, "kind": self.lesson.kind, "title": self.lesson.title, "minutes": max(1, minutes)}
        if self.entry:
            facts.update(short=self.entry.short, goal=self.entry.goal, level=level_of(self.unit, self.entry), unit=self.unit.id)
            facts.update(_connections(self.repo, self.subject, self.unit, self.entry))
        return facts

    def sources(self) -> list[dict]:
        adapted = {item.source: item.model_dump(exclude={"source"}, exclude_none=True) for item in self.lesson.adapted_from}
        out = []
        for name, number in self.numbers.items():
            out.append(
                {
                    "number": number,
                    **source_facts(self.repo, name),
                    "adapted": adapted.get(name),
                    "evidence": [
                        {**self.part(item, without=("source",)), "says": self.blocks(item.says, count=False)}
                        for item in self.lesson.evidence
                        if item.source == name
                    ],
                }
            )
        return out


def _draw(text: Text) -> list[tuple[tuple[str, bool], formulas.Drawn]]:
    from .checks.texts import formulas_in

    wanted = formulas_in(text)
    return list(zip(wanted, formulas.render(wanted), strict=True))


def _with_formula(piece: dict, drawn: formulas.Drawn) -> dict:
    return {**piece, "mathml": drawn.mathml, "say": drawn.say}


def _connections(repo: Repo, subject: str, unit: schema.Unit, entry: Any) -> dict:
    """The concepts a lesson teaches, and those that a learner should know before."""
    places = concepts(repo)
    names = aliases(places)
    taught = getattr(entry, "teaches", None) or [concept.id for concept in unit.concepts]
    teaches = [f"{subject}/{name}" for name in taught]
    needs = []
    for concept in unit.concepts:
        if concept.id in taught:
            needs += [names.get(full(other, subject), full(other, subject)) for other in concept.needs]
    return {"teaches": teaches, "needs": [ref for ref in dict.fromkeys(needs) if ref not in teaches]}


def facts_on_map(repo: Repo, subject: str, unit: schema.Unit, entry: Any) -> tuple[str, list[str]]:
    """The level of a lesson, and the names of the concepts it builds on."""
    places = concepts(repo)

    def name(ref: str) -> str:
        home, _, concept = ref.partition("/")
        title = places[ref].concept.title if ref in places else concept.replace("-", " ")
        return f"{title} ({repo.subjects[home].title.lower() if home in repo.subjects else home})"

    return level_of(unit, entry), [name(ref) for ref in _connections(repo, subject, unit, entry)["needs"]]


def model_json(repo: Repo, model: schema.ModelFile) -> dict:
    folder = f"models/{model.id}"
    out = {
        "model": model.id,
        "kind": model.kind,
        "title": model.title,
        "alt": model.alt,
        "file": f"{folder}/model.glb",
        "poster": f"{folder}/poster.webp",
        "parts": model.parts,
        "animations": model.animations,
        "made_by": model.made_by,
        "licence": model.licence,
    }
    if view := _view(repo.model_folder(model.id) / "model.glb"):
        out["view"] = view
    if model.not_to_scale:
        out["not_to_scale"] = model.not_to_scale
    if model.kind == "animal":
        out["polish"] = model.polish
    return out


def _view(file: Path) -> dict | None:
    """The place of the poster's camera. A file that is broken has none, and `nemwer check` says what is wrong with it."""
    try:
        return Scene(file.read_bytes()).view() if file.is_file() else None
    except (ValueError, KeyError, IndexError, TypeError, struct.error):
        return None


def _tools(repo: Repo) -> dict[tuple[str, str], list[dict]]:
    """What other scientists have made for the ideas of each unit, by subject and unit."""
    file = repo.tools_file
    if not file or not file.model:
        return {}
    places = concepts(repo)
    names = aliases(places)
    found: dict[tuple[str, str], list[dict]] = {}
    for tool in file.model.tools:
        credit = {name: getattr(tool, name) for name in ("title", "made_by", "code", "licence")}
        for view in tool.views:
            shows = [ref for ref in (names.get(ref, ref) for ref in view.shows) if ref in places]
            made = {"title": view.title, "link": view.link, "try": view.try_, "shows": shows, "large_screen": view.large_screen, "tool": credit}
            for home in dict.fromkeys((ref.split("/")[0], places[ref].unit.id) for ref in shows):
                found.setdefault(home, []).append(made)
    return found


def _models(repo: Repo) -> dict[str, dict]:
    """The 3D library, by id."""
    found = {}
    for name, file in repo.model_files.items():
        if file.model:
            found[name] = model_json(repo, file.model)
            if (repo.model_folder(name) / "stages.webp").is_file():
                found[name]["stages"] = f"models/{name}/stages.webp"
    return found


def _animal(repo: Repo, animal: schema.Animal) -> dict:
    """The animal of a unit with its story, and the facts to credit where the story comes from."""
    out = {name: getattr(animal, name) for name in ("model", "name", "story", "where", "link") if getattr(animal, name)}
    return {**out, "source": source_facts(repo, animal.source)}


def source_facts(repo: Repo, name: str) -> dict:
    """What the app shows about a source."""
    source = repo.source(name)
    facts = source.model_dump(exclude_none=True) if source else {"id": name}
    kept = ("id", "title", "authors", "et_al", "editors", "edition", "institution", "year", "kind", "journal", "volume")
    kept += ("issue", "pages", "doi", "link", "licence", "checked_on")
    return {key: facts[key] for key in kept if key in facts}


def index_json(repo: Repo, states: dict[str, str]) -> dict:
    """Everything the app shows before a lesson is opened."""
    places = concepts(repo)
    names = aliases(places)

    def today(others: list[str], ref: str) -> list[str]:
        """These concepts by the full names that they have today."""
        found = (full(other, ref.split("/")[0]) for other in others)
        return [names.get(other, other) for other in found]

    tools = _tools(repo)
    subjects = []
    for subject in repo.subjects.values():
        units = []
        for _, unit in repo.unit_models(subject.id):
            lessons = [_card(repo, subject.id, unit, entry, states) for entry in unit.lessons]
            made = {name: getattr(unit, name) for name in ("id", "title", "question", "summary")}
            made.update(animal=_animal(repo, unit.animal), lessons=lessons)
            if unit.checkpoint:
                made["checkpoint"] = _card(repo, subject.id, unit, unit.checkpoint, states)
            if (subject.id, unit.id) in tools:
                made["tools"] = tools[subject.id, unit.id]
            units.append(made)
        subjects.append(
            {"id": subject.id, "title": subject.title, "area": subject.area, "line": subject.line, "units": units}
        )
    return {
        "format": "nemwer-index/1",
        "subjects": subjects,
        "concepts": {
            ref: {
                "title": place.concept.title,
                "summary": place.concept.summary,
                "level": place.concept.level,
                "needs": today(place.concept.needs, ref),
                "related": today(place.concept.related, ref),
                "aliases": [full(other, ref.split("/")[0]) for other in place.concept.aliases],
            }
            for ref, place in places.items()
        },
        "models": _models(repo),
    }


def _card(repo: Repo, subject: str, unit: schema.Unit, entry: Any, states: dict[str, str]) -> dict:
    ref = f"{subject}/{entry.id}"
    out = {"id": ref, "title": entry.title, "short": entry.short, "goal": entry.goal, "level": level_of(unit, entry)}
    out["state"] = states.get(ref, "planned")
    if states.get(ref) not in (None, "draft"):
        out["minutes"] = lesson_json(repo, ref)["minutes"]
    return {**out, **_connections(repo, subject, unit, entry)}


def build(repo: Repo, out: Path, drafts: bool = False) -> list[str]:
    """Writes the folder for the app. Returns the lessons in it: only finished ones, unless `drafts` is set."""
    if out.exists() and any(out.iterdir()) and not _is_ours(out):
        raise BuildError(f"{out} holds other files, and building would delete them. Choose an empty folder.")
    problems = {ref: check_lesson(repo, ref) for ref in repo.lesson_refs}
    states = {ref: state(repo, ref, found) for ref, found in problems.items()}
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    _write(out / "index.json", index_json(repo, states))
    made = []
    for ref in repo.lesson_refs:
        if states[ref] == "ready" or (drafts and states[ref] != "draft"):
            lesson = _Lesson(repo, ref)
            _write(out / "lessons" / f"{ref}.json", {**lesson.content(), "state": states[ref]})
            for name in dict.fromkeys(lesson.used_files):
                target = out / "lessons" / ref / name.removeprefix("figures/")
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(repo.lesson_folder(ref) / name, target)
            made.append(ref)
    for name in repo.model_files:
        for file in ("model.glb", "poster.webp", "stages.webp"):
            source = repo.model_folder(name) / file
            if source.is_file():
                target = out / "models" / name / file
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
    return made


def _is_ours(folder: Path) -> bool:
    """Whether an earlier build made this folder."""
    try:
        return json.loads((folder / "index.json").read_text(encoding="utf-8"))["format"].startswith("nemwer-index/")
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return False


def _write(path: Path, content: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
