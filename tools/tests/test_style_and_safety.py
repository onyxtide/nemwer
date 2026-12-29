"""What a lesson leaves out, and what makes it hard to use for somebody."""

import pytest


def words_in_short_sentences(count: int) -> str:
    """So that only the number of words is wrong, not the length of a sentence."""
    whole, rest = divmod(count, 10)
    sentences = ["Stone falls and falls and falls until it lands down."] * whole
    return " ".join([*sentences, *(["Stop."] * rest)])


def flagged(small, words, step="how-far"):
    small.step(step)["text"] = f"{words}[@fall]"
    return [p.rule for p in small.problems("flag")]


@pytest.mark.parametrize(
    "words",
    [
        "Adults take 500 mg every 6 hours.",
        "The usual dose is 5 mg/kg per day.",
        "Give two tablets twice daily.",
        "Inject 0.3 mL into the thigh.",
        "Start with 10 units before each meal.",
    ],
)
def test_doses(small, words):
    assert flagged(small, words) == ["safety/dose"]


@pytest.mark.parametrize(
    "words",
    [
        "You should stop taking this drug.",
        "If you have chest pain, lie down.",
        "Ask your doctor for this test.",
        "Treat your fever with rest.",
    ],
)
def test_medical_advice(small, words):
    assert flagged(small, words) == ["safety/medical-advice"]


@pytest.mark.parametrize(
    "words",
    [
        "You should invest in this fund.",
        "Buy shares when the price falls.",
        "You can sue your landlord for this.",
    ],
)
def test_money_and_law(small, words):
    assert flagged(small, words) == ["safety/money-law-advice"]


@pytest.mark.parametrize(
    "words",
    [
        "Try this at home with a battery.",
        "Mix 10 ml of acid with the powder.",
        "Heat the flask to 80 degrees and stir.",
        "Make a cut below the rib and pull the skin back.",
        "Incubate the plates overnight.",
    ],
)
def test_instructions_for_experiments_and_operations(small, words):
    assert flagged(small, words) == ["safety/instructions"]


@pytest.mark.parametrize(
    "words",
    [
        "This is how nerve agents are made.",
        "The enrichment of uranium to weapons grade needs centrifuges.",
        "An explosive needs fuel and an oxidiser.",
        "The synthesis route of methamphetamine starts here.",
        "Making a virus more transmissible is called gain of function.",
    ],
)
def test_hazardous_topics(small, words):
    assert flagged(small, words) == ["safety/hazard"]


@pytest.mark.parametrize(
    "words",
    [
        "The heart pumps blood through the lungs.",
        "Aspirin blocks an enzyme called cyclooxygenase.",
        "A tablet dissolves in the stomach.",
        "The ball weighs 500 g and falls for 2 seconds.",
        "Heat flows from the hot side to the cold side.",
        "A cut in the DNA strand is repaired within hours.",
        "Doctors measure blood pressure with a cuff.",
        "If you have two apples and eat one, one is left.",
        "Mixing two gases raises their entropy.",
        "The law of large numbers needs many trials.",
    ],
)
def test_ordinary_teaching_is_not_flagged(small, words):
    assert flagged(small, words) == []


def test_the_screen_also_reads_feedback_and_options(small):
    small.exercise("which-first")["options"][1]["say"] = "Take 500 mg every 6 hours instead."
    assert [p.rule for p in small.problems("flag")] == ["safety/dose"]


def test_a_step_that_is_too_long(small):
    small.step("how-far")["text"] = f"{words_in_short_sentences(61)}[@fall]"
    assert [p.rule for p in small.problems()] == ["style/long"]
    assert small.problems()[0].level == "warning"
    small.step("how-far")["text"] = f"{words_in_short_sentences(91)}[@fall]"
    assert [(p.rule, p.level) for p in small.problems()] == [("style/too-long", "error")]


def test_feedback_that_is_too_long(small):
    small.exercise("which-first")["options"][1]["say"] = words_in_short_sentences(61)
    assert small.rules() == ["style/too-long"]


def test_a_lesson_needs_four_exercises_of_three_kinds(small):
    del small.step("in-order")["exercise"]
    same = small.step("which-first").pop("exercise")
    assert small.rules() == ["style/few-exercises"]
    for name in ("how-far", "which-first", "in-order", "what-changes"):
        small.step(name)["exercise"] = same
    assert small.rules() == ["style/few-kinds"]


def test_no_type_fills_more_than_a_quarter_and_none_comes_twice_in_a_row(small):
    choice = small.exercise("which-first")
    small.step("in-order")["exercise"] = choice
    assert small.rules() == ["style/same-again"]
    small.step("the-rule")["exercise"] = choice
    assert small.rules() == ["style/one-kind", "style/same-again"]


def test_a_long_lesson_has_five_types_and_a_puzzle_with_words(small):
    """Eight exercises: twice the same four types, none of them with words."""
    first = small.lesson["steps"].index(small.step("how-far"))
    four = [step for step in small.lesson["steps"][first:] if step["exercise"]["type"] != "order"]
    small.lesson["steps"][first:] = [{**step, "id": f"{step['id']}-{n}"} for n in range(2) for step in four]
    assert small.rules() == ["style/few-kinds", "style/no-words"]


def test_something_in_a_lesson_should_move(small):
    assert [p.level for p in small.problems(rule="style/nothing-to-move")] == ["warning"]
    small.step("in-order")["exercise"] = {
        "type": "explore",
        "ask": "Move the clock until the stone has fallen 45 metres.",
        "hints": ["Move the clock and watch the number."],
        "controls": [{"id": "t", "label": "Time", "unit": "s", "from": 0, "to": 5, "step": 0.5, "start": 1}],
        "values": {"d": "10*t^2/2"},
        "readouts": [{"label": "Distance", "value": "d", "unit": "m"}],
        "goal": "abs(d - 45) < 1",
        "solution": {"t": 3},
        "right": "Three seconds.",
        "wrong": [{"when": "t < 3", "say": "Not long enough."}, {"when": "t > 3", "say": "Too long."}],
    }
    assert small.problems() == [] == small.problems(rule="style/nothing-to-move")


def test_an_optional_challenge_does_not_count_as_one_of_the_four(small):
    small.step("the-rule")["challenge"] = True
    assert small.rules() == []
    small.step("what-changes").pop("exercise")
    assert small.rules() == ["style/few-exercises"]


def test_only_one_challenge_and_only_at_the_end(small):
    small.step("how-far")["challenge"] = True
    assert "style/challenge" in small.rules()


def test_a_challenge_needs_an_exercise(small):
    small.lesson["steps"].append(
        {"id": "extra", "title": "Extra", "text": "Think about it.[@fall]", "challenge": True}
    )
    assert small.rules() == ["style/challenge"]


def test_an_easy_lesson_needs_an_everyday_analogy(small):
    del small.step("look-down")["analogy"]
    assert small.rules() == ["style/no-analogy"]
    for concept in small.unit["concepts"]:
        concept["level"] = "expert"
    assert [(p.level, p.rule) for p in small.problems()] == [("warning", "style/no-analogy")]


def test_the_right_option_must_not_stand_out_by_its_length(small):
    small.exercise("which-first")["options"][0]["text"] = (
        "Both of them together, because weight cancels out when there is no air"
    )
    assert [p.rule for p in small.problems("warning")] == ["style/longest-is-right"]


@pytest.mark.parametrize("words", ["All of the above", "None of these"])
def test_options_that_point_at_other_options(small, words):
    small.exercise("which-first")["options"][2]["text"] = words
    assert small.rules() == ["style/all-of-the-above"]


@pytest.mark.parametrize(
    "words",
    ["Look at the red line.", "The green one falls faster.", "The stone shown in blue is heavier."],
)
def test_colour_alone(small, words):
    small.step("how-far")["text"] = f"{words}[@fall]"
    assert [p.rule for p in small.problems("warning")] == ["access/colour-only"]


def test_colours_as_facts_are_fine(small):
    small.step("how-far")["text"] = "Copper burns with a green flame, and the sky is blue.[@fall]"
    assert small.problems() == []


@pytest.mark.parametrize("words", ["In this lesson we will delve into falling.", "Simply square the time.", "Obviously it falls."])
def test_worn_out_phrases(small, words):
    small.step("how-far")["text"] = f"{words}[@fall]"
    assert {p.rule for p in small.problems("warning")} == {"style/phrase"}


def test_very_long_sentences(small):
    small.step("how-far")["text"] = " ".join(["stone"] * 36) + ".[@fall]"
    assert [p.rule for p in small.problems("warning")] == ["style/long-sentence"]
