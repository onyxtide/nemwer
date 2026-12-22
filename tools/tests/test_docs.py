"""The examples in the documentation work, so an author can copy them."""

import re
from pathlib import Path

import pytest
import yaml

from nemwer import schema
from nemwer.checks import check_lesson
from nemwer.problems import ERROR, FLAG
from nemwer.repo import Repo

ROOT = Path(__file__).parents[2]
DOCS = ROOT / "docs"
TYPES = {"choice", "predict", "number", "formula", "fill", "order", "sort", "label", "spot", "explore"}


def snippets(page: str, language: str) -> list[str]:
    return re.findall(rf"```{language}\n(.*?)```", (DOCS / page).read_text(encoding="utf-8"), re.DOTALL)


def exercises() -> dict[str, dict]:
    parts = [yaml.safe_load(text) for text in snippets("exercises.md", "yaml")]
    return {part["exercise"]["type"]: part["exercise"] for part in parts if "exercise" in part}


def with_all_types(small) -> None:
    """One lesson with every example from the page."""
    small.lesson["steps"] = [
        {"id": name, "title": f"Example {n}", "text": "A step for this example.[@fall]", "exercise": exercise}
        for n, (name, exercise) in enumerate(exercises().items(), 1)
    ]
    small.lesson["terms"] = []
    small.lesson["steps"][0]["analogy"] = {
        "picture": "A slide that gets steeper",
        "stands_for": [{"here": "the slope", "means": "the speed"}],
        "stops_working": "A slide ends, and a stone in free fall keeps getting faster.",
    }
    (small.lesson_dir / "figures" / "bridge.svg").unlink()
    small.figure("plant.svg", snippets("exercises.md", "svg")[0])


def test_there_is_an_example_for_every_type():
    assert set(exercises()) == TYPES


def test_every_example_passes_the_checks(small):
    with_all_types(small)
    small.save()
    found = [p for p in check_lesson(Repo(small.root), "physics/drop-a-stone", reviews=False) if p.level in (ERROR, FLAG)]
    assert not found


@pytest.mark.parametrize("name", sorted(TYPES))
def test_the_page_explains_every_field(name):
    """A field that nobody can look up is a field that nobody uses."""
    model = next(m for m in schema.Exercise.__subclasses__() if name in m.model_fields["type"].annotation.__args__)
    words = (DOCS / "exercises.md").read_text(encoding="utf-8")
    missing = [info.alias or field for field, info in model.model_fields.items() if not re.search(rf"\b{info.alias or field}\b", words)]
    assert not missing
