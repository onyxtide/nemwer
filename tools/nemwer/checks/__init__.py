"""Everything a lesson and a map must pass."""

from __future__ import annotations

from collections.abc import Iterator

from .. import schema
from ..problems import ERROR, FLAG, TODO, Problem
from ..repo import File, Repo, closest
from .answers import check_answers, check_plot
from .figures import check_figures
from .licence import check_licence
from .maps import aliases, check_maps, concepts, full, missing
from .models import check_model_use, check_models
from .safety import check_safety
from .style import check_style, level_of
from .texts import check_citations, check_formulas, check_terms, check_texts
from .tools import check_tools

__all__ = ["check_lesson", "check_maps", "check_models", "check_records", "check_tools", "state"]


def check_lesson(repo: Repo, ref: str, reviews: bool = True) -> list[Problem]:
    """All problems of a lesson, such as physics/drop-a-stone, in the order of the file."""
    from ..reviews import check_reviews, cleared  # reviews use the checks too

    file = repo.lesson(ref)
    found = list(file.problems)
    if file.model:
        found += _check_model(repo, ref, file, file.model, cleared(repo, ref) if reviews else set())
        if reviews:
            found += check_reviews(repo, ref, file, file.model)
    return sorted(set(found), key=lambda p: (p.path, p.line, p.rule, p.message))


def check_records(repo: Repo) -> list[Problem]:
    """The records of sources can be read. What they say is checked against the registries by `online`."""
    found: list[Problem] = []
    for name, file in repo.source_files.items():
        found += file.problems
        if file.model and file.model.id != name:
            message = f"The file is called “{name}.yaml”, so the id must be “{name}”."
            found.append(file.problem(("id",), "source/file-name", message))
    return found


def state(repo: Repo, ref: str, problems: list[Problem] | None = None) -> str:
    """How far a lesson has come: draft, checked, reviewed or ready."""
    problems = check_lesson(repo, ref) if problems is None else problems
    if any(problem.level in (ERROR, FLAG) for problem in problems):
        return "draft"
    waiting = {problem.rule for problem in problems if problem.level == TODO}
    if waiting - {"review/expert"}:
        return "checked"
    return "reviewed" if waiting else "ready"


def _check_model(repo: Repo, ref: str, file: File, lesson: schema.Lesson, cleared: set) -> Iterator[Problem]:
    subject = ref.split("/")[0]
    on_map = repo.lesson_on_map(ref)
    unit, entry = on_map or (None, None)
    yield from _check_place(repo, ref, file, lesson, unit, entry)
    yield from _check_ids(file, lesson)
    yield from check_texts(file, lesson)
    yield from check_formulas(file, lesson)
    yield from check_citations(repo, file, lesson)
    yield from check_terms(file, lesson)
    yield from check_licence(repo, file, lesson)
    for n, step in enumerate(lesson.steps):
        yield from check_answers(file, step, ("steps", n))
        if isinstance(step.visual, schema.Graph):
            yield from check_plot(file, step.visual, ("steps", n, "visual"))
    yield from check_figures(repo, file, lesson, repo.lesson_folder(ref))
    yield from check_model_use(repo, file, lesson)
    yield from check_safety(file, lesson, subject, cleared)
    yield from check_style(file, lesson, level_of(unit, entry))


def _check_place(repo: Repo, ref: str, file: File, lesson: schema.Lesson, unit, entry) -> Iterator[Problem]:
    """The folder, the map and the lesson say the same."""
    subject, _, folder = ref.partition("/")
    if lesson.id != folder:
        yield file.problem(("id",), "lesson/folder", f"The folder is called “{folder}”, so the id must be too.")
    if entry is None:
        message = f"No unit of {subject} lists “{folder}”. Add it to `lessons` in curriculum/{subject}/."
        yield file.problem(("id",), "lesson/not-on-map", message)
        return
    if lesson.title != entry.title:
        yield file.problem(("title",), "lesson/title", f"The map calls this lesson “{entry.title}”. Use the same title in both.")
    is_checkpoint = isinstance(entry, schema.Checkpoint)
    if is_checkpoint != (lesson.kind == "checkpoint"):
        kind = "checkpoint" if is_checkpoint else "lesson"
        yield file.problem(("kind",), "lesson/kind", f"The map lists this as a {kind}, so write `kind: {kind}`.")
        return
    known = [concept.id for concept in unit.concepts] if is_checkpoint else entry.teaches
    for n, card in enumerate(lesson.cards):
        if card.concept not in known:
            message = f"This {lesson.kind} doesn't teach “{card.concept}”. It teaches: {', '.join(known)}."
            yield file.problem(("cards", n, "concept"), "lesson/concept", message)
    for n, step in enumerate(lesson.steps):
        if step.about and step.about not in known:
            message = f"This {lesson.kind} isn't about “{step.about}”.{closest(step.about, known)}"
            yield file.problem(("steps", n, "about"), "lesson/concept", message)
    if len(known) > 1:
        yield from _check_coverage(file, lesson, known)
    yield from _check_mix_ups(repo, subject, file, lesson, known)


def _check_coverage(file: File, lesson: schema.Lesson, known: list[str]) -> Iterator[Problem]:
    """Each concept is practised, and the app knows which one an answer belongs to."""
    for n, step in enumerate(lesson.steps):
        if step.exercise and not step.about:
            message = f"Say which concept this exercise is `about`: {', '.join(known)}."
            yield file.problem(("steps", n), "lesson/about", message)
    asked = {step.about for step in lesson.steps if step.exercise and not step.challenge}
    left = [concept for concept in known if concept not in asked]
    if left and all(step.about for step in lesson.steps if step.exercise):
        besides = " besides the challenge" if any(step.challenge for step in lesson.steps) else ""
        yield file.problem(("steps",), "lesson/not-covered", f"No exercise{besides} is about: {', '.join(left)}.")


def _check_mix_ups(repo: Repo, subject: str, file: File, lesson: schema.Lesson, known: list[str]) -> Iterator[Problem]:
    """A wrong answer can belong to another concept, which some map knows."""
    found = [
        (step.about or known[0], ("steps", n, "exercise", *where), part)
        for n, step in enumerate(lesson.steps)
        if step.exercise
        for where, part in schema.parts(step.exercise)
        if getattr(part, "mixes_up", None)
    ]
    if not found:
        return
    places = concepts(repo)
    names = aliases(places)
    for own, where, part in found:
        target = full(part.mixes_up, subject)
        target = names.get(target, target)
        here = (*where, "mixes_up")
        if getattr(part, "correct", False):
            yield file.problem(here, "lesson/mixes-up", "This answer is right, so it doesn't mix anything up.")
        elif target == full(own, subject):
            message = f"The exercise practises “{own}” itself. Name the other concept, the one that this answer really belongs to."
            yield file.problem(here, "lesson/mixes-up", message)
        elif target not in places:
            yield missing(repo, subject, file, here, target, places)


def _check_ids(file: File, lesson: schema.Lesson) -> Iterator[Problem]:
    for name in ("steps", "terms", "cards", "evidence"):
        seen = set()
        for n, item in enumerate(getattr(lesson, name)):
            if item.id in seen:
                yield file.problem((name, n, "id"), "format/same-id", f"“{item.id}” is already used in `{name}`.")
            seen.add(item.id)
