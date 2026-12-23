"""Every claim has a source that exists, and the licence follows from the sources a lesson adapts."""

import copy

import pytest


def test_a_step_without_a_citation_or_a_reason(small):
    small.step("how-far")["text"] = "The distance grows with the square of the time."
    small.exercise("how-far")["right"] = "Half of 9.8 times 4 is 19.6."
    assert small.rules() == ["cite/missing"]


def test_a_step_can_say_why_it_has_no_citation(small):
    small.step("how-far")["text"] = "Now it is your turn."
    small.step("how-far")["uncited"] = "It uses the rule from the step before."
    assert small.rules() == []


def test_a_reason_next_to_a_citation_is_pointless(small):
    small.step("how-far")["uncited"] = "It uses the rule from the step before."
    assert small.rules() == ["cite/reason-not-needed"]


def test_a_recap_point_needs_a_citation(small):
    small.lesson["recap"][1] = "Distance grows with the square of the time."
    assert small.rules() == ["cite/missing"]


def test_a_citation_of_nothing(small):
    small.step("how-far")["text"] = "The distance grows fast.[@falls]"
    problems = small.problems("error")
    assert [p.rule for p in problems] == ["cite/unknown-evidence"]
    assert "fall" in problems[0].message


def test_evidence_that_nothing_cites(small):
    extra = {"id": "spare", "source": "open-book", "where": "Chapter 3", "says": "Something else."}
    small.lesson["evidence"].append(extra)
    assert small.rules() == ["cite/unused-evidence"]


def test_a_source_that_is_not_in_the_catalogue(small):
    small.lesson["evidence"][0]["source"] = "no-such-book"
    assert small.rules() == ["source/unknown"]


@pytest.mark.parametrize(
    ("source", "level", "rule"),
    [("asks-first", "error", "source/ai-terms"), ("unclear-ai", "warning", "source/ai-terms")],
)
def test_what_a_source_says_about_ai(small, source, level, rule):
    small.lesson["evidence"][0]["source"] = source
    assert [(p.level, p.rule) for p in small.problems()] == [(level, rule)]


def test_a_preprint_can_only_back_an_open_question(small):
    small.lesson["evidence"].append(
        {"id": "fresh", "source": "new-preprint", "where": "Abstract", "says": "Stones may fall differently."}
    )
    small.step("what-changes")["text"] += " Some doubt it.[@fresh]"
    assert small.rules() == ["source/preprint"]
    small.step("what-changes")["unsettled"] = True
    assert small.rules() == []


def test_exact_words_only_from_open_sources(small):
    small.lesson["evidence"][0]["quote"] = "all things fall alike"
    assert small.rules() == []
    small.lesson["evidence"][0]["source"] = "closed-paper"
    assert small.rules() == ["source/quote"]


@pytest.mark.parametrize(
    ("adapted", "licence", "expected"),
    [
        (["open-book"], "CC-BY-SA-4.0", []),
        (["share-alike-course"], "CC-BY-SA-4.0", []),
        (["nc-course"], "CC-BY-NC-SA-4.0", []),
        (["nc-course", "open-book"], "CC-BY-NC-SA-4.0", []),
        ([], "CC-BY-SA-4.0", []),
        (["nc-course"], "CC-BY-SA-4.0", ["licence/wrong"]),
        (["open-book"], "CC-BY-NC-SA-4.0", ["licence/wrong"]),
        (["nc-course", "share-alike-course"], "CC-BY-NC-SA-4.0", ["licence/mixed"]),
        (["closed-paper"], "CC-BY-SA-4.0", ["licence/not-open"]),
        (["asks-first"], "CC-BY-SA-4.0", ["licence/not-open", "source/ai-terms"]),
        (["no-such-book"], "CC-BY-SA-4.0", ["source/unknown"]),
    ],
)
def test_the_licence_follows_from_the_adapted_sources(small, adapted, licence, expected):
    small.lesson["licence"] = licence
    small.lesson["adapted_from"] = [
        {"source": source, "parts": "the rule", "changes": "New words and new numbers."} for source in adapted
    ]
    assert sorted(small.rules()) == expected


def test_a_record_that_contradicts_its_own_licence(small):
    small.source("odd-one", use="adapt", licence="CC-BY-NC-ND-4.0", ai_terms="none-seen", kind="textbook")
    small.lesson["adapted_from"][0]["source"] = "odd-one"
    assert small.rules() == ["licence/not-open"]


def test_a_picture_taken_from_a_source_counts_as_adapting_it(small):
    visual = small.step("look-down")["visual"]
    visual["credit"] = {"source": "nc-course", "changes": "Redrawn in our colours."}
    assert small.rules() == ["licence/wrong"]
    assert small.problems("error")[0].message.count("nc-course") == 1


def test_a_licence_that_nobody_has_read_yet(small):
    small.source("only-listed", use="adapt", licence="CC-BY-4.0", ai_terms="not-checked", kind="textbook", checked_how="index-only")
    small.lesson["evidence"][0]["source"] = "only-listed"
    assert small.rules() == []
    small.lesson["adapted_from"][0]["source"] = "only-listed"
    assert small.rules() == ["licence/not-read"]


@pytest.mark.parametrize(
    "facts",
    [
        {"notes": "Telescope pictures. Keep the credit line shown next to each item."},
        {"notes": "Newer versions are closed. Credit it as \"Based on Wants Words, CC BY 4.0\"."},
        {"notes": "The college asks for a set line on every page that reuses its text."},
        {"licence_note": "Keep the logo visible and use the credit text on the licence page."},
        {"ai_terms": "unclear"},
    ],
)
def test_a_source_that_wants_its_own_credit_line(small, facts):
    small.source("wants-words", **{"use": "adapt", "licence": "CC-BY-4.0", "ai_terms": "none-seen", "kind": "textbook", **facts})
    adapted = small.lesson["adapted_from"][0]
    adapted["source"] = "wants-words"
    assert small.rules() == ["licence/credit-line"]
    adapted["credit_line"] = "Download for free at https://example.org/wants-words"
    assert small.rules() == []


@pytest.mark.parametrize("notes", ["Check each figure credit.", "Tutorials with named authors to credit.", "Photo credits are at the back."])
def test_a_note_about_other_credits_asks_for_nothing(small, notes):
    small.source("open-book", use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="textbook", notes=notes)
    assert small.rules() == []


def test_every_picture_from_such_a_source_needs_its_own_credit_line(small):
    small.source("sky-pictures", use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="image", notes="Keep the credit line of each item.")
    small.lesson["adapted_from"].append(
        {"source": "sky-pictures", "parts": "a caption", "changes": "Shortened.", "credit_line": "Sky Pictures"}
    )
    credit = {"source": "sky-pictures", "changes": "Cut to the Moon."}
    small.step("look-down")["visual"]["credit"] = credit
    [problem] = small.problems("error")
    assert problem.rule == "licence/credit-line"
    assert (small.lesson_dir / "lesson.yaml").read_text().splitlines()[problem.line - 1].strip() == "credit:"
    credit["credit_line"] = "Sky Pictures / A. Watcher"
    assert small.rules() == []


def test_adapting_a_source_whose_terms_on_ai_are_unclear(small):
    small.lesson["adapted_from"][0].update(source="unclear-ai", credit_line="Download for free at https://example.org")
    problems = small.problems()
    assert [(p.level, p.rule) for p in problems] == [("warning", "source/ai-terms")]
    assert "sources/README.md" in problems[0].message


def test_an_unknown_word_and_a_word_nobody_links(small):
    small.step("how-far")["text"] = "The [distance](#distance) grows.[@fall]"
    assert small.rules() == ["text/unknown-term"]
    small.step("how-far")["text"] = "The distance grows.[@fall]"
    small.lesson["terms"].append({"id": "distance", "term": "distance", "means": "How far apart two places are."})
    assert small.rules() == ["text/unused-term"]


def test_text_problems_carry_the_line_of_the_field(small):
    small.exercise("which-first")["options"][1]["say"] = "It is <b>heavier</b>."
    problems = small.problems("error")
    assert [p.rule for p in problems] == ["text/html"]
    line = (small.lesson_dir / "lesson.yaml").read_text().splitlines()[problems[0].line - 1]
    assert "<b>heavier</b>" in line


def test_a_lesson_can_be_changed_without_touching_the_shared_example(small):
    before = copy.deepcopy(small.lesson)
    small.problems()
    assert small.lesson == before
