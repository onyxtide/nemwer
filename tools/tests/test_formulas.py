"""Every formula can be drawn, in the same way everywhere, and read out loud."""

import pytest

from nemwer.formulas import render


def test_a_formula_becomes_mathml_and_words():
    made = render([("10^{-31}", False), (r"\sqrt{\frac{1}{2}}", True)])
    first, second = made
    assert first.error is None and "<msup>" in first.mathml
    assert first.say == "10 to the negative 31 power"
    assert 'display="block"' in second.mathml
    assert second.say == "the square root of one half"


@pytest.mark.parametrize(
    ("tex", "words"),
    [
        (r"\ce{H2O}", "H 2 O"),
        (r"\ce{2H2 + O2 -> 2H2O}", "2 H 2 plus O 2 gives 2 H 2 O"),
        (r"\ce{Na+}", "N a plus"),
        (r"\ce{SO4^2-}", "S O 4 2 minus"),
        (r"\ce{N2 + 3H2 <=> 2NH3}", "N 2 plus 3 H 2 in balance with 2 N H 3"),
    ],
)
def test_chemistry_is_read_out_letter_by_letter(tex, words):
    made = render([(tex, False)])[0]
    assert made.error is None
    assert made.say == words


@pytest.mark.parametrize(
    ("tex", "words"),
    [
        (r"d = \frac{1}{2} g t^2", "d equals one half g t squared"),
        (r"f(x) = x^2", "f of x equals x squared"),
        (r"\alpha|0\rangle + \beta|1\rangle", "alpha ket 0 plus beta ket 1"),
        (r"\ket{\psi}", "ket psi"),
        (r"\vec{F} = m\vec{a}", "vector F equals m vector a"),
        (r"P(A \mid B)", "P of open paren A given B close paren"),
        (r"\Delta G = \Delta H - T\Delta S", "delta G equals delta H minus T delta S"),
        (r"\lim_{x \to 0} f(x)", "the limit as x goes to 0 of f of x"),
        (r"\nabla \cdot \mathbf{E}", "the divergence of E"),
        (r"v = 9.8\,\mathrm{m/s^2}", "v equals 9.8 m per s squared"),
    ],
)
def test_signs_that_a_reading_machine_gets_wrong(tex, words):
    assert render([(tex, False)])[0].say == words


@pytest.mark.parametrize("tex", [r"\frac{1}{", r"\unknown{x}", r"\href{https://example.org}{x}", r"\color{red}{x}"])
def test_what_cannot_be_drawn_or_is_not_allowed(tex):
    assert render([(tex, False)])[0].error


def test_nothing_to_do():
    assert render([]) == []


def test_a_lesson_with_a_broken_formula(small):
    small.step("the-rule")["text"] = "Here is the rule: $d = \\frac{1}{2 g t^2$.[@fall]"
    problems = small.problems("error")
    assert [p.rule for p in problems] == ["text/formula"]
    line = (small.lesson_dir / "lesson.yaml").read_text().splitlines()[problems[0].line - 1]
    assert "Here is the rule" in line
