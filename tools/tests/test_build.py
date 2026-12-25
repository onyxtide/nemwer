"""The app gets finished lessons: no marks to read, no sources to look up, nothing to work out."""

import json

import pytest

from nemwer.build import build, index_json, lesson_json
from nemwer.repo import Repo

from conftest import write_yaml
from test_models import ANIMAL, MODEL, POLISH, seen_from


def built(small) -> dict:
    small.save()
    return lesson_json(Repo(small.root), "physics/drop-a-stone")


def step(lesson: dict, name: str) -> dict:
    return next(step for step in lesson["steps"] if step["id"] == name)


def test_what_the_map_knows_about_a_lesson(small):
    small.unit["concepts"][1]["needs"] = ["speed", "biology/cell"]
    lesson = built(small)
    assert lesson["id"] == "physics/drop-a-stone"
    assert (lesson["short"], lesson["level"]) == ("Drop a stone", "foundations")
    assert lesson["teaches"] == ["physics/speed", "physics/free-fall"]
    # what the lesson teaches itself is not something the learner has to know before
    assert lesson["needs"] == ["biology/cell"]
    assert 2 <= lesson["minutes"] <= 6


def test_texts_become_blocks(small):
    lesson = built(small)
    assert step(lesson, "look-down")["text"] == [
        {
            "type": "paragraph",
            "content": [
                {"type": "text", "text": "Drop a stone from a bridge. This is "},
                {"type": "term", "term": "free-fall", "text": "free fall"},
                {"type": "text", "text": "."},
                {"type": "cite", "evidence": "fall", "source": 1},
            ],
        }
    ]
    assert lesson["terms"]["free-fall"]["term"] == "free fall"


def test_formulas_come_with_mathml_and_words(small):
    maths = step(built(small), "the-rule")["text"][0]["content"][1]
    assert maths["type"] == "maths" and maths["tex"].startswith("d =")
    assert "<math" in maths["mathml"]
    assert maths["say"] == "d equals one half g t squared"


def test_sources_are_numbered_in_the_order_in_which_they_appear(small):
    small.lesson["evidence"].insert(0, {"id": "later", "source": "closed-paper", "where": "Page 3", "says": "Stones fall."})
    small.step("the-rule")["text"] += "[@later]"
    lesson = built(small)
    assert [(source["number"], source["id"]) for source in lesson["sources"]] == [(1, "open-book"), (2, "closed-paper")]
    first = lesson["sources"][0]
    assert first["adapted"] == {"parts": "the rule for free fall", "changes": "New words and new numbers."}
    assert first["licence"] == "CC-BY-4.0" and first["authors"] == ["A. Writer"]
    assert [item["id"] for item in first["evidence"]] == ["fall"]
    assert lesson["sources"][1]["adapted"] is None


def test_the_steps_get_their_numbers_before_the_word_list(small):
    """The word list stands first in the file, but a learner only opens it from a step."""
    small.lesson["evidence"].insert(0, {"id": "later", "source": "closed-paper", "where": "Page 3", "says": "Stones fall."})
    small.lesson["terms"][0]["means"] += "[@later]"
    assert [source["id"] for source in built(small)["sources"]] == ["open-book", "closed-paper"]


def test_an_adapted_source_that_is_not_cited_is_still_credited(small):
    small.lesson["adapted_from"].append({"source": "share-alike-course", "parts": "an exercise", "changes": "New numbers."})
    assert [source["id"] for source in built(small)["sources"]] == ["open-book", "share-alike-course"]


def test_the_credit_lines_that_belong_on_every_screen(small):
    line = "Download for free at https://example.org/open-book"
    assert built(small)["credit_lines"] == []
    small.lesson["adapted_from"][0]["credit_line"] = line
    lesson = built(small)
    assert lesson["credit_lines"] == [line]
    assert lesson["sources"][0]["adapted"]["credit_line"] == line


def test_a_picture_keeps_its_own_credit_line(small):
    credit = {"source": "share-alike-course", "changes": "Redrawn.", "credit_line": "Sky Pictures / A. Watcher"}
    small.step("look-down")["visual"]["credit"] = credit
    visual = step(built(small), "look-down")["visual"]
    assert visual["credit"] == {"source": 2, "changes": "Redrawn.", "credit_line": "Sky Pictures / A. Watcher"}


def test_a_relative_tolerance_becomes_a_number(small):
    small.exercise("how-far")["tolerance"] = "5%"
    small.exercise("how-far")["wrong"][0]["answer"] = 39.2
    exercise = step(built(small), "how-far")["exercise"]
    assert exercise["tolerance"] == pytest.approx(0.98)
    # how an answer was checked is for authors, not for the app
    assert not {"check", "given", "from"} & set(exercise)


def test_a_fill_text_brings_its_tiles(small):
    small.step("in-order")["exercise"] = {
        "type": "fill",
        "ask": "Complete the sentence.",
        "text": "It falls [[faster]] and [[faster]] until it [[lands]].",
        "extra": ["slower"],
        "right": "Yes.",
    }
    exercise = step(built(small), "in-order")["exercise"]
    assert exercise["gaps"] == ["faster", "faster", "lands"]
    assert sorted(exercise["tiles"]) == ["faster", "faster", "lands", "slower"]
    assert {"type": "gap", "index": 2} in exercise["text"][0]["content"]


def test_values_keep_their_order(small):
    small.step("in-order")["exercise"] = {
        "type": "explore",
        "ask": "Move the clock.",
        "controls": [{"id": "t", "label": "Time", "unit": "s", "from": 0, "to": 5, "step": 0.5, "start": 1}],
        "values": {"s": "t^2", "d": "10*s/2"},
        "readouts": [{"label": "Distance", "value": "d", "unit": "m"}],
        "goal": "abs(d - 45) < 1",
        "solution": {"t": 3},
        "right": "Yes.",
        "wrong": [{"when": "t < 3", "say": "No."}],
    }
    exercise = step(built(small), "in-order")["exercise"]
    assert exercise["values"] == [{"name": "s", "formula": "t^2"}, {"name": "d", "formula": "10*s/2"}]
    assert exercise["goal"] == ["abs(d - 45) < 1"]
    assert exercise["controls"][0]["from"] == 0


def test_every_exercise_names_the_concept_that_it_practises(small):
    assert step(built(small), "in-order")["about"] == "physics/speed"
    assert "about" not in step(built(small), "look-down")


def test_a_mix_up_names_the_subject_and_the_id_of_today(small):
    small.unit["concepts"][0]["aliases"] = ["velocity"]
    small.exercise("which-first")["options"][1]["mixes_up"] = "velocity"
    small.exercise("how-far")["wrong"][0]["mixes_up"] = "biology/cell"
    lesson = built(small)
    assert step(lesson, "which-first")["exercise"]["options"][1]["mixes_up"] == "physics/speed"
    assert step(lesson, "how-far")["exercise"]["wrong"][0]["mixes_up"] == "biology/cell"


def test_the_only_concept_of_a_lesson_is_filled_in(small):
    small.unit["lessons"][0]["teaches"] = ["free-fall"]
    for part in small.lesson["steps"]:
        part.pop("about", None)
    small.lesson["cards"] = [{**card, "concept": "free-fall"} for card in small.lesson["cards"]]
    lesson = built(small)
    assert {part.get("about") for part in lesson["steps"] if "exercise" in part} == {"physics/free-fall"}
    assert "about" not in step(lesson, "look-down")


def test_an_order_keeps_its_replies_and_leaves_out_the_values(small):
    small.exercise("in-order")["items"][0] = {"text": "Top mark", "value": 1}
    small.exercise("in-order")["items"][1] = {"text": "Middle mark", "value": 2, "say": "Later."}
    small.exercise("in-order")["items"][2] = {"text": "Bottom mark", "value": 3}
    items = step(built(small), "in-order")["exercise"]["items"]
    assert [item["text"][0]["content"][0]["text"] for item in items] == ["Top mark", "Middle mark", "Bottom mark"]
    assert items[1]["say"][0]["content"][0]["text"] == "Later." and set(items[0]) == {"text"}


def test_the_folder_for_the_app(small, tmp_path):
    small.save()
    out = tmp_path / "out"
    made = build(Repo(small.root), out, drafts=True)
    assert made == ["physics/drop-a-stone"]
    index = json.loads((out / "index.json").read_text())
    subject = next(item for item in index["subjects"] if item["id"] == "physics")
    unit = subject["units"][0]
    assert unit["lessons"][0]["id"] == "physics/drop-a-stone"
    assert unit["lessons"][0]["state"] == "checked"
    assert unit["checkpoint"]["id"] == "physics/falling-checkpoint"
    assert index["concepts"]["physics/free-fall"]["needs"] == ["physics/speed"]
    assert index["concepts"]["physics/free-fall"]["aliases"] == []
    lesson = json.loads((out / "lessons" / "physics" / "drop-a-stone.json").read_text())
    picture = lesson["steps"][0]["visual"]["file"]
    assert (out / picture).read_text().startswith("<svg")


def test_the_animal_of_a_unit_brings_its_story_and_its_source(small):
    small.unit["animal"]["link"] = "https://example.org/open-book/1"
    small.save()
    animal = index_json(Repo(small.root), {})["subjects"][0]["units"][0]["animal"]
    assert (animal["model"], animal["name"]) == ("blue-ibis", "Ibis")
    assert animal["story"].startswith("An ibis folds its wings")
    assert (animal["where"], animal["link"]) == ("Chapter 1", "https://example.org/open-book/1")
    assert animal["source"]["title"] == "Open Book" and animal["source"]["licence"] == "CC-BY-4.0"


def test_an_animal_comes_with_everything_it_needs_to_come_alive(small, tmp_path):
    small.save()
    folder = small.root / "assets" / "models" / "blue-ibis"
    write_yaml(folder / "model.yaml", {**MODEL, **ANIMAL})
    for name in ("poster.webp", "alive.webp"):
        (folder / name).write_bytes(b"x")
    (folder / "model.glb").write_bytes(seen_from([1.2, 1, 11], [0, 0, 0, 1]))
    out = tmp_path / "out"
    build(Repo(small.root), out)
    model = json.loads((out / "index.json").read_text())["models"]["blue-ibis"]
    assert (model["kind"], model["polish"]) == ("animal", POLISH)
    assert model["view"] == {"orbit": [0, 90, 10], "target": [1.2, 1, 1], "field": 34.38}
    assert model["alive"] == "models/blue-ibis/alive.webp" and not {"alive_turn", "stages"} & set(model)
    for name in ("alive-turn.webp", "stages.webp"):
        (folder / name).write_bytes(b"x")
    build(Repo(small.root), out)
    model = json.loads((out / "index.json").read_text())["models"]["blue-ibis"]
    for name in ("file", "poster", "alive", "alive_turn", "stages"):
        assert (out / model[name]).is_file(), name


def test_progress_under_an_old_id_can_be_found(small):
    small.unit["concepts"][0]["aliases"] = ["velocity"]
    small.save()
    assert index_json(Repo(small.root), {})["concepts"]["physics/speed"]["aliases"] == ["physics/velocity"]


def test_only_finished_lessons_go_to_the_app(small, tmp_path):
    small.save()
    out = tmp_path / "out"
    assert build(Repo(small.root), out) == []
    index = json.loads((out / "index.json").read_text())
    subject = next(item for item in index["subjects"] if item["id"] == "physics")
    assert subject["units"][0]["lessons"][0]["state"] == "checked"
    assert not (out / "lessons" / "physics").exists()


def test_a_lesson_with_errors_is_a_draft(small, tmp_path):
    small.exercise("how-far")["answer"] = 7
    small.save()
    out = tmp_path / "out"
    build(Repo(small.root), out)
    index = json.loads((out / "index.json").read_text())
    subject = next(item for item in index["subjects"] if item["id"] == "physics")
    assert subject["units"][0]["lessons"][0]["state"] == "draft"
