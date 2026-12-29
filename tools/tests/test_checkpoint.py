"""A unit ends with a checkpoint: exercises only, on every concept of the unit."""

import copy
import re

import pytest
import yaml

from nemwer.checks import check_lesson, state
from nemwer.repo import Repo
from nemwer.reviews import record, sheet

from conftest import write_yaml

REF = "physics/falling-checkpoint"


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


# --- the sheets for independent readers -----------------------------------------------------------


def test_the_reading_sheet_says_what_a_learner_knows_before_a_checkpoint(checkpoint, small):
    """Every idea of the unit and every word on the lists of its lessons, because the lessons come first."""
    small.unit["concepts"][0]["needs"] = ["biology/cell"]
    checkpoint()
    intro = sheet(Repo(small.root), REF, "reading").split("\n## ")[0]
    assert "This is the checkpoint of “Falling things”" in intro and "Its goal: Use speed and free fall together." in intro
    assert "It is made for somebody without any training in physics. Lessons before it explain: cell (biology)." in intro
    assert "- `speed`: Distance per time.\n- `free-fall`: Falling with nothing in the way." in intro
    assert "It teaches" not in intro
    assert "The lessons also explain these words: free fall." in intro


def test_the_reading_sheet_of_a_checkpoint_before_any_lesson_is_written(checkpoint, small):
    checkpoint()
    (small.lesson_dir / "lesson.yaml").unlink()
    page = sheet(Repo(small.root), REF, "reading")
    assert "- `speed`: Distance per time." in page and "these words" not in page


def test_the_reading_sheet_asks_only_about_what_a_checkpoint_has(checkpoint, small):
    checkpoint()
    page = sheet(Repo(small.root), REF, "reading")
    assert not [words for words in ("analogy", "recap", "card", "word list", "`concept`") if words in page]
    assert "`about` names the idea that an exercise trains" in page
    assert "Everything that is not a step: the title and what somebody can do after the lesson." in page


def test_a_checkpoint_goes_through_the_same_three_reviews_as_a_lesson(checkpoint, small):
    checkpoint()
    right = {"number": 19.6, "formula": "g*t^2/2", "predict": ["up", "same"]}
    words = {"choice": ["Both together"], "order": ["Top mark", "Middle mark", "Bottom mark"]}

    def answer(page: str, step: dict):
        kind = step["exercise"]["type"]
        part = page.split(f"## {step['id']}: ")[1].split("\n## ")[0]
        return right.get(kind) or [re.search(rf"^- ([A-Z])\. {word}$", part, re.MULTILINE)[1] for word in words[kind]]

    for kind in ("questions", "sources", "reading"):
        page = sheet(Repo(small.root), REF, kind)
        filled = yaml.safe_load(page.split("```yaml\n")[-1].split("```")[0])
        if kind == "questions":
            filled["answers"] = {step["id"]: answer(page, step) for step in checkpoint.lesson["steps"]}
        else:
            field, verdict = {"sources": ("evidence", "supported"), "reading": ("parts", "ok")}[kind]
            filled[field] = dict.fromkeys(filled[field], {"verdict": verdict})
        results = record(Repo(small.root), REF, filled, by="ai", on="2026-12-25")
        assert results and all(results.values()), kind
    assert state(Repo(small.root), REF) == "ready"
