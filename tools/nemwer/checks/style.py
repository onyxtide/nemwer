"""What keeps a lesson short, varied and fair to somebody who is guessing."""

from __future__ import annotations

import itertools
import math
import re
from collections.abc import Iterator

from .. import schema
from ..problems import ERROR, WARNING, Problem
from ..repo import File
from ..text import parse

# puzzles that put an idea into words
WITH_WORDS = {"fill", "order", "label"}
MANY = 8  # from here on, a lesson has room for five types

STEPS = {"lesson": (6, 12), "checkpoint": (8, 20)}
_OTHERS = re.compile(r"\b(all|none|both|neither) of (the above|these|them|the others)\b", re.IGNORECASE)


def level_of(unit: schema.Unit | None, entry: schema.MapLesson | schema.Checkpoint | None) -> str | None:
    """A lesson is as hard as the hardest concept it teaches."""
    if not unit or not entry:
        return None
    taught = getattr(entry, "teaches", None)
    levels = [concept.level for concept in unit.concepts if taught is None or concept.id in taught]
    return max(levels, key=schema.LEVELS.index) if levels else None


def check_style(file: File, lesson: schema.Lesson, level: str | None) -> Iterator[Problem]:
    fewest, most = STEPS[lesson.kind]
    if len(lesson.steps) < fewest:
        yield file.problem(("steps",), "format/too-few", f"A {lesson.kind} has at least {fewest} steps, and this one has {len(lesson.steps)}.")
        return
    if len(lesson.steps) > most:
        yield file.problem(("steps",), "format/too-many", f"A {lesson.kind} has at most {most} steps. Split this one, which has {len(lesson.steps)}.")

    graded = [step.exercise for step in lesson.steps if step.exercise and not step.challenge]
    kinds = {exercise.type for exercise in graded}
    wanted = 4 if lesson.kind == "lesson" else 8
    if len(graded) < wanted:
        message = f"A {lesson.kind} needs at least {wanted} exercises besides the challenge, and this one has {len(graded)}."
        yield file.problem(("steps",), "style/few-exercises", message)
    elif len(kinds) < 3:
        message = f"Use at least three kinds of exercise. This lesson has only: {', '.join(sorted(kinds))}."
        yield file.problem(("steps",), "style/few-kinds", message)
    else:
        yield from _check_variety(file, lesson, [exercise.type for exercise in graded])

    if lesson.kind == "lesson":
        yield from _check_lesson_only(file, lesson, level)

    for n, step in enumerate(lesson.steps):
        if step.challenge and n != len(lesson.steps) - 1:
            yield file.problem(("steps", n), "style/challenge", "Only the last step can be a challenge.")
        if step.challenge and not step.exercise:
            yield file.problem(("steps", n), "style/challenge", "A challenge needs an exercise.")
        if step.exercise and not step.exercise.hints:
            message = "Give this exercise one or two `hints`. The first one is vague, and the second leads closer."
            yield file.problem(("steps", n, "exercise"), "style/no-hint", message)
        if isinstance(step.exercise, schema.Choice):
            yield from _check_options(file, step.exercise, ("steps", n, "exercise", "options"))


def _check_variety(file: File, lesson: schema.Lesson, kinds: list[str]) -> Iterator[Problem]:
    """What comes next is a surprise, and no type wears out."""
    most = max(2, math.ceil(len(kinds) / 4))
    for kind in dict.fromkeys(kinds):
        if kinds.count(kind) > most:
            message = f"{kinds.count(kind)} of {len(kinds)} exercises are `{kind}`, and {most} are enough. Turn the others into another type."
            yield file.problem(("steps",), "style/one-kind", message)
    if len(kinds) >= MANY and len(set(kinds)) < 5:
        message = f"Use at least five types for {len(kinds)} exercises. These are only: {', '.join(sorted(set(kinds)))}."
        yield file.problem(("steps",), "style/few-kinds", message)
    if len(kinds) >= MANY and not WITH_WORDS & set(kinds):
        yield file.problem(("steps",), "style/no-words", "Add a puzzle with words: a `fill`, an `order` or a `label`.")
    asking = [(n, step.exercise.type) for n, step in enumerate(lesson.steps) if step.exercise]
    for (_, before), (n, kind) in itertools.pairwise(asking):
        if kind == before:
            message = f"The exercise before this one is a `{kind}` too. Change one of them, or put another in between."
            yield file.problem(("steps", n, "exercise"), "style/same-again", message)
    if not any(isinstance(step.exercise, schema.Explore) or isinstance(step.visual, schema.Model3D) for step in lesson.steps):
        message = "Nothing in here can be moved. Is there an idea that a learner could try out, with an `explore` or a 3D `model`?"
        yield file.problem(("steps",), "style/nothing-to-move", message, WARNING)


def _check_lesson_only(file: File, lesson: schema.Lesson, level: str | None) -> Iterator[Problem]:
    if not any(step.analogy for step in lesson.steps):
        easy = level in (None, "foundations", "core")
        message = "Add an `analogy` with something from everyday life, and say where it stops working."
        yield file.problem(("steps",), "style/no-analogy", message, ERROR if easy else WARNING)
    if len(lesson.recap) < 3:
        yield file.problem(("recap",), "format/too-few", "End with a recap of three to six points.")
    if len(lesson.cards) < 3:
        yield file.problem(("cards",), "format/too-few", "Add three to eight recall cards for the reviews.")


def _check_options(file: File, exercise: schema.Choice, where: tuple) -> Iterator[Problem]:
    words = [parse(option.text).words if option.text else 0 for option in exercise.options]
    right = [count for count, option in zip(words, exercise.options, strict=True) if option.correct]
    wrong = [count for count, option in zip(words, exercise.options, strict=True) if not option.correct]
    if exercise.pick == "one" and right and wrong and min(right) >= max(wrong) * 1.6 and min(right) - max(wrong) >= 5:
        message = "The right option is much longer than the others, so it gives itself away. Make them alike."
        yield file.problem(where, "style/longest-is-right", message, WARNING)
    for n, option in enumerate(exercise.options):
        if option.text and _OTHERS.search(option.text):
            message = "The app shuffles the options, so none of them can point at the others. Write `pick: many` instead."
            yield file.problem((*where, n), "style/all-of-the-above", message)
