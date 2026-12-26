"""A second reader looks at every unit of a map, opens the source behind the story of its animal, and says what is missing.

Every subject builds on its map, and learners read all of it, so it gets the same second look as a lesson.
"""

import pytest
import yaml

from nemwer.checks import check_maps
from nemwer.map_reviews import check_map_reviews, map_sheet, record_map, seals
from nemwer.problems import TODO
from nemwer.repo import Repo
from nemwer.reviews import RecordError

from conftest import write_yaml


def repo(small) -> Repo:
    small.save()
    return Repo(small.root)


def form(small) -> dict:
    return yaml.safe_load(map_sheet(repo(small), "physics").split("```yaml\n")[-1].split("```")[0])


def review(small, **parts) -> dict[str, bool]:
    filled = form(small)
    filled["units"] = {**dict.fromkeys(filled["units"], {"verdict": "ok"}), **parts}
    return record_map(repo(small), "physics", filled, by="ai", on="2026-12-22")


def rules(small) -> list[tuple[str, str]]:
    return [(p.level, p.rule) for p in check_map_reviews(repo(small))]


def complete(small) -> None:
    """Marks the map as finished. The small repository writes its map anew each time, so this comes last."""
    small.save()
    write_yaml(
        small.root / "curriculum" / "physics" / "map.yaml",
        {"format": "map/1", "subject": "physics", "complete": True, "units": ["falling"]},
    )


def test_a_map_starts_with_everything_still_to_do(small):
    (problem,) = check_map_reviews(repo(small))
    assert (problem.level, problem.rule, problem.path) == (TODO, "review/map", "curriculum/physics/map.yaml")
    assert "falling" in problem.message and "nemwer sheet physics map" in problem.message


def test_the_sheet_shows_a_unit_and_where_its_animal_comes_from(small):
    page = map_sheet(repo(small), "physics")
    for words in ("Why do things fall together?", "Falling with nothing in the way.", "Work out how far a stone falls."):
        assert words in page, words
    assert "An ibis folds its wings and falls" in page
    assert "https://example.org/open-book" in page and "Place: Chapter 1" in page


def test_the_sheet_shows_how_a_filled_part_looks(small):
    """The readers of the lesson sheets asked for this: a note with a quotation mark in it breaks a form that is filled in freely."""
    answers = map_sheet(repo(small), "physics").split("## Your answers")[1]
    example, blank = (yaml.safe_load(block.split("```")[0]) for block in answers.split("```yaml\n")[1:])
    ((name, filled),) = example.items()
    assert name not in blank["units"] and filled["verdict"] == "fix" and filled["note"]


def test_the_sheet_says_what_a_reader_could_get_stuck_on(small):
    """All of this was asked by readers: which lines to leave alone, and what to do when every road to a source is blocked."""
    page = map_sheet(repo(small), "physics")
    assert "`seals`" in page.split("## Your answers")[1].rpartition("```yaml\n")[0]
    assert "quotes the whole passage" in page
    assert "another subject" not in page
    small.unit["concepts"][0]["needs"] = ["mathematics/powers"]
    assert "`mathematics/powers`" in map_sheet(repo(small), "physics").split("another subject")[0]


@pytest.mark.parametrize(
    "words",
    [
        # needs and lessons name a concept by its id
        "- **Free fall** (`free-fall`, foundations, needs speed): Falling with nothing in the way.",
        "- Checkpoint, **Everything falls**, asks about every concept of the unit. Goal:",
        # what to open, and what not
        "Look a summary up when you have a doubt",
        # a missing need is an error only when it stops somebody
        "missing, so that a learner could not follow",
        "one more need would help",
        # the lessons themselves are not on the sheet
        "can lessons with these goals answer it",
        "somebody without any training in physics",
        # something true of most cases, but not of all
        "no word such as “usually”",
        "The first link",
        "a published translation",
        "didn't show the page or section number",
        "Notes are published",
    ],
)
def test_the_sheet_says_how_to_judge(small, words):
    """Readers had to guess all of this."""
    assert words in map_sheet(repo(small), "physics")


def test_the_sheet_says_whether_the_map_is_finished(small):
    """One reader could not tell whether a map with a single unit was all there will ever be."""
    page = map_sheet(repo(small), "physics")
    assert "a unit that is still missing is no `fix`" in page and "an idea that a later unit can teach" in page
    complete(small)
    assert "still missing" not in map_sheet(Repo(small.root), "physics")


def test_the_sheet_says_what_other_subjects_teach(small):
    """A reader of biology missed cells, genes and food webs, and could not know that other subjects have them."""
    small.unit["concepts"][0].update(needs=["biology/signs-of-life"], related=["medicine/pulse"])
    assert "How living things work." not in map_sheet(repo(small), "physics")
    complete(small)
    whole = map_sheet(Repo(small.root), "physics").split("## map: the list as a whole")[1].split("## Your answers")[0]
    assert "- Biology: How living things work. This map links to `signs-of-life`." in whole
    assert "- Medicine: How the body works and fails. This map links to `pulse`." in whole
    assert "How things move, push and glow." not in whole
    assert "is no gap here" in whole


def test_the_seal_of_a_unit_stays_the_same(small):
    """All reviews of all maps hang on it, see `test_seals_stay_the_same`."""
    assert seals(repo(small), "physics") == {"falling": "35d37a3d2bc3"}


def test_a_reviewed_map_has_nothing_left_to_do(small):
    assert review(small) == {"falling": True}
    assert rules(small) == []
    assert "Nothing is left to do" in map_sheet(repo(small), "physics")
    # the review is no unit of the map
    assert [p for p in check_maps(repo(small)) if p.level == "error"] == []


def test_a_unit_that_the_reader_wants_fixed(small):
    assert review(small, falling={"verdict": "fix", "note": "The ibis is not in chapter 1."}) == {"falling": False}
    (problem,) = check_map_reviews(repo(small))
    assert (problem.level, problem.rule, problem.path) == ("error", "review/map", "curriculum/physics/falling.yaml")
    assert "The ibis is not in chapter 1." in problem.message


@pytest.mark.parametrize(
    "change",
    [
        lambda s: s.unit["concepts"][0].update(summary="Distance divided by time."),
        lambda s: s.unit["animal"].update(story="An ibis folds its wings and falls."),
        lambda s: s.unit["animal"].update(where="Chapter 2"),
        lambda s: s.unit["lessons"][0].update(goal="Work out how deep a well is."),
        lambda s: s.source("open-book", use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="textbook", year=1999),
    ],
)
def test_a_change_needs_another_look(small, change):
    review(small)
    change(small)
    assert rules(small) == [(TODO, "review/map")]


def test_a_change_that_nobody_reads_needs_no_other_look(small):
    review(small)
    small.unit["lessons"][0]["short"] = "Stone"
    small.unit["concepts"][0]["aliases"] = ["velocity"]
    assert rules(small) == []


def test_only_what_has_changed_is_shown_in_full(small):
    review(small)
    cells = {**small.unit, "id": "motion", "title": "Motion", "question": "How fast is fast?"}
    small.save()
    write_yaml(small.root / "curriculum" / "physics" / "motion.yaml", cells)
    page = map_sheet(Repo(small.root), "physics")
    assert "How fast is fast?" in page and "Why do things fall together?" not in page
    # but the reader sees what the learner knows already
    assert "Falling things: Speed, Free fall" in page


def test_a_complete_map_is_compared_with_a_textbook(small):
    """Only then does it make sense to ask what is missing."""
    review(small)
    complete(small)
    (problem,) = check_map_reviews(Repo(small.root))
    assert (problem.level, problem.rule) == (TODO, "review/map") and ": map." in problem.message
    page = map_sheet(Repo(small.root), "physics")
    assert "table of contents" in page
    filled = yaml.safe_load(page.split("```yaml\n")[-1].split("```")[0])
    assert list(filled["units"]) == ["map"]
    filled["units"] = {"map": {"verdict": "fix", "note": "Heat is missing."}}
    record_map(Repo(small.root), "physics", filled, by="ai", on="2026-12-22")
    (problem,) = check_map_reviews(Repo(small.root))
    assert problem.path == "curriculum/physics/map.yaml" and "Heat is missing." in problem.message


def test_reviews_of_a_map_that_can_not_be_read_are_never_written_over(small):
    filled = {**form(small), "units": {"falling": {"verdict": "ok"}}}
    record_map(repo(small), "physics", filled, by="ai", on="2026-12-22")
    file = small.root / "curriculum/physics/review.yaml"
    broken = file.read_text().replace("by: ai", "by: nobody", 1)
    file.write_text(broken)
    with pytest.raises(RecordError, match=r"review\.yaml.*line \d+"):
        record_map(repo(small), "physics", filled, by="ai", on="2026-12-22")
    assert file.read_text() == broken


def test_a_sheet_that_can_not_be_recorded(small):
    old = form(small)
    old["units"] = {"falling": {"verdict": "ok"}}
    small.unit["question"] = "Why does everything fall?"
    with pytest.raises(RecordError, match="changed"):
        record_map(repo(small), "physics", old, by="ai", on="2026-12-22")
    with pytest.raises(RecordError, match="falling"):
        record_map(repo(small), "physics", {**form(small), "units": {"fallin": {"verdict": "ok"}}}, by="ai", on="2026-12-22")
    with pytest.raises(RecordError, match="physics"):
        record_map(repo(small), "physics", {**form(small), "subject": "biology"}, by="ai", on="2026-12-22")
    with pytest.raises(RecordError, match="biology"):
        map_sheet(repo(small), "biology")


def test_an_entry_without_a_verdict_is_not_filled_in(small):
    filled = form(small)
    assert filled["units"] == {"falling": {"verdict": None, "note": ""}}
    assert record_map(repo(small), "physics", filled, by="ai", on="2026-12-22") == {}
    assert rules(small) == [(TODO, "review/map")]
