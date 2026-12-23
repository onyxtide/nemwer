"""The small set of marks a lesson text can use."""

import pytest

from nemwer.text import parse


def rules(source, **kw):
    return [p.rule for p in parse(source, **kw).problems]


def test_plain_words_and_paragraphs():
    text = parse("One two three.\nFour five.")
    assert text.problems == []
    assert text.words == 5
    assert [block["type"] for block in text.blocks] == ["paragraph", "paragraph"]
    assert text.plain == "One two three.\nFour five."


def test_strong_emphasis_maths_citation_and_term():
    text = parse("A **big** and *soft* [cat](#cat) weighs $m = 4$ units.[@scale][@other-source]")
    assert text.problems == []
    assert text.blocks[0]["content"] == [
        {"type": "text", "text": "A "},
        {"type": "strong", "content": [{"type": "text", "text": "big"}]},
        {"type": "text", "text": " and "},
        {"type": "emphasis", "content": [{"type": "text", "text": "soft"}]},
        {"type": "text", "text": " "},
        {"type": "term", "term": "cat", "text": "cat"},
        {"type": "text", "text": " weighs "},
        {"type": "maths", "tex": "m = 4"},
        {"type": "text", "text": " units."},
        {"type": "cite", "evidence": "scale"},
        {"type": "cite", "evidence": "other-source"},
    ]
    assert text.cites == ["scale", "other-source"]
    assert text.terms == ["cat"]
    assert text.maths == ["m = 4"]


def test_a_formula_counts_as_one_word_and_a_citation_as_none():
    assert parse("Energy is $E = m c^2$ here.[@einstein]").words == 4


def test_a_formula_on_its_own_line_is_a_block():
    text = parse("Look:\n$$E = mc^2$$\nDone.")
    assert text.problems == []
    assert text.blocks[1] == {"type": "formula", "tex": "E = mc^2"}
    assert text.maths == ["E = mc^2"]


def test_lines_with_a_dash_become_one_list():
    text = parse("Two things:\n- first\n- second\nThe end.")
    assert [block["type"] for block in text.blocks] == ["paragraph", "list", "paragraph"]
    assert len(text.blocks[1]["items"]) == 2


def test_an_escaped_sign_is_an_ordinary_character():
    text = parse(r"It costs \$5 and 2 \* 3 is 6.")
    assert text.problems == []
    assert text.plain == "It costs $5 and 2 * 3 is 6."


@pytest.mark.parametrize(
    ("source", "rule"),
    [
        ("An open $x + 1 formula", "text/unclosed"),
        ("An open **bold", "text/unclosed"),
        ("Some <b>HTML</b>", "text/html"),
        ("A [page](https://example.org)", "text/link"),
        ("See https://example.org for more", "text/link"),
        ("An ![image](cat.png)", "text/image"),
        ("# A heading", "text/heading"),
        ("About 10^-31 seconds", "text/maths-outside"),
        ("Water is H₂O", "text/maths-outside"),
        ("A gap [[here]]", "text/gap"),
        ("A citation [@Not An Id]", "text/citation"),
    ],
)
def test_marks_that_are_not_allowed(source, rule):
    assert rules(source) == [rule]


def test_comparisons_and_question_marks_are_not_html():
    assert rules("Is 3 < 4 and 5 > 2?") == []


def test_gaps_only_in_fill_texts():
    text = parse("A [[combination]] of [[possible states]].", gaps=True)
    assert text.problems == []
    assert text.gaps == ["combination", "possible states"]
    assert text.blocks[0]["content"][1] == {"type": "gap", "index": 0}


def test_a_gap_inside_a_formula_is_reported():
    assert rules("The rule is $a = [[b]]$.", gaps=True) == ["text/gap"]


def test_plain_text_for_screens_and_searches_drops_citations():
    assert parse("Nobody finds **both**.[@rule] Really.").plain == "Nobody finds both. Really."
