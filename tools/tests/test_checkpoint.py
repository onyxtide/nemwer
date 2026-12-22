"""A unit ends with a checkpoint: exercises only, on every concept of the unit."""

import copy

import pytest

from nemwer.checks import check_lesson
from nemwer.repo import Repo

from conftest import write_yaml


@pytest.fixture
def checkpoint(small):
    """Eight exercises on the two concepts of the made-up unit."""
    ready = [step for step in small.lesson["steps"] if "exercise" in step]
    steps = []
    for n in range(8):
        step = copy.deepcopy(ready[n % len(ready)])
        step.update(id=f"question-{n + 1}", about=["speed", "free-fall"][n % 2])
        steps.append(step)
    lesson = {
        **{key: small.lesson[key] for key in ("format", "language", "licence", "written_by", "outcomes", "evidence", "adapted_from")},
        "id": "falling-checkpoint",
        "kind": "checkpoint",
        "title": "Everything falls",
        "steps": steps,
    }

    def check(**change) -> list[str]:
        small.save()
        write_yaml(small.root / "lessons" / "physics" / "falling-checkpoint" / "lesson.yaml", {**lesson, **change})
        found = check_lesson(Repo(small.root), "physics/falling-checkpoint", reviews=False)
        return [p.rule for p in found if p.level == "error"]

    check.lesson = lesson
    return check


def test_a_checkpoint_needs_no_recap_no_cards_and_no_analogy(checkpoint):
    assert checkpoint() == []


def test_every_exercise_says_which_concept_it_is_about(checkpoint):
    del checkpoint.lesson["steps"][0]["about"]
    assert checkpoint() == ["lesson/about"]


def test_every_concept_of_the_unit_has_an_exercise(checkpoint):
    for step in checkpoint.lesson["steps"]:
        step["about"] = "speed"
    assert checkpoint() == ["lesson/not-covered"]


def test_it_is_about_the_concepts_of_its_unit_only(checkpoint):
    checkpoint.lesson["steps"][0]["about"] = "gravity"
    assert checkpoint() == ["lesson/concept"]


@pytest.mark.parametrize(("count", "rule"), [(7, "format/too-few"), (21, "format/too-many")])
def test_the_number_of_exercises(checkpoint, count, rule):
    steps = [{**checkpoint.lesson["steps"][n % 8], "id": f"q-{n}"} for n in range(count)]
    assert checkpoint(steps=steps) == [rule]


def test_a_checkpoint_that_calls_itself_a_lesson(checkpoint):
    assert "lesson/kind" in checkpoint(kind="lesson")


def test_a_lesson_that_calls_itself_a_checkpoint(small):
    small.lesson["kind"] = "checkpoint"
    assert "lesson/kind" in small.rules()
