"""A second reader answers the exercises without seeing the answers, opens the sources and reads every step.

What they find counts only for the exact words they saw.
"""

import pytest
import yaml

from nemwer import reviews
from nemwer.checks import check_lesson, state
from nemwer.repo import Repo
from nemwer.reviews import RecordError, record, sheet

REF = "physics/drop-a-stone"

RIGHT = {
    "how-far": 19.6,
    "which-first": "Both together",
    "in-order": ["Top mark", "Middle mark", "Bottom mark"],
    "what-changes": ["up", "same"],
    "the-rule": "0.5*g*t^2",
}


def repo(small) -> Repo:
    small.save()
    return Repo(small.root)


def form(small, kind: str) -> dict:
    """The part of a sheet that the reviewer fills in."""
    return yaml.safe_load(sheet(repo(small), REF, kind).split("```yaml\n")[-1].split("```")[0])


def letter(small, words: str) -> str:
    """The letter that a sheet puts in front of an option or an item."""
    for line in sheet(repo(small), REF, "questions").splitlines():
        if line.startswith("- ") and line.endswith(f". {words}"):
            return line[2]
    raise AssertionError(words)


def answers(small, **change) -> dict:
    filled = form(small, "questions")
    given = {**RIGHT, **change}
    given["which-first"] = [letter(small, given["which-first"])]
    given["in-order"] = [letter(small, words) for words in given["in-order"]]
    filled["answers"] = given
    return filled


def review_everything(small) -> None:
    record(repo(small), REF, answers(small), by="ai", on="2026-12-22")
    sources = form(small, "sources")
    sources["evidence"] = {"fall": {"verdict": "supported"}}
    record(repo(small), REF, sources, by="ai", on="2026-12-22")
    reading = form(small, "reading")
    reading["parts"] = dict.fromkeys(reading["parts"], {"verdict": "ok"})
    record(repo(small), REF, reading, by="ai", on="2026-12-22")


def rules(small, level: str) -> list[str]:
    return [p.rule for p in check_lesson(repo(small), REF) if p.level == level]


# --- the sheets -----------------------------------------------------------------------------------


def test_the_question_sheet_gives_nothing_away(small):
    page = sheet(repo(small), REF, "questions")
    assert "How far does the stone fall in 2 seconds?" in page
    for secret in ("19.6", "39.2", "Half of 9.8", "correct", "Weight makes no difference", "g*t^2/2", "Slower falling"):
        assert secret not in page, secret


def test_the_question_sheet_does_not_show_the_right_order(small):
    page = sheet(repo(small), REF, "questions")
    places = [page.index(words) for words in RIGHT["in-order"]]
    assert places != sorted(places)


def test_the_question_sheet_is_the_same_each_time(small):
    assert sheet(repo(small), REF, "questions") == sheet(repo(small), REF, "questions")


def test_the_question_sheet_shows_the_whole_analogy(small):
    page = sheet(repo(small), REF, "questions")
    assert "Everyday picture: A slide that gets steeper" in page
    assert "- the slope: the speed" in page
    assert "Where the picture stops working: A slide ends" in page


def test_the_question_sheet_says_which_formulas_a_learner_does_not_see(small):
    small.step("how-far")["exercise"] = {
        "type": "explore",
        "ask": "Move the clock until the stone has fallen 45 metres.",
        "controls": [{"id": "t", "label": "Time", "unit": "s", "from": 0, "to": 5, "step": 0.5, "start": 1}],
        "values": {"d": "10*t^2/2"},
        "readouts": [{"label": "Distance", "value": "d", "unit": "m"}],
        "goal": "abs(d - 45) < 1",
        "solution": {"t": 3},
        "right": "Three seconds.",
        "otherwise": "Watch the distance.",
    }
    page = sheet(repo(small), REF, "questions")
    assert "Only for you, because learners see just the results: d = 10*t^2/2" in page


def test_the_source_sheet_puts_claims_next_to_what_the_source_says(small):
    page = sheet(repo(small), REF, "sources")
    assert "https://example.org/open-book" in page
    assert "Without air all things fall alike" in page
    assert "The distance grows with the square of the time." in page


def test_the_reading_sheet_shows_everything_a_learner_can_see(small):
    page = sheet(repo(small), REF, "reading")
    for words in ("Look down", "A slide ends", "You left out the one half.", "Falling with nothing in the way.", "Not without air."):
        assert words in page


def test_where_a_range_starts_is_part_of_what_was_reviewed(small):
    small.exercise("the-rule")["symbols"]["g"]["from"] = 3
    assert "from: 3" in sheet(repo(small), REF, "reading")
    review_everything(small)
    small.exercise("the-rule")["symbols"]["g"]["from"] = 4
    assert rules(small, "todo") == ["review/questions", "review/reading"]


def test_the_source_sheet_says_what_to_do_when_a_page_is_blocked(small):
    assert "another copy" in sheet(repo(small), REF, "sources")


# --- recording ------------------------------------------------------------------------------------


def test_a_lesson_starts_with_everything_still_to_do(small):
    assert state(repo(small), REF) == "checked"
    assert rules(small, "todo") == ["review/questions", "review/reading", "review/sources"]


def test_a_full_review_makes_a_lesson_ready(small):
    review_everything(small)
    assert [str(p) for p in check_lesson(repo(small), REF)] == []
    assert state(repo(small), REF) == "ready"


def test_a_wrong_answer_stands_until_the_exercise_or_the_answer_is_fixed(small):
    results = record(repo(small), REF, answers(small, **{"how-far": 39.2}), by="ai", on="2026-12-22")
    assert results["how-far"] is False and results["the-rule"] is True
    assert rules(small, "error") == ["review/wrong-answer"]
    assert state(repo(small), REF) == "draft"


def test_the_recorded_answer_is_marked_again_and_not_believed(small):
    review_everything(small)
    path = small.lesson_dir / "review.yaml"
    path.write_text(path.read_text().replace("answer: 19.6", "answer: 39.2"))
    assert rules(small, "error") == ["review/wrong-answer"]


@pytest.mark.parametrize("verdict", ["partly", "not-supported", "not-opened"])
def test_a_claim_that_its_source_does_not_support(small, verdict):
    sources = form(small, "sources")
    sources["evidence"] = {"fall": {"verdict": verdict, "note": "It says something else."}}
    record(repo(small), REF, sources, by="ai", on="2026-12-22")
    found = [p for p in check_lesson(repo(small), REF) if p.level == "error"]
    assert [p.rule for p in found] == ["review/source"]
    assert "It says something else." in found[0].message


def test_a_step_that_the_reader_wants_fixed(small):
    reading = form(small, "reading")
    reading["parts"] = {**dict.fromkeys(reading["parts"], {"verdict": "ok"}), "how-far": {"verdict": "fix", "note": "Unclear."}}
    record(repo(small), REF, reading, by="ai", on="2026-12-22")
    assert rules(small, "error") == ["review/reading"]


# --- a review counts only for what was reviewed ---------------------------------------------------


@pytest.mark.parametrize(
    ("change", "again"),
    [
        (lambda s: s.exercise("how-far").update(ask="How far does it fall in 2 seconds?"), ["review/questions", "review/reading"]),
        (lambda s: s.exercise("how-far").update(right="That is it."), ["review/reading"]),
        (lambda s: s.lesson["evidence"][0].update(says="Without air all things fall alike."), ["review/sources"]),
        (lambda s: s.lesson["recap"].pop(), ["review/reading", "review/sources"]),
        (lambda s: s.lesson["recap"].__setitem__(0, "Free fall is falling freely.[@fall]"), ["review/reading", "review/sources"]),
        (lambda s: s.figure("bridge.svg", (s.lesson_dir / "figures/bridge.svg").read_text().replace("150", "160")), ["review/reading"]),
    ],
)
def test_what_a_change_makes_old(small, change, again):
    small.lesson["recap"].append("Stones fall faster and faster.[@fall]")
    review_everything(small)
    change(small)
    assert rules(small, "todo") == again


def test_only_the_changed_exercise_is_asked_again(small):
    review_everything(small)
    small.exercise("how-far")["ask"] = "How far does it fall in 2 seconds?"
    page = sheet(repo(small), REF, "questions")
    assert "How far does it fall in 2 seconds?" in page
    assert "Which one lands first" not in page
    assert "Which one lands first" in sheet(repo(small), REF, "questions", everything=True)


def test_answers_to_an_old_sheet_are_refused(small):
    old = answers(small)
    small.exercise("which-first")["options"][0]["text"] = "They land together"
    with pytest.raises(RecordError, match="changed"):
        record(repo(small), REF, old, by="ai", on="2026-12-22")


def test_unknown_names_in_a_filled_sheet(small):
    filled = answers(small)
    filled["answers"]["how-fart"] = 3
    with pytest.raises(RecordError, match="how-far"):
        record(repo(small), REF, filled, by="ai", on="2026-12-22")


def test_an_answer_that_was_left_out(small):
    filled = answers(small)
    del filled["answers"]["how-far"]
    record(repo(small), REF, filled, by="ai", on="2026-12-22")
    assert "review/questions" in rules(small, "todo")


# --- flags and experts ----------------------------------------------------------------------------


def test_a_flag_is_cleared_with_a_reason(small):
    sentence = "An explosive needs fuel and an oxidiser."
    small.step("how-far")["text"] = f"{sentence}[@fall]"
    assert "safety/hazard" in rules(small, "flag")
    reading = form(small, "reading")
    reading["parts"] = dict.fromkeys(reading["parts"], {"verdict": "ok"})
    reading["cleared"] = [{"rule": "safety/hazard", "text": sentence, "reason": "A general fact from any school book."}]
    record(repo(small), REF, reading, by="ai", on="2026-12-22")
    assert rules(small, "flag") == []


def test_a_flag_needs_a_reason_to_be_cleared(small):
    reading = form(small, "reading")
    reading["cleared"] = [{"rule": "safety/hazard", "text": "Boom."}]
    with pytest.raises(RecordError, match="reason"):
        record(repo(small), REF, reading, by="ai", on="2026-12-22")


def test_some_subjects_wait_for_an_expert(small):
    small.subjects["subjects"][0]["expert_review"] = True
    review_everything(small)
    assert rules(small, "todo") == ["review/expert"]
    assert state(repo(small), REF) == "reviewed"
    expert = {"sheet": "expert", "lesson": REF, "seal": reviews.lesson_seal(repo(small), REF), "name": "Dr A. Reader", "role": "Physicist"}
    record(repo(small), REF, expert, by="person", on="2026-12-22")
    assert state(repo(small), REF) == "ready"
    small.lesson["recap"][0] = "Free fall is falling freely.[@fall]"
    assert "review/expert" in rules(small, "todo")


def test_an_expert_is_a_person(small):
    expert = {"sheet": "expert", "lesson": REF, "seal": reviews.lesson_seal(repo(small), REF), "name": "Nemwer", "role": "AI"}
    with pytest.raises(RecordError, match="person"):
        record(repo(small), REF, expert, by="ai", on="2026-12-22")


def test_a_lesson_with_mistakes_is_a_draft(small):
    small.exercise("how-far")["answer"] = 7
    assert state(repo(small), REF) == "draft"
