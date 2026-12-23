"""Slips in the shape of a lesson are named with their line and a way to fix them."""

import pytest


def only(problems):
    assert len(problems) == 1, "\n".join(map(str, problems))
    return problems[0]


def test_the_made_up_lesson_has_no_problems(small):
    assert [str(p) for p in small.problems()] == []


def test_a_misspelt_field_gets_a_suggestion_and_its_line(small):
    exercise = small.exercise("how-far")
    exercise["anwser"] = exercise.pop("answer")
    problems = small.problems("error")
    messages = {p.rule: p for p in problems}
    assert set(messages) == {"format/unknown-field", "format/missing"}
    assert "answer" in messages["format/unknown-field"].message
    line = (small.lesson_dir / "lesson.yaml").read_text().splitlines()[messages["format/unknown-field"].line - 1]
    assert "anwser" in line


def test_an_unknown_exercise_type_lists_the_known_ones(small):
    small.exercise("how-far")["type"] = "numeric"
    problem = only(small.problems("error"))
    assert problem.rule == "format/type"
    assert "number" in problem.message and "explore" in problem.message


def test_a_number_where_text_belongs(small):
    small.exercise("which-first")["options"][0]["text"] = 42
    problem = only(small.problems("error"))
    assert problem.rule == "format/text"
    assert "quotes" in problem.message


def test_an_id_with_capitals_is_refused(small):
    small.step("how-far")["id"] = "How Far"
    assert only(small.problems("error")).rule == "format/id"


def test_the_same_id_twice(small):
    small.step("how-far")["id"] = "look-down"
    assert small.rules() == ["format/same-id"]


@pytest.mark.parametrize(("count", "expected"), [(1, ["format/too-few"]), (7, ["format/too-many"])])
def test_the_number_of_options(small, count, expected):
    options = small.exercise("which-first")["options"]
    extra = [{"text": f"Stone {n}", "say": "No."} for n in range(9)]
    small.exercise("which-first")["options"] = (options + extra)[:count]
    assert small.rules() == expected


def test_a_lesson_needs_six_to_twelve_steps(small):
    small.lesson["steps"] = small.lesson["steps"][:5]
    assert small.rules() == ["format/too-few"]


def test_the_folder_and_the_id_must_match(small):
    small.lesson["id"] = "drop-a-rock"
    assert "lesson/folder" in small.rules()


def test_the_title_must_match_the_map(small):
    small.lesson["title"] = "Drop a rock"
    problem = only(small.problems("error"))
    assert problem.rule == "lesson/title"
    assert "Drop a stone" in problem.message


def test_a_lesson_that_is_not_on_the_map(small):
    small.unit["lessons"][0]["id"] = "another-lesson"
    assert "lesson/not-on-map" in small.rules()


def test_a_card_must_name_a_concept_that_the_lesson_teaches(small):
    small.lesson["cards"][0]["concept"] = "gravity"
    assert small.rules() == ["lesson/concept"]


# --- what a profile needs: help on every exercise, and progress for every concept --------------------


def test_every_exercise_has_a_hint(small):
    del small.exercise("how-far")["hints"]
    problem = only(small.problems("error"))
    assert problem.rule == "style/no-hint"
    line = (small.lesson_dir / "lesson.yaml").read_text().splitlines()[problem.line - 1]
    assert "exercise" in line


def test_a_lesson_on_several_concepts_says_which_one_an_exercise_is_about(small):
    del small.step("how-far")["about"]
    problem = only(small.problems("error"))
    assert problem.rule == "lesson/about"
    assert "speed" in problem.message and "free-fall" in problem.message


def test_every_concept_of_a_lesson_gets_an_exercise(small):
    for step in small.lesson["steps"]:
        if "exercise" in step:
            step["about"] = "speed"
    problem = only(small.problems("error"))
    assert problem.rule == "lesson/not-covered"
    assert "free-fall" in problem.message


def test_a_challenge_does_not_count_as_the_exercise_for_a_concept(small):
    for step in small.lesson["steps"]:
        if "exercise" in step:
            step["about"] = "speed"
    small.lesson["steps"][-1].update(about="free-fall", challenge=True)
    assert small.rules() == ["lesson/not-covered"]


def test_a_lesson_on_one_concept_does_not_have_to_repeat_it(small):
    on_one_concept(small)
    assert small.rules() == []


def test_a_wrong_answer_can_name_the_concept_it_really_belongs_to(small):
    small.exercise("which-first")["options"][1]["mixes_up"] = "speed"
    small.exercise("how-far")["wrong"][0]["mixes_up"] = "physics/speed"
    assert small.rules() == []


def test_a_mix_up_with_a_concept_that_nobody_knows(small):
    small.exercise("which-first")["options"][1]["mixes_up"] = "sped"
    problem = only(small.problems("error"))
    assert problem.rule == "map/unknown-concept"
    assert "Did you mean “speed”?" in problem.message
    line = (small.lesson_dir / "lesson.yaml").read_text().splitlines()[problem.line - 1]
    assert "mixes_up: sped" in line


def test_a_mix_up_with_a_concept_that_another_map_does_not_have_yet(small):
    small.exercise("how-far")["wrong"][0]["mixes_up"] = "biology/cell"
    assert small.rules("error") == []
    assert small.rules("warning") == ["map/waiting"]


def test_a_mix_up_needs_two_different_concepts(small):
    small.exercise("how-far")["wrong"][0]["mixes_up"] = "free-fall"
    problem = only(small.problems("error"))
    assert problem.rule == "lesson/mixes-up"
    assert "“free-fall”" in problem.message


def test_a_mix_up_in_a_lesson_on_one_concept(small):
    on_one_concept(small)
    small.exercise("how-far")["wrong"][0]["mixes_up"] = "free-fall"
    assert small.rules() == ["lesson/mixes-up"]


def test_the_right_answer_mixes_nothing_up(small):
    small.exercise("which-first")["options"][0]["mixes_up"] = "speed"
    assert small.rules() == ["lesson/mixes-up"]


def on_one_concept(small) -> None:
    small.unit["lessons"][0]["teaches"] = ["free-fall"]
    for step in small.lesson["steps"]:
        step.pop("about", None)
    for card in small.lesson["cards"]:
        card["concept"] = "free-fall"
