"""Drawings that work in light and dark mode, on a small phone and for somebody who can't see them."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from collections.abc import Iterator
from pathlib import Path

from .. import schema
from ..problems import Problem
from ..repo import File, Repo, closest

# The colour roles of the design thread, with their value in light mode.
ROLES = {
    "ink": "#0B1730",
    "ink-soft": "#4A5872",
    "line": "#C3D0E0",
    "ground": "#FFFFFF",
    "wash": "#E3EEFA",
    "blue": "#2F7FD6",
    "gold": "#E0A02C",
    "white": "#FFFFFF",
    "on-gold": "#0B1730",
    "ember": "#C2452D",
    "leaf": "#0F8A73",
    "violet": "#7656C9",
}
DARK = {
    "ink": "#F3EBDD",
    "ink-soft": "#A9B6CC",
    "line": "#2F4470",
    "ground": "#0B1730",
    "wash": "#14264A",
    "blue": "#4F9AE8",
    "gold": "#E9B44C",
    "white": "#F7F3EA",
    "on-gold": "#0B1730",
    "ember": "#E0664C",
    "leaf": "#2BA58C",
    "violet": "#9C80E6",
}
VIEW_BOX = "0 0 350 280"
SMALLEST_TEXT = 13
MOST_LABELS = 6
SVG_LIMIT = 60_000
PHOTO_LIMIT = 300_000

_PLACE = re.compile(r"figures/[a-z0-9]+(-[a-z0-9]+)*\.(svg|webp|png|jpg)")
_COLOUR_FIELDS = ("fill", "stroke", "stop-color", "flood-color", "lighting-color", "color")
_NO_COLOUR = ("none", "transparent", "inherit", "currentColor")
_ROLE = re.compile(r"var\(--nw-([a-z-]+)(?:,\s*(#[0-9A-Fa-f]{6}))?\)")
_UNSAFE_TAGS = ("script", "foreignObject", "style", "iframe", "image", "a", "animate", "animateMotion", "animateTransform", "set")


def pictures(steps: list[schema.Step]) -> Iterator[tuple[schema.Picture, tuple]]:
    """Every picture that these steps show, with its place in the file."""
    for n, step in enumerate(steps):
        where = ("steps", n)
        if isinstance(step.visual, schema.Image):
            yield step.visual, (*where, "visual")
        exercise = step.exercise
        if isinstance(exercise, schema.Label | schema.Spot) and exercise.figure:
            yield exercise.figure, (*where, "exercise", "figure")
        if isinstance(exercise, schema.Choice):
            for i, option in enumerate(exercise.options):
                if option.picture:
                    yield option.picture, (*where, "exercise", "options", i, "picture")


def check_figures(repo: Repo, file: File, lesson: schema.Lesson, folder: Path) -> Iterator[Problem]:
    used = set()
    parts: dict[str, Drawing] = {}
    for picture, where in pictures(lesson.steps):
        at = (*where, "file")
        if not _PLACE.fullmatch(picture.file):
            message = f"“{picture.file}” must be in the folder of the lesson, such as figures/cell.svg, with a lower case name."
            yield file.problem(at, "figure/place", message)
            continue
        used.add(picture.file)
        path = folder / picture.file
        if not path.is_file():
            there = [f"figures/{p.name}" for p in (folder / "figures").glob("*")]
            yield file.problem(at, "figure/missing", f"There is no file {picture.file}.{closest(picture.file, there)}")
            continue
        limit = SVG_LIMIT if path.suffix == ".svg" else PHOTO_LIMIT
        if path.stat().st_size > limit:
            message = f"{picture.file} has {path.stat().st_size // 1000} kB. The limit is {limit // 1000} kB."
            yield file.problem(at, "figure/heavy", message)
        elif path.suffix == ".svg" and picture.file not in parts:
            drawing = parts[picture.file] = Drawing(path)
            shown = path.relative_to(repo.root).as_posix()
            for rule, message in drawing.problems:
                yield Problem(shown, 1, rule, message)

    for path in sorted((folder / "figures").glob("*")):
        name = f"figures/{path.name}"
        if name not in used:
            shown = path.relative_to(repo.root).as_posix()
            yield Problem(shown, 1, "figure/unused", "No step shows this file. Use it or delete it.")

    for n, step in enumerate(lesson.steps):
        exercise = step.exercise
        if isinstance(exercise, schema.Label | schema.Spot) and exercise.figure:
            drawing = parts.get(exercise.figure.file)
            if drawing:
                yield from _check_places(file, exercise, drawing, ("steps", n, "exercise", "places"))
            elif exercise.figure.file in used and not exercise.figure.file.endswith(".svg"):
                message = "Places can only be marked in a drawing (SVG), where each part has an id."
                yield file.problem(("steps", n, "exercise", "figure"), "figure/no-such-part", message)


def _check_places(file: File, exercise, drawing: Drawing, where: tuple) -> Iterator[Problem]:
    printed = {label.casefold() for label in drawing.labels}
    for i, place in enumerate(exercise.places):
        if place.part not in drawing.ids:
            message = f"The drawing has no part with the id “{place.part}”.{closest(place.part, drawing.ids)}"
            yield file.problem((*where, i, "part"), "figure/no-such-part", message)
        if isinstance(place, schema.LabelPlace) and place.name.casefold() in printed:
            message = f"“{place.name}” is already printed in the drawing. Use a copy without that label."
            yield file.problem((*where, i, "name"), "answer/given-away", message)


class Drawing:
    """An SVG file, its parts and what is wrong with it."""

    def __init__(self, path: Path):
        self.ids: list[str] = []
        self.labels: list[str] = []
        self.problems: list[tuple[str, str]] = []
        try:
            root = ET.fromstring(path.read_text(encoding="utf-8"))
        except (ET.ParseError, UnicodeDecodeError) as error:
            self._report("figure/broken", f"The file is not a valid SVG: {error}.")
            return
        if _tag(root) != "svg" or root.get("viewBox") != VIEW_BOX:
            self._report("figure/size", f'Draw at 350 × 280, with viewBox="{VIEW_BOX}" on the svg element.')
        self._walk(root, 16.0)
        if len(self.labels) > MOST_LABELS:
            self._report("figure/labels", f"The drawing has {len(self.labels)} labels. Six is the most that fits on a phone.")

    def _report(self, rule: str, message: str) -> None:
        if (rule, message) not in self.problems:
            self.problems.append((rule, message))

    def _walk(self, element: ET.Element, size: float) -> None:
        tag = _tag(element)
        if tag in _UNSAFE_TAGS:
            why = "Movement belongs in a 3D model or an explore exercise." if tag.startswith("anim") or tag == "set" else "Draw with shapes and text only."
            self._report("figure/unsafe", f"<{tag}> is not allowed. {why}")
            return
        style = dict(re.findall(r"([\w-]+)\s*:\s*([^;]+)", element.get("style", "")))
        for name, value in [*element.attrib.items(), *style.items()]:
            plain = name.rsplit("}", 1)[-1]
            if plain.lower().startswith("on"):
                self._report("figure/unsafe", f"“{plain}” runs code, which is not allowed.")
            elif plain == "href" and not value.startswith("#"):
                self._report("figure/unsafe", "A drawing can't load anything from outside.")
            elif plain in _COLOUR_FIELDS:
                self._colour(value.strip())
        size = _pixels(style.get("font-size") or element.get("font-size"), size)
        if tag in ("text", "tspan") and (element.text or "").strip() and size < SMALLEST_TEXT:
            self._report("figure/small-text", f"“{element.text.strip()}” has {size:g} px. Labels need at least {SMALLEST_TEXT} px.")
        if tag == "text":
            label = " ".join("".join(element.itertext()).split())
            if label:
                self.labels.append(label)
        name = element.get("id")
        if name:
            if name in self.ids:
                self._report("figure/same-id", f"Two parts have the id “{name}”.")
            self.ids.append(name)
        for child in element:
            self._walk(child, size)

    def _colour(self, value: str) -> None:
        if value in _NO_COLOUR or re.fullmatch(r"url\(#[\w-]+\)", value):
            return
        role = _ROLE.fullmatch(value)
        if not role:
            message = f"“{value}” stays the same in dark mode. Use a colour role, such as var(--nw-blue, {ROLES['blue']})."
            self._report("figure/colour", message)
        elif role[1] not in ROLES:
            self._report("figure/colour", f"There is no colour role --nw-{role[1]}. The roles are {', '.join(ROLES)}.")
        elif role[2] and role[2].upper() != ROLES[role[1]]:
            self._report("figure/colour", f"The value after --nw-{role[1]} must be {ROLES[role[1]]}, its colour in light mode.")


def _tag(element: ET.Element) -> str:
    return element.tag.rsplit("}", 1)[-1] if isinstance(element.tag, str) else ""


def _pixels(value: str | None, inherited: float) -> float:
    if not value:
        return inherited
    found = re.match(r"([\d.]+)(px|em|%)?$", value.strip())
    if not found:
        return inherited
    number = float(found[1])
    return number * inherited if found[2] == "em" else number * inherited / 100 if found[2] == "%" else number
