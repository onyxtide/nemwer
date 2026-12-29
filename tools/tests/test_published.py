"""Names that are in main stay the same, because learners may have saved or finished what they stand for."""

import copy
import shutil
import subprocess

import pytest

from nemwer.published import check_published, shared
from nemwer.repo import Repo

from conftest import write_yaml
from test_models import MODEL


def git(small, *words: str) -> None:
    who = ["-c", "user.name=Test", "-c", "user.email=test@example.org", "-c", "commit.gpgsign=false"]
    subprocess.run(["git", "-C", str(small.root), *who, *words], check=True, capture_output=True)


def commit_all(small, what: str = "Change") -> None:
    git(small, "add", "--all")
    git(small, "commit", "--quiet", "--allow-empty", "-m", what)


@pytest.fixture
def published(small):
    """The made-up repository with everything in main, and a branch that starts there."""
    write_yaml(small.root / "assets" / "models" / "blue-ibis" / "model.yaml", MODEL)
    git(small, "init", "--quiet", "-b", "work")
    commit_all(small, "The first version")
    git(small, "update-ref", "refs/remotes/origin/main", "HEAD")
    return small


def gone(small, level: str | None = None) -> list[str]:
    small.save()
    found = check_published(Repo(small.root), shared(small.root))
    assert {problem.rule for problem in found} <= {"id/gone"}
    return [f"{problem.path}: {problem.message}" for problem in found if level in (None, problem.level)]


def test_nothing_is_gone_when_nothing_was_renamed(published):
    published.step("look-down")["text"] = "Look at the river, then drop a stone. This is [free fall](#free-fall).[@fall]"
    published.unit["concepts"].append({"id": "weight", "title": "Weight", "summary": "How hard the Earth pulls.", "level": "foundations"})
    assert gone(published) == []


def test_the_review_of_a_map_has_no_names_to_keep(published):
    write_yaml(published.root / "curriculum" / "physics" / "review.yaml", {"format": "map-review/1", "subject": "physics", "units": []})
    commit_all(published)
    git(published, "update-ref", "refs/remotes/origin/main", "HEAD")
    (published.root / "curriculum" / "physics" / "review.yaml").write_text("changed: true\n")
    assert gone(published) == []


def test_a_concept_keeps_its_id(published):
    published.unit["concepts"][0]["id"] = "velocity"
    (message,) = gone(published, "error")
    assert message.startswith("curriculum/physics/falling.yaml: “speed”")
    assert "aliases" in message


def test_a_concept_that_has_to_be_renamed_keeps_its_old_id_as_an_alias(published):
    published.unit["concepts"][0].update(id="velocity", aliases=["speed"])
    assert gone(published) == []


def test_a_concept_can_move_to_another_unit(published):
    moved = published.unit["concepts"].pop(0)
    motion = {**published.unit, "id": "motion", "title": "Motion", "concepts": [moved], "lessons": [], "checkpoint": None}
    write_yaml(published.root / "curriculum" / "physics" / "motion.yaml", {name: value for name, value in motion.items() if value is not None})
    assert gone(published) == []


def test_a_unit_can_move_to_another_subject(published):
    published.save()
    for concept in published.unit["concepts"]:
        concept["aliases"] = [f"physics/{concept['id']}"]
    (published.root / "curriculum" / "physics" / "falling.yaml").unlink()
    write_yaml(published.root / "curriculum" / "biology" / "falling.yaml", published.unit)
    write_yaml(published.root / "curriculum" / "biology" / "map.yaml", {"format": "map/1", "subject": "biology", "complete": False, "units": ["falling"]})
    assert check_published(Repo(published.root), shared(published.root)) == []


def test_a_concept_of_the_same_name_elsewhere_does_not_take_its_place(published):
    published.save()
    (published.root / "curriculum" / "physics" / "falling.yaml").unlink()
    write_yaml(published.root / "curriculum" / "biology" / "falling.yaml", published.unit)
    write_yaml(published.root / "curriculum" / "biology" / "map.yaml", {"format": "map/1", "subject": "biology", "complete": False, "units": ["falling"]})
    assert len(check_published(Repo(published.root), shared(published.root))) == 2


def test_a_unit_that_was_taken_away_with_its_concepts(published):
    published.save()
    (published.root / "curriculum" / "physics" / "falling.yaml").unlink()
    found = check_published(Repo(published.root), shared(published.root))
    assert [problem.path for problem in found] == ["curriculum/physics/map.yaml"] * 2
    assert ["“speed”" in found[0].message, "“free-fall”" in found[1].message] == [True, True]


def test_no_guess_while_a_map_cannot_be_read(published):
    published.unit["concepts"][0]["id"] = "velocity"
    published.unit["question"] = None
    assert gone(published) == []


def test_steps_words_and_cards_keep_their_ids(published):
    published.step("how-far")["id"] = "the-distance"
    published.lesson["terms"][0]["id"] = "falling-freely"
    published.lesson["cards"][0]["id"] = "stones"
    found = gone(published, "warning")
    assert [message.split(": ")[0] for message in found] == ["lessons/physics/drop-a-stone/lesson.yaml"] * 3
    assert [word in message for word, message in zip(["step “how-far”", "term “free-fall”", "card “what-is-it”"], found, strict=True)] == [True] * 3
    assert gone(published, "error") == []


def test_a_lesson_keeps_its_folder(published):
    published.save()
    published.lesson_dir.rename(published.lesson_dir.with_name("drop-a-rock"))
    (problem,) = check_published(Repo(published.root), shared(published.root))
    assert (problem.level, problem.path) == ("error", "lessons/physics/drop-a-stone/lesson.yaml")
    assert "“drop-a-stone”" in problem.message


def test_a_lesson_that_was_only_planned_can_go(published):
    published.unit["lessons"].append({**published.unit["lessons"][0], "id": "drop-a-feather"})
    published.save()
    commit_all(published)
    git(published, "update-ref", "refs/remotes/origin/main", "HEAD")
    published.unit["lessons"].pop()
    assert gone(published) == []


def test_a_3d_model_keeps_its_folder(published):
    shutil.rmtree(published.root / "assets" / "models" / "blue-ibis")
    (message,) = gone(published, "error")
    assert message.startswith("assets/models/blue-ibis/model.yaml: ")


def test_what_is_committed_on_the_branch_counts_too(published):
    published.unit["concepts"][0]["id"] = "velocity"
    published.save()
    commit_all(published)
    assert len(gone(published)) == 1


def test_new_things_in_main_are_not_missing_here(published):
    git(published, "checkout", "--quiet", "-b", "other")
    kept = copy.deepcopy(published.unit)
    published.unit["concepts"].append({"id": "weight", "title": "Weight", "summary": "How hard the Earth pulls.", "level": "foundations"})
    published.save()
    commit_all(published)
    git(published, "update-ref", "refs/remotes/origin/main", "HEAD")
    git(published, "checkout", "--quiet", "work")
    published.unit = kept
    assert gone(published) == []


def test_an_old_file_in_a_shape_nobody_knows_any_more(published):
    path = published.root / "curriculum" / "physics" / "falling.yaml"
    path.write_text("- just\n- a list\n", encoding="utf-8")
    (published.lesson_dir / "lesson.yaml").write_text("steps: [look-down, {id: how-far}, {title: No id}]\ncards: none\n", encoding="utf-8")
    commit_all(published)
    git(published, "update-ref", "refs/remotes/origin/main", "HEAD")
    assert gone(published) == []


def test_without_git_there_is_nothing_to_compare(small):
    small.save()
    assert shared(small.root) is None
    assert check_published(Repo(small.root), None) == []


def test_without_a_main_branch_there_is_nothing_to_compare(small):
    git(small, "init", "--quiet", "-b", "work")
    commit_all(small)
    assert shared(small.root) is None
