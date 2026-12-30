"""A second reader answers the exercises without seeing the answers, opens the sources and reads every step.

What they find counts only for the exact words they saw.
"""

import re

import pytest
import yaml

from nemwer import reviews, schema
from nemwer.checks import check_lesson, state
from nemwer.repo import Repo
from nemwer.reviews import KINDS, RecordError, lesson_seal, record, seal, seals, sheet, written

from conftest import write_yaml
from test_docs import with_all_types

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


def test_the_examples_on_the_question_sheet_show_the_shape_and_never_the_answer(small):
    with_all_types(small)
    steps = {step["id"]: step["exercise"] for step in small.lesson["steps"]}
    page = sheet(repo(small), REF, "questions")
    examples = {}
    for part in page.split("\n## ")[1:]:
        found = re.search(r"such as (\[.*\]|\{.*\})\.$", part, re.MULTILINE)
        if found:
            examples[part.split(":")[0]] = yaml.safe_load(found[1])
    assert set(examples) == set(steps) - {"number", "formula"}
    assert len(examples["predict"]) == len(steps["predict"]["items"])
    assert len(examples["order"]) == len(steps["order"]["items"])
    assert len(examples["label"]) == len(steps["label"]["places"])
    assert len(examples["sort"]) == len(steps["sort"]["groups"])
    assert set(examples["explore"]) == {control["id"] for control in steps["explore"]["controls"]}
    filled = form(small, "questions")
    for name, example in examples.items():
        filled["answers"] = {name: example}
        with pytest.raises(RecordError, match=name):
            record(repo(small), REF, filled, by="ai", on="2026-12-22")


def test_the_question_sheet_says_which_exercises_are_answered_already(small):
    said = "Another reader has already answered the exercise of this step."
    assert said not in sheet(repo(small), REF, "questions")
    review_everything(small)
    small.exercise("how-far")["ask"] = "How far does it fall in 2 seconds?"
    parts = sheet(repo(small), REF, "questions").split("\n## ")
    assert [part.split(":")[0] for part in parts if said in part] == [name for name in RIGHT if name != "how-far"]
    answered = next(part for part in parts if part.startswith("which-first"))
    assert "**Which one lands first without air?**" in answered and "The big stone" in answered
    assert "Answer with" not in answered


def test_a_note_to_a_question_can_hold_any_sign(small):
    page = sheet(repo(small), REF, "questions").split("```yaml\n")[-1].split("```")[0]
    page = page.replace("  how-far:\n", "  how-far: 19.6\n", 1)
    page = page.replace("  how-far: >-\n", "  how-far: >-\n      Metres: I guessed that, \"g\" is 9.8.\n")
    record(repo(small), REF, yaml.safe_load(page), by="ai", on="2026-12-22")
    [answer] = yaml.safe_load((small.lesson_dir / "review.yaml").read_text())["answers"]
    assert answer["note"] == 'Metres: I guessed that, "g" is 9.8.'


def test_the_question_sheet_shows_the_whole_analogy(small):
    page = sheet(repo(small), REF, "questions")
    assert "Everyday picture: A slide that gets steeper" in page
    assert "- the slope: the speed" in page
    assert "Where the picture stops working: A slide ends" in page


CLOCK = {
    "type": "explore",
    "ask": "Move the clock until the stone has fallen 45 metres.",
    "controls": [{"id": "t", "label": "Time", "unit": "s", "from": 0, "to": 5, "step": 0.5, "start": 1}],
    "values": {"d": "10*t^2/2"},
    "graph": {
        "alt": "The distance grows faster and faster.",
        "x": {"label": "Seconds", "from": 0, "to": 5},
        "y": {"label": "Metres", "from": 0, "to": 125},
        "curves": [{"label": "Stone", "y": "10*x^2/2"}, {"label": "Now", "y": "d"}],
        "points": [{"x": "t", "y": "d"}],
    },
    "readouts": [{"label": "Distance", "value": "d", "unit": "m"}, {"label": "Of the way", "value": "d/125", "as": "percent"}],
    "goal": "abs(d - 45) < 1",
    "solution": {"t": 3},
    "right": "Three seconds.",
    "wrong": [{"when": "t < 3", "say": "Not long enough."}, {"when": "t > 3", "say": "Too long."}],
}


def test_the_question_sheet_shows_what_a_learner_can_read_off(small):
    """A formula could be the answer to a later exercise, so the sheet has the numbers that appear on the screen."""
    small.step("how-far")["exercise"] = CLOCK
    step = sheet(repo(small), REF, "questions").split("## how-far")[1].split("\n## ")[0]
    assert "- 0 s: Distance 0 m, Of the way 0%\n- 0.5 s: Distance 1.25 m, Of the way 1%\n" in step
    assert "- 3 s: Distance 45 m, Of the way 36%\n" in step
    assert "Stone: 0 at 0, 1.25 at 0.5, 5 at 1, " in step and "Now: it moves with the controls" in step
    assert "t^2" not in step and "x^2" not in step


def test_the_question_sheet_says_which_formulas_a_learner_does_not_see(small):
    """Two controls have too many positions to list them all."""
    gravity = {"id": "g", "label": "Gravity", "from": 2, "to": 10, "step": 2, "start": 2}
    controls = [*CLOCK["controls"], gravity]
    small.step("how-far")["exercise"] = {**CLOCK, "controls": controls, "values": {"d": "g*t^2/2"}, "solution": {"t": 3, "g": 10}}
    page = sheet(repo(small), REF, "questions")
    assert "Only for you, because learners see just the results: d = g*t^2/2" in page
    assert "It shows Distance: d; Of the way: d/125 (as a percentage)." in page


def test_the_sheets_show_the_points_of_a_graph(small):
    """In a graph of data they are the picture, and the words under it rest on them."""
    points = [{"x": "1", "y": "5"}, {"x": "2", "y": "20", "label": "In water"}]
    stone = CLOCK["graph"]["curves"][:1]
    small.step("look-down")["visual"] = {**CLOCK["graph"], "type": "graph", "curves": stone, "points": points, "caption": "It speeds up.[@fall]"}
    questions, sources = (sheet(repo(small), REF, kind) for kind in ("questions", "sources"))
    assert "Points: (1, 5), In water (2, 20)." in questions and "x^2" not in questions
    assert "Curves: Stone: y = 10*x^2/2. Points: (1, 5), In water (2, 20).\n  > It speeds up. **(here)**" in sources


def test_a_graph_in_percent_is_described_as_it_is_drawn(small):
    chance = {"label": "Chance", "from": 0, "to": 1, "as": "percent"}
    points = [{"x": "1", "y": "0.5"}]
    small.step("look-down")["visual"] = {**CLOCK["graph"], "type": "graph", "y": chance, "curves": [{"label": "Stone", "y": "x/10"}], "points": points}
    page = sheet(repo(small), REF, "questions")
    assert "Chance from 0% to 100%." in page and "Points: (1, 50%)." in page


@pytest.mark.parametrize(("value", "drawn"), [(3.75e-33, "0%"), (0.00754, "0.8%"), (0.8213, "82.1%"), (1, "100%")])
def test_a_percentage_in_a_sheet_is_the_one_a_learner_sees(value, drawn):
    assert reviews._amount(value, "percent") == drawn


def test_the_question_sheet_shows_the_words_under_a_picture(small):
    """A learner reads them as well, and an exercise can need them."""
    small.step("look-down")["visual"]["caption"] = "The stone lands after 2 seconds.[@fall]"
    page = sheet(repo(small), REF, "questions")
    assert "The stone lands after 2 seconds.\n" in page


def test_the_source_sheet_puts_claims_next_to_what_the_source_says(small):
    page = sheet(repo(small), REF, "sources")
    assert "https://example.org/open-book" in page
    assert "Without air all things fall alike" in page
    assert "The distance grows with the square of the time." in page


def test_the_source_sheet_says_where_each_claim_stands(small):
    small.exercise("which-first")["options"][0]["say"] = "Yes. Weight makes no difference.[@fall]"
    small.exercise("how-far")["right"] = "Half of 9.8 times 4 is 19.6.[@fall]"
    small.exercise("how-far")["wrong"][0]["say"] = "You left out the one half.[@fall]"
    page = sheet(repo(small), REF, "sources")
    for place, context, claim in [
        ("`look-down`, text", "", "Drop a stone from a bridge. This is free fall. **(here)**"),
        (
            "`which-first`, about “Both together” in “Which one lands first without air?”",
            "Right answer: Both together",
            "Yes. Weight makes no difference. **(here)**",
        ),
        (
            "`how-far`, after the right answer to “How far does the stone fall in 2 seconds?”",
            "Right answer: 19.6 m",
            "Half of 9.8 times 4 is 19.6. **(here)**",
        ),
        (
            "`how-far`, about “39.2” in “How far does the stone fall in 2 seconds?”",
            "Right answer: 19.6 m",
            "You left out the one half. **(here)**",
        ),
        ("Recap", "", "Weight makes no difference without air. **(here)**"),
        ("Card `heavier`, answer to “Do heavy stones fall faster?”", "", "Not without air. **(here)**"),
    ]:
        assert f"{place}\n{f'  {context}\n' if context else ''}  > {claim}\n" in page + "\n", place


def test_the_source_sheet_shows_the_whole_question_around_a_claim(small):
    with_all_types(small)
    steps = {step["id"]: step["exercise"] for step in small.lesson["steps"]}
    spots = steps["spot"].get("lines") or steps["spot"]["places"]
    with_a_reply = {"choice": steps["choice"]["options"], "predict": steps["predict"]["items"], "sort": steps["sort"]["groups"][0]["items"], "spot": spots}
    for name, exercise in steps.items():
        part, field = (with_a_reply[name][0], "say") if name in with_a_reply else (exercise, "right")
        part[field] = f"The claim of {name}.[@fall]"
    page = sheet(repo(small), REF, "sources")
    context = {}
    for name in steps:
        before = page[: page.index(f"  > The claim of {name}.")]
        context[name] = before[before.rindex("\n- ") :].strip().splitlines()[1:]
    right = {name: lines[-1].strip().removeprefix("Right answer: ") for name, lines in context.items()}
    assert right["choice"] == next(option["text"] for option in steps["choice"]["options"] if option.get("correct"))
    assert context["predict"][0] == f"  Change: {steps['predict']['change']}"
    assert right["predict"] == f"Right answer, out of up, same and down: {steps['predict']['items'][0]['goes']}"
    assert right["number"] == f"{steps['number']['answer']:g} {steps['number']['unit']}"
    assert right["formula"] == steps["formula"]["answer"]
    assert right["fill"] == re.sub(r"\[\[(.+?)\]\]", r"\1", steps["fill"]["text"]).strip()
    first = [item["text"] if isinstance(item, dict) else item for item in steps["order"]["items"]]
    assert right["order"] == ", then ".join(first)
    assert right["sort"] == steps["sort"]["groups"][0]["name"]
    assert steps["label"]["places"][0]["name"] in right["label"]
    assert right["spot"] == next(line.get("text") or line["find"] for line in spots if line.get("correct"))
    assert right["explore"] == ", ".join(f"{name} = {value}" for name, value in steps["explore"]["solution"].items())


def test_the_source_sheet_shows_which_words_belong_to_another_source(small):
    small.lesson["evidence"].append({"id": "water", "source": "closed-paper", "where": "Page 3", "says": "Water is wet."})
    small.step("look-down")["text"] = "Stones fall.[@fall] Water is wet.[@water] Look down."
    page = sheet(repo(small), REF, "sources")
    assert "Stones fall. **(here)** Water is wet. **(other source: `water`)** Look down." in page
    assert "Stones fall. **(other source: `fall`)** Water is wet. **(here)** Look down." in page
    assert "back to the mark before it" in page
    # the other source is not always on the sheet: somebody may have checked it already
    assert "which is checked on its own" in page


@pytest.mark.parametrize(
    "words",
    [
        "One word that is too strong is enough",
        "a place that is wrong or that doesn't cover our whole summary",
        "Questions, guesses and comparisons with everyday things are not claims",
        "A general rule may be applied to the case in the lesson",
        "as certain as the more certain of the two",
        "When they need one, and this source doesn't say them either, write `partly` for it",
        "When a claim is worked out from the source, do the sum again",
        "a place in an original and one in its translation, reading one of them is enough",
        "What everybody knows needs no source",
        "a claim may build on a sentence before it that has its own mark",
        "A section includes its subsections",
        "exact words that differ",
        "or has been before",
        "The first link",
    ],
)
def test_the_source_sheet_says_how_to_judge(small, words):
    """Readers asked all of this, so that two of them come to the same verdict."""
    assert words in sheet(repo(small), REF, "sources")


def test_the_source_sheet_shows_what_a_caption_belongs_to(small):
    """The mark behind a caption covers the picture or the table above it, so the reader has to see that as well."""
    step = small.step("look-down")
    step["visual"]["caption"] = "It falls faster and faster.[@fall]"
    page = sheet(repo(small), REF, "sources")
    picture = f"Picture (`lessons/physics/drop-a-stone/figures/bridge.svg`): {step['visual']['alt']}"
    assert f"- `look-down`, visual\n  {picture}\n  > It falls faster and faster. **(here)**" in page
    step["visual"] = {"type": "table", "columns": ["Stone", "Time"], "rows": [["Big", "2 s.[@fall]"], ["Small", "2 s"]], "caption": "Both land together.[@fall]"}
    page = sheet(repo(small), REF, "sources")
    table = "Table: Stone | Time; Big | 2 s.; Small | 2 s"
    assert f"- `look-down`, visual\n  {table}\n  > Both land together. **(here)**" in page
    assert f"- `look-down`, visual\n  {table}\n  > 2 s. **(here)**" in page


@pytest.mark.parametrize("kind", ["sources", "reading"])
def test_the_example_on_a_sheet_can_be_copied_into_its_form(small, kind):
    page = sheet(repo(small), REF, kind)
    example, blank = (yaml.safe_load(part.split("```")[0]) for part in page.split("```yaml\n")[-2:])
    [facts] = example.values()
    [field] = set(blank) - {"sheet", "lesson", "seals"}
    assert all(set(empty) == set(facts) == {"verdict", "note"} for empty in blank[field].values())


def test_where_a_claim_stands_does_not_change_its_seal(small):
    review_everything(small)
    small.step("look-down")["id"] = "from-the-bridge"
    assert rules(small, "todo") == ["review/reading"]


def test_the_reading_sheet_shows_everything_a_learner_can_see(small):
    page = sheet(repo(small), REF, "reading")
    for words in ("Look down", "A slide ends", "You left out the one half.", "Falling with nothing in the way.", "Not without air."):
        assert words in page


def test_the_reading_sheet_says_who_the_lesson_is_for(small):
    page = sheet(repo(small), REF, "reading")
    assert "It is made for somebody without any training in physics." in page
    small.unit["concepts"][1].update(level="advanced", needs=["speed", "biology/cell"])
    page = sheet(repo(small), REF, "reading")
    assert "It is made for students in the later years of a physics degree. Lessons before it explain: cell (biology)." in page


@pytest.mark.parametrize(
    "words",
    [
        "The app mixes",
        "`tolerance`",
        "top folder",
        "the reply to their own answer",
        "try again",
        "reply to each item",
        "still picture",
        "percentages to one decimal place",
        "The reply comes after a tap on “Check”",
        "comes before `above` and `below`",
        "the first two",
    ],
)
def test_the_reading_sheet_explains_what_a_reader_can_not_know(small, words):
    """How the app shows and marks an exercise, and what the names of the fields mean. Readers had to guess all of this."""
    assert words in sheet(repo(small), REF, "reading").split("\n## ")[0]


def test_the_reading_sheet_explains_the_names_of_ideas_when_there_are_some(small):
    """Four readers looked for fields that none of their parts had."""

    def intro():
        return sheet(repo(small), REF, "reading").split("\n## ")[0]

    assert "`about` and `concept` name" in intro() and "one of the ideas above" in intro() and "the nearest one is fine" in intro()
    assert "`mixes_up`" not in intro()
    small.exercise("how-far")["wrong"][0]["mixes_up"] = "speed"
    assert "`mixes_up`" in intro()
    review_everything(small)
    small.exercise("how-far")["wrong"][0]["say"] = "Not that far."
    assert "`about` names" in intro() and "`concept`" not in intro(), "only what stands in the parts that are left"


def test_the_question_sheet_says_that_some_questions_are_answered_already(small):
    assert "already answered" not in sheet(repo(small), REF, "questions").split("\n## ")[0]
    record(repo(small), REF, answers(small), by="ai", on="2026-12-24")
    small.exercise("how-far")["ask"] = "How far does it fall in two seconds, in metres?"
    assert "already answered" in sheet(repo(small), REF, "questions").split("\n## ")[0]


def test_the_reading_sheet_explains_the_marks_of_a_step_when_there_are_some(small):
    marks = ("`(challenge)`", "`(unsettled)`", "`uncited`")
    assert not any(mark in sheet(repo(small), REF, "reading") for mark in marks)
    small.step("the-rule").update(challenge=True, uncited="It only uses the step before.")
    small.step("how-far")["unsettled"] = True
    assert all(mark in sheet(repo(small), REF, "reading").split("\n## ")[0] for mark in marks)


def test_the_reading_sheet_says_what_belongs_to_the_part_that_is_no_step(small):
    page = sheet(repo(small), REF, "reading")
    intro = page.split("\n## lesson\n")[1].split("```")[0]
    assert "not a step" in intro and "recap" in intro


def test_the_reading_sheet_shows_what_the_sources_say(small):
    page = sheet(repo(small), REF, "reading")
    assert "- `fall`: Without air all things fall alike, and the distance is half g times the time squared. (Open Book, 2020)" in page


def test_the_reading_sheet_says_where_a_drawing_is(small):
    assert "file: lessons/physics/drop-a-stone/figures/bridge.svg" in sheet(repo(small), REF, "reading")


def test_the_reading_sheet_describes_a_3d_model(small):
    small.step("how-far")["visual"] = {"type": "model", "model": "blue-ibis", "animation": "nod"}
    write_yaml(
        small.root / "assets" / "models" / "blue-ibis" / "model.yaml",
        {
            "format": "model/1",
            "id": "blue-ibis",
            "title": "A blue ibis",
            "kind": "character",
            "alt": "A bird with a long curved beak.",
            "animations": {"nod": "The bird nods twice."},
            "licence": "CC-BY-SA-4.0",
            "made_by": "Nemwer",
            "made_with": "Blender",
        },
    )
    page = sheet(repo(small), REF, "reading")
    assert "3D model (picture: `assets/models/blue-ibis/poster.webp`): A bird with a long curved beak. It moves: The bird nods twice." in page
    # both readers of a caption about the end of a movement asked what somebody sees who doesn't open the model
    assert "until they open the model" in page


def test_the_reading_sheet_speaks_of_flags_only_when_there_are_some(small):
    assert "cleared" not in sheet(repo(small), REF, "reading")
    small.step("how-far")["text"] = "An explosive needs fuel and an oxidiser.[@fall]"
    page = sheet(repo(small), REF, "reading")
    assert "safety/hazard" in page and "cleared" in page


def test_a_reader_of_a_few_parts_still_sees_the_others(small):
    review_everything(small)
    small.exercise("how-far")["right"] = "That is it."
    page = sheet(repo(small), REF, "reading")
    assert "## how-far\n" in page and "## which-first (checked before, " in page
    assert "Everyday picture: A slide that gets steeper" in page and "Where the picture stops working: A slide ends" in page
    assert "Now drop a big stone and a small one together." in page
    assert "which-first" not in page.split("## Your answers")[1]
    assert "Weight makes no difference." not in page


def test_a_reader_of_a_few_parts_can_tell_which_words_came_before(small):
    """A new word is often explained by a picture, a question or the word list, and not by the text."""
    small.lesson["steps"][0]["visual"]["caption"] = "The bridge over the river."
    review_everything(small)
    small.exercise("how-far")["right"] = "That is it."
    page = sheet(repo(small), REF, "reading")
    first = page.split("## look-down (checked before, ")[1].split("\n## ")[0]
    assert "A stone falls from a bridge towards the water." in first and "The bridge over the river." in first
    later = page.split("## which-first (checked before, ")[1].split("\n## ")[0]
    assert "Which one lands first without air?" in later and "The big stone" in later
    words = page.split("## The word list (checked before, ")[1].split("\n## ")[0]
    assert "*free fall*: Falling with nothing in the way." in words
    small.lesson["recap"][0] = "Something else to remember."  # now the word list is on the sheet as part of the lesson
    assert "## The word list (checked before, " not in sheet(repo(small), REF, "reading")


def test_the_reading_sheet_asks_no_question_of_an_earlier_step(small):
    with_all_types(small)
    repo(small)
    reading = form(small, "reading")
    reading["parts"] = dict.fromkeys(reading["parts"], {"verdict": "ok"})
    record(repo(small), REF, reading, by="ai", on="2026-12-22")
    small.lesson["recap"][0] = "Something else to remember."
    page = sheet(repo(small), REF, "reading")
    for step in small.lesson["steps"]:
        assert f"## {step['id']} (checked before, " in page
        assert f"**{step['exercise']['ask']}**" in page
    assert "Answer with" not in page
    assert page.count("Answer with") < sheet(repo(small), REF, "questions").count("Answer with") == len(small.lesson["steps"])


def test_a_small_remark_does_not_need_a_fix(small):
    reading = form(small, "reading")
    reading["parts"] = {**dict.fromkeys(reading["parts"], {"verdict": "ok"}), "how-far": {"verdict": "ok", "note": "Lovely."}}
    record(repo(small), REF, reading, by="ai", on="2026-12-22")
    assert "review/reading" not in rules(small, "todo") + rules(small, "error")
    assert "Everything else is `ok`, also when you have an idea for better words" in sheet(repo(small), REF, "reading", everything=True)


def test_where_a_range_starts_is_part_of_what_was_reviewed(small):
    small.exercise("the-rule")["symbols"]["g"]["from"] = 3
    assert "from: 3" in sheet(repo(small), REF, "reading")
    review_everything(small)
    small.exercise("the-rule")["symbols"]["g"]["from"] = 4
    assert rules(small, "todo") == ["review/questions", "review/reading"]


@pytest.mark.parametrize(
    "words",
    [
        "says the right answer outright",
        "nobody draws a wrong conclusion",
        "judge the one that has to change",
        "When that one has no line in the form",
        "can stay empty",
    ],
)
def test_the_reading_sheet_says_where_a_fix_belongs(small, words):
    """A usual simplification, and a slip in one step that hurts another: readers had to guess what to do with them."""
    assert words in sheet(repo(small), REF, "reading").split("## Your answers")[1]


@pytest.mark.parametrize("words", ["The same room, in proportion", "reads that something is missing"])
def test_the_reading_sheet_says_which_reply_a_learner_gets(small, words):
    assert words in sheet(repo(small), REF, "reading").split("## Your answers")[0]


@pytest.mark.parametrize("words", ["connector", "another copy", "quotes the whole passage", "stays denied", "not-opened"])
def test_the_source_sheet_says_what_to_do_when_a_page_is_blocked(small, words):
    """On many machines most sites are blocked, and one reader even found the connector refused."""
    assert words in sheet(repo(small), REF, "sources")


@pytest.mark.parametrize("kind", ["questions", "sources", "reading"])
def test_a_sheet_says_which_lines_of_the_form_stay_as_they_are(small, kind):
    before, _, _ = sheet(repo(small), REF, kind).rpartition("```yaml\n")
    assert "`seals`" in before.split("## Your answers")[1]
    # everybody can read review.yaml on GitHub
    assert "Notes are published" in before


# --- recording ------------------------------------------------------------------------------------


def test_a_lesson_starts_with_everything_still_to_do(small):
    assert state(repo(small), REF) == "checked"
    assert rules(small, "todo") == ["review/questions", "review/reading", "review/sources"]


def test_a_full_review_makes_a_lesson_ready(small):
    review_everything(small)
    assert [str(p) for p in check_lesson(repo(small), REF) if p.level != "warning"] == []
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
        (lambda s: s.step("how-far").update(uncited="It follows from the rule."), ["review/reading"]),
        (lambda s: s.lesson["evidence"][0].update(says="Without air all things fall alike."), ["review/sources"]),
        (lambda s: s.lesson["recap"].pop(), ["review/reading", "review/sources"]),
        (lambda s: s.lesson["recap"].__setitem__(0, "Free fall is falling freely.[@fall]"), ["review/reading", "review/sources"]),
        (lambda s: s.figure("bridge.svg", (s.lesson_dir / "figures/bridge.svg").read_text().replace("150", "160")), ["review/reading"]),
        # the caption cites a source for what the table says
        (lambda s: s.step("the-rule")["visual"]["rows"].__setitem__(0, ["Big", "3 s"]), ["review/questions", "review/reading", "review/sources"]),
    ],
)
def test_what_a_change_makes_old(small, change, again):
    small.lesson["recap"].append("Stones fall faster and faster.[@fall]")
    small.step("the-rule")["visual"] = {"type": "table", "columns": ["Stone", "Time"], "rows": [["Big", "2 s"]], "caption": "It lands.[@fall]"}
    review_everything(small)
    change(small)
    assert rules(small, "todo") == again


def test_what_no_reader_sees_makes_no_review_old(small):
    review_everything(small)
    assert small.exercise("how-far")["check"] != "19.6"
    small.exercise("how-far")["check"] = "19.6"
    assert rules(small, "todo") == []


def test_a_new_field_of_the_format_makes_no_review_old():
    """A field that nobody has filled in says nothing, so it is not in the seal."""

    class NewTable(schema.Table):
        footnotes: list[str] = []
        wide: bool = False

    table = {"type": "table", "columns": ["Stone", "Time"], "rows": [["Big", "2 s"]]}
    assert written(NewTable(**table)) == written(schema.Table(**table)) == table


def test_seals_stay_the_same(small):
    """All reviews of all lessons hang on these values. A new value means that everything has to be read again.

    So change one only when the old reviews really miss something, and never because of other words on a sheet.
    """
    small.step("look-down")["visual"]["caption"] = "It falls faster and faster.[@fall]"
    small.exercise("which-first")["options"][0]["say"] = "Yes. Weight makes no difference.[@fall]"
    full = repo(small)
    lesson = full.lesson(REF).model
    assert {kind: seal(seals(full, REF, lesson, kind)) for kind in KINDS} == {
        "questions": "2e8bcd9b941c",
        "sources": "05a88f068cff",
        "reading": "78e7ac656a65",
    }
    assert lesson_seal(full, REF) == "d6cb6859f9dd"


def test_only_the_changed_exercise_is_asked_again(small):
    review_everything(small)
    small.exercise("how-far")["ask"] = "How far does it fall in 2 seconds?"
    page = sheet(repo(small), REF, "questions")
    assert "How far does it fall in 2 seconds?" in page and page.count("Answer with") == 1
    assert list(form(small, "questions")["answers"]) == ["how-far"]
    assert sheet(repo(small), REF, "questions", everything=True).count("Answer with") == len(RIGHT)


def test_answers_to_an_old_sheet_are_refused(small):
    old = answers(small)
    small.exercise("which-first")["options"][0]["text"] = "They land together"
    with pytest.raises(RecordError, match="changed"):
        record(repo(small), REF, old, by="ai", on="2026-12-22")


def test_a_seal_that_looks_like_a_number_can_be_read_again(small, monkeypatch):
    monkeypatch.setattr(reviews, "seal", lambda *parts: "0329e6418738")
    record(repo(small), REF, answers(small), by="ai", on="2026-12-22")
    assert not repo(small).review(REF).problems
    assert "review/questions" not in rules(small, "todo")


def test_reviews_that_can_not_be_read_are_never_written_over(small):
    """Otherwise one slip in the file would throw away the work of every reader."""
    review_everything(small)
    file = small.root / "lessons" / REF / "review.yaml"
    broken = file.read_text().replace("by: ai", "by: nobody", 1)
    file.write_text(broken)
    with pytest.raises(RecordError, match=r"review\.yaml.*line \d+"):
        record(repo(small), REF, answers(small), by="ai", on="2026-12-22")
    assert file.read_text() == broken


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


@pytest.mark.parametrize("how", ["evidence", "adapted_from", "credit"])
def test_a_source_with_person_check_waits_for_a_person(small, how):
    small.source("checked-book", use="adapt", licence="CC-BY-4.0", ai_terms="allowed-noncommercial", kind="textbook", person_check=True)
    if how == "evidence":
        small.lesson["evidence"][0]["source"] = "checked-book"
    elif how == "adapted_from":
        small.lesson["adapted_from"] = [{"source": "checked-book", "parts": "Chapter 1", "changes": "Rewritten"}]
    else:
        small.step("look-down")["visual"]["credit"] = {"source": "checked-book", "changes": "Redrawn"}
    review_everything(small)
    found = [p for p in check_lesson(repo(small), REF) if p.level == "todo"]
    assert [p.rule for p in found] == ["review/expert"]
    assert "checked-book" in found[0].message
    assert state(repo(small), REF) == "reviewed"
    expert = {"sheet": "expert", "lesson": REF, "seal": reviews.lesson_seal(repo(small), REF), "name": "Dr A. Reader", "role": "Biochemist"}
    with pytest.raises(RecordError, match="person"):
        record(repo(small), REF, expert, by="ai", on="2026-12-24")
    record(repo(small), REF, expert, by="person", on="2026-12-24")
    assert state(repo(small), REF) == "ready"
    small.lesson["recap"][0] = "Free fall is falling freely.[@fall]"
    assert "review/expert" in rules(small, "todo")


def test_a_lesson_with_mistakes_is_a_draft(small):
    small.exercise("how-far")["answer"] = 7
    assert state(repo(small), REF) == "draft"
