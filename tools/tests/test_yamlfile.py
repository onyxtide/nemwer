"""The strict reader: what an author typed is what the lesson gets, and every problem has a line."""

import textwrap

import pytest

from nemwer.yamlfile import read_text, write_text


def read(source):
    return read_text(textwrap.dedent(source).lstrip("\n"), "example.yaml")


def test_words_that_older_yaml_turns_into_true_and_false_stay_words():
    doc = read(
        """
        a: yes
        b: no
        c: on
        d: off
        """
    )
    assert doc.data == {"a": "yes", "b": "no", "c": "on", "d": "off"}


def test_true_false_numbers_and_empty_values():
    doc = read(
        """
        whole: 36
        half: 0.5
        tiny: 1e-31
        flag: true
        empty:
        date: 2026-12-22
        ratio: 12:30
        """
    )
    assert doc.data == {
        "whole": 36,
        "half": 0.5,
        "tiny": 1e-31,
        "flag": True,
        "empty": None,
        "date": "2026-12-22",
        "ratio": "12:30",
    }


def test_a_key_written_twice_is_reported_with_its_line():
    doc = read(
        """
        title: One
        id: x
        title: Two
        """
    )
    assert [(p.line, p.rule) for p in doc.problems] == [(3, "yaml/duplicate")]
    assert "title" in doc.problems[0].message


def test_text_cut_short_by_a_hash_is_reported():
    doc = read(
        """
        ask: Which bond is # 1 in strength?
        """
    )
    assert [(p.line, p.rule) for p in doc.problems] == [(1, "yaml/cut-text")]


def test_a_comment_after_a_number_or_in_a_quoted_text_is_fine():
    doc = read(
        """
        tolerance: 0.5  # in percent
        ask: "Which bond is # 1?"
        # a comment of its own
        """
    )
    assert doc.problems == []
    assert doc.data["ask"] == "Which bond is # 1?"


def test_line_numbers_of_nested_values():
    doc = read(
        """
        steps:
          - id: one
            exercise:
              type: choice
          - id: two
        """
    )
    assert doc.line(("steps", 0, "exercise", "type")) == 4
    assert doc.line(("steps", 1)) == 5
    # a missing value points at the closest thing around it
    assert doc.line(("steps", 1, "text")) == 5


@pytest.mark.parametrize(
    ("source", "line", "hint"),
    [
        ("ask: One thing: another\n", 1, "quotes"),
        ("a: 1\n\tb: 2\n", 2, "tab"),
        ("a: [1, 2\nb: 3\n", 2, ""),
    ],
)
def test_broken_yaml_gives_one_problem_in_plain_words(source, line, hint):
    doc = read_text(source, "example.yaml")
    assert doc.data is None
    assert len(doc.problems) == 1
    problem = doc.problems[0]
    assert problem.rule == "yaml/broken"
    assert problem.line == line
    assert hint in problem.message


def test_anchors_and_custom_tags_are_refused():
    assert [p.rule for p in read_text("a: &x 1\nb: *x\n", "e.yaml").problems] == ["yaml/broken"]
    assert [p.rule for p in read_text("a: !!python/name:os.system 1\n", "e.yaml").problems] == ["yaml/broken"]


def test_folded_text_keeps_paragraphs_as_new_lines():
    doc = read(
        """
        text: >-
          First line
          goes on.

          Second paragraph.
        """
    )
    assert doc.data["text"] == "First line goes on.\nSecond paragraph."


@pytest.mark.parametrize(
    "value",
    ["0329e6418738", "12e5", "1.5", ".5", "7.", "123456789012", "-3", "2026-12-22", "true", "no", "on", "null", "~", "", " a", "a: b", "a #b", "- a", "a\nb\n", "“π”"],
)
def test_a_text_is_read_back_as_the_same_text(value):
    """The seal of a review can look like a number with an exponent."""
    content = {"seal": value, "list": [value], value or "empty": 1}
    doc = read_text(write_text(content), "example.yaml")
    assert (doc.data, doc.problems) == (content, [])


def test_numbers_and_flags_are_read_back_as_what_they_are():
    content = {"whole": 36, "half": 0.5, "tiny": 1e-31, "large": 1.5e22, "flag": True, "nothing": None}
    assert read_text(write_text(content), "example.yaml").data == content
