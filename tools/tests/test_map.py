"""The maps of all subjects fit together, although many threads write them at the same time."""

import copy

import pytest

from nemwer.checks import check_maps
from nemwer.repo import Repo

from conftest import SmallRepo, write_yaml
from test_models import ANIMAL, MODEL


def problems(small: SmallRepo, level="error"):
    small.save()
    return [p for p in check_maps(Repo(small.root)) if level is None or p.level == level]


def rules(small, level="error"):
    return [p.rule for p in problems(small, level)]


def biology(small, *concepts, complete=False, animal="green-frog"):
    write_yaml(
        small.root / "curriculum" / "biology" / "map.yaml",
        {"format": "map/1", "subject": "biology", "complete": complete, "units": ["cells"]},
    )
    unit = copy.deepcopy(small.unit)
    unit.update(id="cells", title="Cells", concepts=list(concepts))
    unit["lessons"] = [
        {"id": "a-cell", "title": "A cell", "short": "A cell", "goal": "Meet a cell.", "teaches": [c["id"] for c in concepts][:3]}
    ]
    unit["checkpoint"]["id"] = "cells-checkpoint"
    unit["animal"]["model"] = animal
    write_yaml(small.root / "curriculum" / "biology" / "cells.yaml", unit)


CELL = {"id": "cell", "title": "The cell", "summary": "The smallest living thing.", "level": "core", "sources": ["open-book"]}


def test_a_map_without_problems(small):
    assert rules(small) == []


@pytest.mark.parametrize("place", ["concept", "lesson", "unit", "subject"])
def test_a_map_is_plain_words(small, place):
    """Lists, search and notifications show these words as they are."""
    home = {
        "concept": (small.unit["concepts"][0], "summary"),
        "lesson": (small.unit["lessons"][0], "goal"),
        "unit": (small.unit, "question"),
        "subject": (small.subjects["subjects"][0], "line"),
    }
    part, field = home[place]
    part[field] = "Distance $d$ divided by *time*."
    assert rules(small) == ["text/plain"]


def test_a_concept_that_needs_something_nobody_teaches(small):
    small.unit["concepts"][1]["needs"] = ["sped"]
    found = problems(small)
    assert [p.rule for p in found] == ["map/unknown-concept"]
    assert "speed" in found[0].message


def test_a_circle_of_prerequisites(small):
    small.unit["concepts"][0]["needs"] = ["free-fall"]
    found = problems(small)
    assert [p.rule for p in found] == ["map/circle"]
    assert "speed" in found[0].message and "free-fall" in found[0].message


def test_an_easy_concept_cannot_need_a_harder_one(small):
    small.unit["concepts"][0]["level"] = "advanced"
    assert rules(small) == ["map/level"]


def test_a_need_from_a_subject_without_a_map_waits(small):
    small.unit["concepts"][1]["needs"] = ["speed", "biology/cell"]
    assert rules(small) == []
    assert rules(small, "warning") == ["map/waiting"]


def test_a_need_from_another_subject(small):
    small.unit["concepts"][1].update(needs=["speed", "biology/cell"], level="core")
    biology(small, CELL)
    assert rules(small, None) == []


def test_a_need_that_the_other_subject_lacks_waits_until_its_map_is_complete(small):
    small.unit["concepts"][1].update(needs=["speed", "biology/membrane"], level="core")
    biology(small, CELL)
    assert (rules(small), rules(small, "warning")) == ([], ["map/waiting"])
    biology(small, CELL, complete=True)
    assert "map/unknown-concept" in rules(small)


def test_an_alias_keeps_an_old_name_alive(small):
    small.unit["concepts"][1].update(needs=["speed", "biology/living-cell"], level="core")
    biology(small, {**CELL, "aliases": ["living-cell"]})
    assert rules(small, None) == []


def test_a_concept_that_moved_to_another_subject_is_still_found(small):
    small.unit["concepts"][1].update(needs=["speed", "living-cell"], related=["physics/living-cell"], level="core")
    biology(small, {**CELL, "aliases": ["physics/living-cell"]})
    assert rules(small, None) == []


def test_an_old_name_belongs_to_one_concept_only(small):
    biology(small, {**CELL, "aliases": ["physics/speed"]})
    (found,) = problems(small)
    assert (found.rule, found.path) == ("format/same-id", "curriculum/biology/cells.yaml")
    assert "physics/speed" in found.message


def test_an_unknown_subject(small):
    small.unit["concepts"][1]["needs"] = ["alchemy/gold"]
    assert rules(small) == ["map/unknown-subject"]


def test_the_same_concept_in_two_subjects(small):
    biology(small, {**CELL, "id": "falling-freely", "title": "Free Fall"})
    found = problems(small, "warning")
    assert [p.rule for p in found] == ["map/taught-twice"]
    assert "physics/free-fall" in found[0].message or "biology/falling-freely" in found[0].message


def test_every_concept_is_taught_by_exactly_one_lesson(small):
    small.unit["lessons"][0]["teaches"] = ["speed"]
    assert rules(small) == ["map/not-taught"]
    small.unit["lessons"][0]["teaches"] = ["speed", "free-fall"]
    second = {**small.unit["lessons"][0], "id": "second", "teaches": ["free-fall"]}
    small.unit["lessons"].append(second)
    assert rules(small) == ["map/taught-by-two"]


def test_a_lesson_cannot_teach_more_than_three_concepts(small):
    for n in range(2):
        small.unit["concepts"].append({**small.unit["concepts"][0], "id": f"extra-{n}", "title": f"Extra {n}"})
        small.unit["lessons"][0]["teaches"].append(f"extra-{n}")
    assert rules(small) == ["format/too-many"]


def test_a_short_title_has_28_characters_at_most(small):
    small.unit["lessons"][0]["short"] = "A title that is far too long for the map"
    assert rules(small) == ["format/long"]


def test_a_source_of_a_concept_must_exist(small):
    small.unit["concepts"][0]["sources"] = ["no-such-book"]
    assert rules(small) == ["source/unknown"]


def test_a_concept_without_a_source_warns(small):
    small.unit["concepts"][0]["sources"] = []
    assert rules(small) == []
    found = problems(small, "warning")
    assert [p.rule for p in found] == ["map/no-source"]
    assert "speed" in found[0].message


def test_a_unit_that_is_not_listed_and_a_listed_unit_without_a_file(small):
    small.save()
    write_yaml(small.root / "curriculum" / "physics" / "lost.yaml", {**small.unit, "id": "lost"})
    found = check_maps(Repo(small.root))
    assert "map/unit-not-listed" in [p.rule for p in found]
    (small.root / "curriculum" / "physics" / "lost.yaml").unlink()
    (small.root / "curriculum" / "physics" / "falling.yaml").unlink()
    assert "map/unit-missing" in [p.rule for p in check_maps(Repo(small.root))]


def test_a_complete_map_has_all_four_levels(small):
    small.save()
    write_yaml(
        small.root / "curriculum" / "physics" / "map.yaml",
        {"format": "map/1", "subject": "physics", "complete": True, "units": ["falling"]},
    )
    found = [p for p in check_maps(Repo(small.root)) if p.level == "error"]
    assert [p.rule for p in found] == ["map/levels"]
    assert "core, advanced, expert" in found[0].message


@pytest.mark.parametrize("name", ["speed", "free-fall"])
def test_a_concept_id_is_used_once_in_a_subject(small, name):
    small.unit["concepts"].append({**small.unit["concepts"][0], "id": name, "title": "Another"})
    assert "format/same-id" in rules(small)


def test_lessons_and_checkpoints_share_one_set_of_ids(small):
    small.unit["checkpoint"]["id"] = "drop-a-stone"
    assert rules(small) == ["format/same-id"]


def test_a_lesson_folder_that_no_map_lists(small):
    small.save()
    write_yaml(small.root / "lessons" / "physics" / "stray" / "lesson.yaml", {**small.lesson, "id": "stray"})
    assert "lesson/not-on-map" in [p.rule for p in check_maps(Repo(small.root))]


# --- the animal of a unit ---


def ibis(small, **change):
    """Puts the ibis into the 3D library."""
    write_yaml(small.root / "assets" / "models" / "blue-ibis" / "model.yaml", {**MODEL, **ANIMAL, **change})


def test_every_unit_has_an_animal(small):
    del small.unit["animal"]
    found = problems(small)
    assert [p.rule for p in found] == ["format/missing"] and "“animal”" in found[0].message


def test_an_animal_can_be_chosen_long_before_somebody_models_it(small):
    assert rules(small, None) == []
    ibis(small)
    assert rules(small, None) == []


def test_two_units_never_share_an_animal(small):
    biology(small, CELL, animal="blue-ibis")
    found = problems(small)
    assert [(p.path, p.rule) for p in found] == [("curriculum/physics/falling.yaml", "map/same-animal")]
    assert "“Cells” in biology" in found[0].message


def test_the_story_of_an_animal_has_a_source_and_is_plain_words(small):
    small.unit["animal"].update(source="no-such-book", story="It falls at $g$.")
    assert rules(small) == ["text/plain", "source/unknown"]


def test_a_slip_in_the_name_of_an_animal(small):
    ibis(small)
    small.unit["animal"]["model"] = "blue-ibex"
    found = problems(small, "warning")
    assert [p.rule for p in found] == ["map/unknown-animal"] and "Did you mean “blue-ibis”?" in found[0].message


def test_a_figure_that_can_not_be_polished_is_no_animal(small):
    ibis(small, kind="character", polish=[])
    assert rules(small) == ["map/not-an-animal"]


def test_every_concept_polishes_a_part_of_the_animal(small):
    ibis(small)
    extra = [{**small.unit["concepts"][0], "id": f"extra-{n}", "title": f"Extra {n}"} for n in range(8)]
    small.unit["concepts"] += extra[:7]  # with the two that are there, as many as the ibis has parts
    small.unit["lessons"] += [{**small.unit["lessons"][0], "id": f"more-{c['id']}", "teaches": [c["id"]]} for c in extra[:7]]
    assert rules(small) == []
    small.unit["concepts"].append(extra[7])
    small.unit["lessons"].append({**small.unit["lessons"][0], "id": "one-more", "teaches": ["extra-7"]})
    found = problems(small)
    assert [p.rule for p in found] == ["map/animal-parts"] and "10 concepts" in found[0].message
