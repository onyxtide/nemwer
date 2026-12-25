"""The app reads formulas and marks answers in JavaScript. It has to agree with the checks, case by case."""

import json
import subprocess
from pathlib import Path

import pytest
from pydantic import TypeAdapter

from nemwer import marking, schema
from nemwer.formulas import RUNTIME

VECTORS = Path(__file__).parent / "vectors"
EXPRESSIONS = json.loads((VECTORS / "expressions.json").read_text())
MARKING = json.loads((VECTORS / "marking.json").read_text())["exercises"]
CASES = [(item["name"], item["exercise"], case) for item in MARKING for case in item["cases"]]


def exercise(source: dict):
    return TypeAdapter(schema.AnyExercise).validate_python(source)


@pytest.fixture(scope="module")
def javascript(tmp_path_factory):
    """Runs everything at once, because starting Node takes longer than all the cases together."""
    from conftest import SmallRepo

    from nemwer.build import _Lesson
    from nemwer.repo import Repo

    small = SmallRepo(tmp_path_factory.mktemp("repo"))
    small.save()
    lesson = _Lesson(Repo(small.root), "physics/drop-a-stone")
    task = {
        "expressions": [*EXPRESSIONS["values"], *EXPRESSIONS["nothing_left"], *EXPRESSIONS["still_something"]],
        "refused": EXPRESSIONS["refused"],
        "same": EXPRESSIONS["same"],
        "marking": [{"exercise": lesson.exercise(exercise(source)), "answer": case["answer"]} for _, source, case in CASES],
    }
    done = subprocess.run(["node", str(RUNTIME / "vectors.mjs")], input=json.dumps(task), capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


@pytest.mark.parametrize("n", range(len(EXPRESSIONS["values"])), ids=[case["source"] for case in EXPRESSIONS["values"]])
def test_values(javascript, n):
    expected, found = EXPRESSIONS["values"][n]["value"], javascript["expressions"][n]
    if expected is None or isinstance(expected, bool):
        assert found is expected
    else:
        assert found == pytest.approx(expected, rel=1e-12, abs=1e-12)


def test_what_cancels_leaves_nothing(javascript):
    first = len(EXPRESSIONS["values"])
    last = first + len(EXPRESSIONS["nothing_left"])
    assert javascript["expressions"][first:last] == [0] * (last - first)
    tiny = [case["value"] for case in EXPRESSIONS["still_something"]]
    assert javascript["expressions"][last:] == pytest.approx(tiny, rel=1e-4, abs=0)


@pytest.mark.parametrize("n", range(len(EXPRESSIONS["refused"])), ids=[repr(source)[:30] for source in EXPRESSIONS["refused"]])
def test_refused(javascript, n):
    assert javascript["refused"][n] is True


@pytest.mark.parametrize("n", range(len(EXPRESSIONS["same"])))
def test_same(javascript, n):
    assert javascript["same"][n] is EXPRESSIONS["same"][n]["same"]


@pytest.mark.parametrize("n", range(len(CASES)), ids=[f"{name}: {case['answer']}" for name, _, case in CASES])
def test_marking(javascript, n):
    _, source, case = CASES[n]
    assert marking.is_right(exercise(source), case["answer"]) is case["right"]
    found = javascript["marking"][n]
    assert found["right"] is case["right"]
    assert found["say"] == case["say"]
    for name in ("parts", "missing", "mixes_up", "at", "test"):
        if name in case:
            assert found.get(name) == case[name]
