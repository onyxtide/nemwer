"""Loads the files of the repository and turns slips in their shape into plain messages."""

from __future__ import annotations

import difflib
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import Any, get_args

from pydantic import BaseModel, ValidationError

from . import schema
from .problems import Problem
from .yamlfile import Document, read_file


# the files next to the units of a subject
NO_UNIT = ("map.yaml", "review.yaml")


@dataclass
class File:
    """A file after reading: its shape is right when `model` is set."""

    doc: Document
    model: Any = None
    problems: list[Problem] = field(default_factory=list)

    @property
    def path(self) -> str:
        return self.doc.path

    def problem(self, where: tuple, rule: str, message: str, level: str = "error") -> Problem:
        return Problem(self.path, self.doc.line(where), rule, message, level)


def load(path: Path, root: Path, model: type[BaseModel]) -> File:
    shown = path.relative_to(root).as_posix()
    doc = read_file(path, shown)
    file = File(doc, None, list(doc.problems))
    if doc.data is None:
        if not file.problems:
            file.problems.append(Problem(shown, 1, "format/empty", "The file is empty."))
        return file
    try:
        file.model = model.model_validate(doc.data)
    except ValidationError as error:
        file.problems.extend(_in_plain_words(doc, error))
    return file


class Repo:
    def __init__(self, root: Path):
        self.root = Path(root).resolve()

    # --- the maps ---

    @cached_property
    def subjects_file(self) -> File:
        return load(self.root / "curriculum" / "subjects.yaml", self.root, schema.Subjects)

    @cached_property
    def subjects(self) -> dict[str, schema.Subject]:
        model = self.subjects_file.model
        return {subject.id: subject for subject in model.subjects} if model else {}

    @cached_property
    def maps(self) -> dict[str, File]:
        """The map file of each subject that has one."""
        found = sorted((self.root / "curriculum").glob("*/map.yaml"))
        return {path.parent.name: load(path, self.root, schema.SubjectMap) for path in found}

    @cached_property
    def units(self) -> dict[str, dict[str, File]]:
        """The unit files of each subject, by file name."""
        result: dict[str, dict[str, File]] = {}
        for path in sorted((self.root / "curriculum").glob("*/*.yaml")):
            if path.name not in NO_UNIT:
                units = result.setdefault(path.parent.name, {})
                units[path.stem] = load(path, self.root, schema.Unit)
        return result

    @cached_property
    def tools_file(self) -> File | None:
        """The tools of other scientists that our chapters lead to."""
        path = self.root / "curriculum" / "tools.yaml"
        return load(path, self.root, schema.Tools) if path.exists() else None

    def map_review(self, subject: str) -> File | None:
        path = self.root / "curriculum" / subject / "review.yaml"
        return load(path, self.root, schema.MapReview) if path.exists() else None

    def unit_models(self, subject: str) -> list[tuple[File, schema.Unit]]:
        """The readable units of a subject, in the order of its map."""
        files = self.units.get(subject, {})
        listed = self.maps[subject].model.units if subject in self.maps and self.maps[subject].model else []
        order = [name for name in listed if name in files] + [name for name in files if name not in listed]
        return [(files[name], files[name].model) for name in order if files[name].model]

    def lesson_on_map(self, ref: str) -> tuple[schema.Unit, schema.MapLesson | schema.Checkpoint] | None:
        subject, _, lesson = ref.partition("/")
        for _, unit in self.unit_models(subject):
            for entry in [*unit.lessons, *([unit.checkpoint] if unit.checkpoint else [])]:
                if entry.id == lesson:
                    return unit, entry
        return None

    # --- sources and 3D models ---

    @cached_property
    def source_files(self) -> dict[str, File]:
        folder = self.root / "sources" / "records"
        return {path.stem: load(path, self.root, schema.Source) for path in sorted(folder.glob("*.yaml"))}

    def source(self, name: str) -> schema.Source | None:
        file = self.source_files.get(name)
        return file.model if file else None

    @cached_property
    def model_files(self) -> dict[str, File]:
        found = sorted((self.root / "assets" / "models").glob("*/model.yaml"))
        return {path.parent.name: load(path, self.root, schema.ModelFile) for path in found}

    def model_folder(self, name: str) -> Path:
        return self.root / "assets" / "models" / name

    # --- lessons ---

    @cached_property
    def lesson_refs(self) -> list[str]:
        found = sorted((self.root / "lessons").glob("*/*/lesson.yaml"))
        return [f"{path.parent.parent.name}/{path.parent.name}" for path in found]

    def lesson_folder(self, ref: str) -> Path:
        return self.root / "lessons" / ref

    def lesson(self, ref: str) -> File:
        if ref not in self._lessons:
            self._lessons[ref] = load(self.lesson_folder(ref) / "lesson.yaml", self.root, schema.Lesson)
        return self._lessons[ref]

    def review(self, ref: str) -> File | None:
        path = self.lesson_folder(ref) / "review.yaml"
        return load(path, self.root, schema.Review) if path.exists() else None

    @cached_property
    def _lessons(self) -> dict[str, File]:
        return {}


# --- messages -------------------------------------------------------------------------------------


def _all_fields() -> set[str]:
    names = set()
    for item in vars(schema).values():
        if isinstance(item, type) and issubclass(item, schema.Part):
            names.update(info.alias or name for name, info in item.model_fields.items())
    return names


_FIELDS = _all_fields()
EXERCISE_TYPES = [get_args(kind.model_fields["type"].annotation)[0] for kind in get_args(get_args(schema.AnyExercise)[0])]
VISUAL_TYPES = [get_args(kind.model_fields["type"].annotation)[0] for kind in get_args(get_args(schema.Visual)[0])]


def closest(word: str, words) -> str:
    """ “Did you mean …?” or nothing."""
    found = difflib.get_close_matches(str(word), [str(w) for w in words], n=1, cutoff=0.6)
    return f" Did you mean “{found[0]}”?" if found else ""


def _in_plain_words(doc: Document, error: ValidationError) -> list[Problem]:
    found: list[Problem] = []
    seen = set()
    for item in error.errors():
        where = _where(doc.data, item["loc"])
        rule, message = _message(item, where, doc.data)
        line = doc.line(where)
        # an item that can be text or a small table fails twice; one message is enough
        if (where, rule) not in seen:
            seen.add((where, rule))
            found.append(Problem(doc.path, line, rule, message))
    return found


def _where(data: Any, loc: tuple) -> tuple:
    """Drops the names that Pydantic adds for the kind of a part, so the way matches the file."""
    way: list = []
    for i, step in enumerate(loc):
        if isinstance(data, dict) and step in data:
            data = data[step]
            way.append(step)
        elif isinstance(data, list) and isinstance(step, int) and step < len(data):
            data = data[step]
            way.append(step)
        elif i == len(loc) - 1 and isinstance(data, dict):
            way.append(step)
    return tuple(way)


def _message(item: dict, where: tuple, data: Any) -> tuple[str, str]:
    kind = item["type"]
    name = next((step for step in reversed(where) if isinstance(step, str)), "this")
    limits = item.get("ctx", {})
    if kind == "missing":
        return "format/missing", f"“{name}” is missing."
    if kind == "extra_forbidden":
        return "format/unknown-field", f"“{name}” is not a field here.{closest(name, _FIELDS - {name})}"
    if kind in ("union_tag_invalid", "union_tag_not_found"):
        kinds = EXERCISE_TYPES if name == "exercise" or "exercise" in where[-2:] else VISUAL_TYPES
        return "format/type", f"“type” must be one of: {', '.join(kinds)}."
    if kind == "string_type":
        if item["input"] is None:
            return "format/empty", f"“{name}” is empty."
        return "format/text", f"“{name}” must be text. Put it in quotes if it looks like a number."
    if kind == "string_pattern_mismatch":
        if name in ("checked_on", "on"):
            return "format/value", f"“{name}” must be a date such as 2026-12-31."
        if name == "tolerance":
            return "format/value", "“tolerance” is a number in the unit of the answer, or a share such as 2%."
        if name in ("controls", "given", "values", "symbols", "solution") or (name == "id" and "controls" in where):
            return "format/id", "A name in a formula starts with a letter and has only letters, digits and _."
        if name in ("link", "code"):
            return "format/value", f"“{name}” must be a web address."
        if name == "language":
            return "format/value", "“language” is a short code such as en."
        return "format/id", f"“{item['input']}” can't be an id. Use lower case letters, digits and hyphens, such as the-cat-in-the-box."
    if kind == "too_short":
        return "format/too-few", f"“{name}” needs at least {limits['min_length']}, and has {limits['actual_length']}."
    if kind == "too_long":
        return "format/too-many", f"“{name}” can hold at most {limits['max_length']}, and has {limits['actual_length']}."
    if kind == "string_too_short":
        return "format/empty", f"“{name}” is empty."
    if kind == "string_too_long":
        return "format/long", f"“{name}” can have at most {limits['max_length']} characters, and has {len(item['input'])}."
    if kind == "literal_error":
        return "format/value", f"“{name}” must be {limits['expected']}, not “{item['input']}”."
    if kind in ("list_type", "dict_type", "model_type", "model_attributes_type"):
        shape = "a list, with a dash in front of each item" if kind == "list_type" else "a group of fields"
        return "format/shape", f"“{name}” must be {shape}."
    if kind in ("float_type", "int_type"):
        return "format/value", f"“{name}” must be a number."
    if kind == "bool_type":
        return "format/value", f"“{name}” must be true or false."
    return "format/value", f"“{name}”: {item['msg']}."
