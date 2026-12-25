"""An answer is worked out a second time, on another road, before a learner is told it is right."""

import pytest


def test_an_answer_that_differs_from_its_check(small):
    small.exercise("how-far")["answer"] = 39.2
    small.exercise("how-far")["wrong"][0]["answer"] = 19.6
    problems = small.problems("error")
    assert [p.rule for p in problems] == ["answer/check"]
    assert "19.6" in problems[0].message


def test_a_check_with_the_wrong_kind_of_unit(small):
    small.exercise("how-far")["check"] = "g*t"
    problems = small.problems("error")
    assert [p.rule for p in problems] == ["answer/units"]


def test_units_are_converted(small):
    exercise = small.exercise("how-far")
    exercise.update(answer=1960, unit="cm", tolerance=1)
    assert small.rules() == []


def test_a_percentage(small):
    exercise = small.exercise("how-far")
    exercise.update(answer=36, unit="%", tolerance=0.5, check="0.6^2", given={}, wrong=[{"answer": 60, "say": "Square it."}, {"answer": 0.36, "say": "That is not yet in percent."}])
    assert small.rules() == []
    exercise["check"] = "0.7^2"
    assert small.rules() == ["answer/check"]


def test_a_number_without_a_check_needs_a_source_for_it(small):
    exercise = small.exercise("how-far")
    del exercise["check"], exercise["given"]
    assert small.rules() == ["answer/no-check"]
    exercise["from"] = "fall"
    assert small.rules() == []
    exercise["from"] = "nothing"
    assert small.rules() == ["cite/unknown-evidence"]


def test_a_listed_mistake_that_would_count_as_right(small):
    small.exercise("how-far")["wrong"][0]["answer"] = 19.65
    assert small.rules() == ["answer/wrong-is-right"]


def test_a_relative_tolerance(small):
    exercise = small.exercise("how-far")
    exercise["tolerance"] = "5%"
    exercise["wrong"][0]["answer"] = 20
    assert small.rules() == ["answer/wrong-is-right"]
    exercise["wrong"][0]["answer"] = 21
    assert small.rules() == []


def test_a_formula_that_differs_from_its_check(small):
    small.exercise("the-rule")["answer"] = "g*t^2/3"
    assert small.rules() == ["answer/check"]


def test_a_formula_written_like_the_answer_is_no_check(small):
    small.exercise("the-rule")["check"] = "g*t^2/2"
    assert small.rules() == ["answer/same-road"]


def test_a_check_can_be_a_condition_on_the_answer(small):
    exercise = small.exercise("the-rule")
    exercise["check"] = "diff(answer, t) == g*t"
    assert small.rules() == []
    exercise["check"] = "diff(answer, t) == 2*g*t"
    assert small.rules() == ["answer/check"]


def test_a_symbol_that_is_not_explained(small):
    small.exercise("the-rule")["answer"] = "g*s^2/2"
    problems = small.problems("error")
    assert problems[0].rule == "answer/formula"
    assert "“s”" in problems[0].message


def test_a_wrong_formula_that_equals_the_right_one(small):
    small.exercise("the-rule")["wrong"][0]["answer"] = "0.5*g*t*t"
    assert small.rules() == ["answer/wrong-is-right"]


def test_a_formula_that_cannot_be_read(small):
    small.exercise("the-rule")["answer"] = "g*t^^2"
    assert "answer/formula" in small.rules()


@pytest.mark.parametrize(
    ("right", "rule"),
    [([], "answer/none-right"), ([0, 1], "answer/one-right")],
)
def test_a_choice_with_the_wrong_number_of_right_options(small, right, rule):
    for n, option in enumerate(small.exercise("which-first")["options"]):
        option.pop("correct", None)
        if n in right:
            option["correct"] = True
    assert small.rules() == [rule]


def test_several_right_options_when_the_learner_picks_many(small):
    exercise = small.exercise("which-first")
    exercise["pick"] = "many"
    exercise["options"][1]["correct"] = True
    assert small.rules() == []


def test_two_options_with_the_same_words(small):
    small.exercise("which-first")["options"][2]["text"] = "The  big stone"
    assert small.rules() == ["answer/twice"]


def test_the_check_of_an_option_must_agree_with_its_mark(small):
    options = small.exercise("which-first")["options"]
    options[0]["check"] = "2 + 2 == 4"
    options[1]["check"] = "2 + 2 == 5"
    assert small.rules() == []
    options[1]["check"] = "sin(x)^2 + cos(x)^2 == 1"
    assert small.rules() == ["answer/check"]


def test_a_prediction_against_its_numbers(small):
    item = small.exercise("what-changes")["items"][0]
    item["check"] = {"before": "sqrt(2*10/9.8)", "after": "sqrt(2*10/1.6)"}
    assert small.rules() == []
    item["goes"] = "down"
    assert small.rules() == ["answer/check"]


def test_an_order_against_its_values(small):
    small.exercise("in-order")["items"] = [
        {"text": "Top mark", "value": 1},
        {"text": "Middle mark", "value": 2, "say": "Later than the top."},
        {"text": "Bottom mark", "value": 1.5, "say": "Later than the middle."},
    ]
    assert small.rules() == ["answer/order"]
    small.exercise("in-order")["items"][2]["value"] = 3
    assert small.rules() == []


FILL = {
    "type": "fill",
    "ask": "Complete the sentence.",
    "hints": ["Think of a stone."],
    "text": "A stone falls [[faster]] and [[faster]] until it [[lands]].",
    "extra": ["slower"],
    "right": "Falling speeds it up.",
    "wrong": [
        {"tile": "slower", "gap": "faster", "say": "Gravity speeds it up."},
        {"gap": "faster", "say": "Landing comes at the end."},
        {"gap": "lands", "say": "This gap is where the fall ends."},
    ],
}


def test_a_fill_text(small):
    small.step("in-order")["exercise"] = dict(FILL)
    assert small.rules() == []


@pytest.mark.parametrize(
    ("change", "rule"),
    [
        ({"text": "A stone falls faster."}, "answer/no-gap"),
        ({"extra": ["Lands"]}, "answer/twice"),
        ({"wrong": [{"tile": "sideways", "gap": "lands", "say": "No."}]}, "answer/unknown-tile"),
    ],
)
def test_slips_in_a_fill_text(small, change, rule):
    small.step("in-order")["exercise"] = {**FILL, **change}
    assert rule in small.rules()


SORT = {
    "type": "sort",
    "ask": "What pushes and what pulls?",
    "hints": ["Where does the push come from?"],
    "groups": [
        {"name": "Pushes", "items": [{"text": "Wind", "say": "Air pushes."}]},
        {"name": "Pulls", "items": [{"text": "Gravity", "say": "It pulls."}, {"text": "A rope", "say": "It pulls."}]},
    ],
}


def test_an_item_in_two_groups(small):
    small.step("in-order")["exercise"] = SORT
    assert small.rules() == []
    groups = [SORT["groups"][0], {"name": "Pulls", "items": [{"text": "Wind", "say": "It pulls."}]}]
    small.step("in-order")["exercise"] = {**SORT, "groups": groups}
    assert small.rules() == ["answer/twice"]


SPOT = {
    "type": "spot",
    "ask": "Tap the line that is wrong.",
    "hints": ["Check each line on its own."],
    "lines": [
        {"text": "$2 + 2 = 4$", "check": "2 + 2 == 4", "say": "This holds."},
        {"text": "$2 + 3 = 6$", "correct": True, "check": "2 + 3 == 6", "say": "Yes, it is 5."},
    ],
}


def test_the_wrong_line_must_really_be_wrong(small):
    small.step("in-order")["exercise"] = SPOT
    assert small.rules() == []
    lines = [SPOT["lines"][0], {**SPOT["lines"][1], "check": "2 + 3 == 5"}]
    small.step("in-order")["exercise"] = {**SPOT, "lines": lines}
    assert small.rules() == ["answer/check"]


EXPLORE = {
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


def explore(small, **change):
    small.step("in-order")["exercise"] = {**EXPLORE, **change}
    return small.rules()


def test_an_explore_goal(small):
    assert explore(small) == []


def test_a_goal_that_its_solution_misses(small):
    assert explore(small, solution={"t": 2}) == ["answer/goal"]


def test_a_goal_that_is_met_before_the_learner_moves(small):
    controls = [{**EXPLORE["controls"][0], "start": 3}]
    assert explore(small, controls=controls) == ["answer/goal-at-start"]


def test_a_solution_that_the_control_cannot_reach(small):
    controls = [{**EXPLORE["controls"][0], "step": 2}]
    assert explore(small, controls=controls, solution={"t": 3}) == ["answer/reach"]
    assert explore(small, solution={"t": 9}) == ["answer/reach"]


def test_a_goal_with_an_unknown_name(small):
    assert explore(small, goal="speed > 3") == ["answer/formula"]


def test_a_goal_must_be_a_condition(small):
    assert explore(small, goal="d - 45") == ["answer/goal"]


def test_values_can_use_earlier_values(small):
    assert explore(small, values={"s": "t^2", "d": "10*s/2"}) == []


# --- a reply for each wrong answer ---


def test_every_item_of_an_order_says_why_it_comes_after_the_one_before(small):
    del small.exercise("in-order")["items"][2]["say"]
    assert small.rules() == ["answer/no-reply"]


def test_every_wrong_word_in_every_gap_gets_a_reply(small):
    small.step("in-order")["exercise"] = {**FILL, "wrong": FILL["wrong"][:2]}
    assert small.rules() == ["answer/no-reply"]
    small.exercise("in-order")["wrong"].append({"tile": "faster", "gap": "lands", "say": "This gap is where the fall ends."})
    assert small.rules() == ["answer/no-reply"], "nobody hears why slower is wrong there"
    small.exercise("in-order")["wrong"].append({"tile": "slower", "gap": "lands", "say": "This gap is where the fall ends."})
    assert small.rules() == []
    small.exercise("in-order")["wrong"].append({"tile": "lands", "gap": "stops", "say": "There is no such gap."})
    assert small.rules() == ["answer/unknown-tile"]


@pytest.mark.parametrize("slip", [{"say": "Wrong."}, {"tile": "slower", "say": "Gravity speeds it up."}])
def test_a_reply_in_a_fill_text_names_its_gap(small, slip):
    """Without the gap, the reply to a word also turned up in gaps where it made no sense. Readers found four of these."""
    small.step("in-order")["exercise"] = {**FILL, "wrong": [*FILL["wrong"], slip]}
    (problem,) = small.problems()
    assert (problem.rule, "“gap”" in problem.message) == ("format/missing", True)


def test_every_wrong_place_of_the_controls_gets_a_reply(small):
    assert explore(small, wrong=[{"when": "t < 3", "say": "Too short."}, {"when": "t > 4", "say": "Too long."}]) == ["answer/no-reply"]
    assert explore(small, wrong=[{"when": "t != 3", "say": "Look again."}]) == ["answer/no-reply"], "the same words everywhere"
    assert explore(small, wrong=[*EXPLORE["wrong"], {"when": "d > 1000", "say": "Never."}]) == ["answer/unused-reply"]
    assert explore(small, wrong=[{"when": "t + 1", "say": "What?"}, *EXPLORE["wrong"]]) == ["answer/goal"]


def test_a_number_has_replies_to_at_least_two_slips(small):
    slips = small.exercise("how-far")["wrong"]
    small.exercise("how-far")["wrong"] = slips[:1]
    assert small.rules() == ["answer/no-reply"]
    small.exercise("how-far")["wrong"] = [slips[0], {"above": 100, "say": "It would have to fall for much longer."}]
    assert small.rules() == []


def test_a_slip_is_a_number_or_a_limit(small):
    slips = small.exercise("how-far")["wrong"]
    small.exercise("how-far")["wrong"] = [*slips, {"say": "No."}]
    assert small.rules() == ["answer/no-reply"]
    small.exercise("how-far")["wrong"] = [*slips, {"above": 10, "say": "Too far."}]
    assert small.rules() == ["answer/wrong-is-right"]


def test_a_formula_has_replies_to_at_least_two_slips(small):
    small.exercise("the-rule")["wrong"].pop()
    assert small.rules() == ["answer/no-reply"]
