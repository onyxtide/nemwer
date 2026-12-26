"""Checks that the maps of all subjects fit together, although many threads write them at once."""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass

from .. import schema
from ..problems import WARNING, Problem
from ..repo import File, Repo, closest
from .texts import check_texts


@dataclass(frozen=True)
class Place:
    """Where a concept is defined."""

    file: File
    unit: schema.Unit
    number: int
    concept: schema.Concept

    @property
    def where(self) -> tuple:
        return ("concepts", self.number)


def concepts(repo: Repo) -> dict[str, Place]:
    """Every concept of every subject, as subject/concept, in the order of the maps."""
    found: dict[str, Place] = {}
    for subject in repo.maps:
        for file, unit in repo.unit_models(subject):
            for n, concept in enumerate(unit.concepts):
                found.setdefault(f"{subject}/{concept.id}", Place(file, unit, n, concept))
    return found


def aliases(places: dict[str, Place]) -> dict[str, str]:
    """Old names of concepts, and the name each one has now."""
    found = {}
    for ref, place in places.items():
        subject = ref.split("/")[0]
        old = (full(alias, subject) for alias in place.concept.aliases)
        found.update({name: ref for name in old if name not in places})
    return found


def full(ref: str, subject: str) -> str:
    """“speed” in a physics file means physics/speed."""
    return ref if "/" in ref else f"{subject}/{ref}"


def check_maps(repo: Repo) -> list[Problem]:
    found = list(repo.subjects_file.problems)
    if repo.subjects_file.model:
        found += check_texts(repo.subjects_file, repo.subjects_file.model, cites_allowed=False)
    for subject, file in repo.maps.items():
        found += file.problems
        found += _check_units(repo, subject, file)
        for unit_file in repo.units.get(subject, {}).values():
            found += unit_file.problems
    places = concepts(repo)
    names = aliases(places)
    for subject in repo.maps:
        found += _check_ids(repo, subject)
        for file, unit in repo.unit_models(subject):
            found += check_texts(file, unit, cites_allowed=False)
            found += _check_unit(repo, file, unit)
        found += _check_needs(repo, subject, places, names)
        found += _check_order(repo, subject, places, names)
    found += _check_old_names(places)
    found += _check_animals(repo)
    found += _check_circles(places, names)
    found += _check_twins(places)
    found += _check_lesson_folders(repo)
    return sorted(found, key=lambda p: (p.path, p.line, p.rule))


def _check_units(repo: Repo, subject: str, file: File) -> Iterator[Problem]:
    """The map lists its units, and each of them has a file."""
    model: schema.SubjectMap | None = file.model
    if model is None:
        return
    if model.subject != subject:
        yield file.problem(("subject",), "map/folder", f"The folder is called “{subject}”, so the subject must be too.")
    if repo.subjects and subject not in repo.subjects:
        message = f"“{subject}” is not in curriculum/subjects.yaml.{closest(subject, repo.subjects)}"
        yield file.problem(("subject",), "map/unknown-subject", message)
    files = repo.units.get(subject, {})
    for n, name in enumerate(model.units):
        if name not in files:
            message = f"There is no file curriculum/{subject}/{name}.yaml.{closest(name, files)}"
            yield file.problem(("units", n), "map/unit-missing", message)
    for name, unit_file in files.items():
        if name not in model.units:
            message = f"Add “{name}” to `units` in curriculum/{subject}/map.yaml, at its place in the course."
            yield unit_file.problem(("id",), "map/unit-not-listed", message)
        if unit_file.model and unit_file.model.id != name:
            yield unit_file.problem(("id",), "map/folder", f"The file is called “{name}.yaml”, so the id must be “{name}”.")
    if model.complete:
        levels = {concept.level for _, unit in repo.unit_models(subject) for concept in unit.concepts}
        missing = [level for level in schema.LEVELS if level not in levels]
        if missing:
            message = f"A complete map goes from the basics to the highest level. No concept is: {', '.join(missing)}."
            yield file.problem(("complete",), "map/levels", message)


def _check_ids(repo: Repo, subject: str) -> Iterator[Problem]:
    """Ids are used once in a subject. Lessons and checkpoints share one set, because both have a folder."""
    seen_concepts: set[str] = set()
    seen_lessons: set[str] = set()
    for file, unit in repo.unit_models(subject):
        for n, concept in enumerate(unit.concepts):
            for name, where in [
                (concept.id, ("concepts", n, "id")),
                *((alias, ("concepts", n, "aliases", i)) for i, alias in enumerate(concept.aliases)),
            ]:
                if name in seen_concepts:
                    yield file.problem(where, "format/same-id", f"“{name}” is already a concept of {subject}.")
                seen_concepts.add(name)
        entries = [(lesson.id, ("lessons", n, "id")) for n, lesson in enumerate(unit.lessons)]
        if unit.checkpoint:
            entries.append((unit.checkpoint.id, ("checkpoint", "id")))
        for name, where in entries:
            if name in seen_lessons:
                yield file.problem(where, "format/same-id", f"“{name}” is already a lesson or checkpoint of {subject}.")
            seen_lessons.add(name)


def _check_old_names(places: dict[str, Place]) -> Iterator[Problem]:
    """A concept that came from another subject keeps its old name there, and nothing else may have that name."""
    first: dict[str, str] = {}
    for ref, place in places.items():
        subject = ref.split("/")[0]
        for i, alias in enumerate(place.concept.aliases):
            name = full(alias, subject)
            other = name if name in places else first.setdefault(name, ref)
            if "/" in alias and other != ref:
                message = f"“{name}” already belongs to {other}, so “{place.concept.id}” can't have it as an old name."
                yield place.file.problem((*place.where, "aliases", i), "format/same-id", message)


def _check_unit(repo: Repo, file: File, unit: schema.Unit) -> Iterator[Problem]:
    """Each concept of a unit is taught by one lesson, and names sources that exist."""
    taught: dict[str, str] = {}
    known = [concept.id for concept in unit.concepts]
    for n, lesson in enumerate(unit.lessons):
        for i, name in enumerate(lesson.teaches):
            where = ("lessons", n, "teaches", i)
            if name not in known:
                message = f"This unit has no concept “{name}”.{closest(name, known)}"
                yield file.problem(where, "map/unknown-concept", message)
            elif name in taught:
                message = f"“{name}” is already taught in “{taught[name]}”. A lesson can use it, but only one teaches it."
                yield file.problem(where, "map/taught-by-two", message)
            taught.setdefault(name, lesson.id)
    for n, concept in enumerate(unit.concepts):
        if concept.id not in taught:
            message = f"No lesson teaches “{concept.id}”. Add it to `teaches` of one lesson in this unit."
            yield file.problem(("concepts", n), "map/not-taught", message)
        if not concept.sources:
            yield file.problem(
                ("concepts", n, "sources"),
                "map/no-source",
                f"“{concept.id}” names no source yet. Add a source from the catalogue before writing lessons.",
                WARNING,
            )
        for i, source in enumerate(concept.sources):
            if source not in repo.source_files:
                message = f"There is no record sources/records/{source}.yaml.{closest(source, repo.source_files)}"
                yield file.problem(("concepts", n, "sources", i), "source/unknown", message)


def _check_animals(repo: Repo) -> Iterator[Problem]:
    """Each unit has an animal of its own with a true story. The model can come later, from somebody else."""
    first: dict[str, str] = {}
    for subject in repo.maps:
        for file, unit in repo.unit_models(subject):
            animal = unit.animal
            other = first.setdefault(animal.model, f"“{unit.title}” in {subject}")
            if other != f"“{unit.title}” in {subject}":
                message = f"“{animal.model}” is already the animal of {other}. Choose another one, because learners collect them."
                yield file.problem(("animal", "model"), "map/same-animal", message)
            if animal.source not in repo.source_files:
                message = f"There is no record sources/records/{animal.source}.yaml.{closest(animal.source, repo.source_files)}"
                yield file.problem(("animal", "source"), "source/unknown", message)
            known = repo.model_files.get(animal.model)
            if known is None:
                if meant := closest(animal.model, repo.model_files):
                    message = f"The library has no model “{animal.model}”.{meant} If not, all is well: it can be made later."
                    yield file.problem(("animal", "model"), "map/unknown-animal", message, WARNING)
            elif known.model and known.model.kind != "animal":
                message = f"“{animal.model}” is a model of the kind “{known.model.kind}”, which can't be polished. Choose one of the kind “animal”, or an id that is free."
                yield file.problem(("animal", "model"), "map/not-an-animal", message)
            elif known.model and len(unit.concepts) > len(known.model.polish) > 0:
                message = f"This unit has {len(unit.concepts)} concepts, but “{animal.model}” has only {len(known.model.polish)} parts to polish. Split the unit."
                yield file.problem(("concepts",), "map/animal-parts", message)


def _check_needs(repo: Repo, subject: str, places: dict[str, Place], names: dict[str, str]) -> Iterator[Problem]:
    """What a concept needs exists somewhere and is not harder than the concept itself."""
    for ref, place in places.items():
        if ref.split("/")[0] != subject:
            continue
        for name in ("needs", "related"):
            for i, other in enumerate(getattr(place.concept, name)):
                where = (*place.where, name, i)
                target = full(other, subject)
                target = names.get(target, target)
                if target in places:
                    if name == "needs":
                        yield from _check_level(place, places[target].concept, where)
                else:
                    yield missing(repo, subject, place.file, where, target, places)


def _check_level(place: Place, needed: schema.Concept, where: tuple) -> Iterator[Problem]:
    if schema.LEVELS.index(needed.level) > schema.LEVELS.index(place.concept.level):
        message = f"“{place.concept.id}” is {place.concept.level} but needs “{needed.id}”, which is {needed.level}. Raise one or lower the other."
        yield place.file.problem(where, "map/level", message)


def missing(repo: Repo, subject: str, file: File, where: tuple, target: str, places: dict[str, Place]) -> Problem:
    """What to say in a file of this subject when no map has the concept yet."""
    home, _, concept = target.partition("/")
    there = [ref.split("/")[1] for ref in places if ref.startswith(f"{home}/")]
    if home not in repo.subjects:
        return file.problem(where, "map/unknown-subject", f"“{home}” is not a subject of Nemwer.{closest(home, repo.subjects)}")
    if home != subject and (home not in repo.maps or not repo.maps[home].model or not repo.maps[home].model.complete):
        message = f"The map of {home} has no “{concept}” yet.{closest(concept, there)} This is fine until that map is complete."
        return file.problem(where, "map/waiting", message, WARNING)
    return file.problem(where, "map/unknown-concept", f"The map of {home} has no concept “{concept}”.{closest(concept, there)}")


def _check_order(repo: Repo, subject: str, places: dict[str, Place], names: dict[str, str]) -> Iterator[Problem]:
    """The lessons stand in an order in which each one builds on earlier ones."""
    turn: dict[str, int] = {}
    count = 0
    for _, unit in repo.unit_models(subject):
        for lesson in unit.lessons:
            count += 1
            for name in lesson.teaches:
                turn.setdefault(f"{subject}/{name}", count)
    for ref, place in places.items():
        if ref not in turn or ref.split("/")[0] != subject:
            continue
        for i, other in enumerate(place.concept.needs):
            target = names.get(full(other, subject), full(other, subject))
            if turn.get(target, 0) > turn[ref] and not _reaches(target, ref, places, names):
                message = f"“{place.concept.id}” needs “{other}”, which is taught later. Move one of the lessons."
                yield place.file.problem((*place.where, "needs", i), "map/order", message)


def _needs(ref: str, places: dict[str, Place], names: dict[str, str]) -> list[str]:
    subject = ref.split("/")[0]
    found = (names.get(full(other, subject), full(other, subject)) for other in places[ref].concept.needs)
    return [target for target in found if target in places]


def _reaches(start: str, end: str, places: dict[str, Place], names: dict[str, str]) -> bool:
    waiting, seen = [start], set()
    while waiting:
        ref = waiting.pop()
        if ref == end:
            return True
        if ref not in seen:
            seen.add(ref)
            waiting += _needs(ref, places, names)
    return False


def _check_circles(places: dict[str, Place], names: dict[str, str]) -> Iterator[Problem]:
    """No concept needs itself, not even by a long way round. Each circle is reported once."""
    state: dict[str, str] = {}
    for start in places:
        if start in state:
            continue
        # a walk without recursion, because a chain of needs can be long
        path = [start]
        turns = [iter(_needs(start, places, names))]
        state[start] = "open"
        while path:
            step = next(turns[-1], None)
            if step is None:
                state[path.pop()] = "done"
                turns.pop()
            elif step not in state:
                state[step] = "open"
                path.append(step)
                turns.append(iter(_needs(step, places, names)))
            elif state[step] == "open":
                circle = [*path[path.index(step) :], step]
                shown = ", ".join(f"{a} needs {b}" for a, b in zip(circle, circle[1:], strict=False))
                place = places[step]
                yield place.file.problem((*place.where, "needs"), "map/circle", f"These concepts need each other: {shown}.")


def _check_twins(places: dict[str, Place]) -> Iterator[Problem]:
    """The same concept in two subjects is taught once and linked from the other."""
    first: dict[str, str] = {}
    for ref, place in places.items():
        key = re.sub(r"[\W_]+", " ", place.concept.title).strip().casefold()
        other = first.setdefault(key, ref)
        if other != ref:
            message = f"“{place.concept.title}” is also taught as {other}. Teach it once, and point to it with `needs` or `related`."
            yield place.file.problem((*place.where, "title"), "map/taught-twice", message, WARNING)


def _check_lesson_folders(repo: Repo) -> Iterator[Problem]:
    for ref in repo.lesson_refs:
        subject = ref.split("/")[0]
        if any(file.model is None for file in repo.units.get(subject, {}).values()):
            continue  # the lesson may be listed in a unit that can't be read yet
        if repo.lesson_on_map(ref) is None:
            message = f"No unit of {subject} lists this lesson. Add it to `lessons` in curriculum/{subject}/."
            yield Problem(f"lessons/{ref}/lesson.yaml", 1, "lesson/not-on-map", message)
