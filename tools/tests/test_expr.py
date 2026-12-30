"""The small formula language that lessons, the app and the checks share."""

import json
import math
from pathlib import Path

import pytest

from nemwer.expr import ExpressionError, evaluate, names, parse, same

VECTORS = json.loads((Path(__file__).parent / "vectors" / "expressions.json").read_text())


@pytest.mark.parametrize("case", VECTORS["values"], ids=lambda c: c["source"])
def test_values_shared_with_the_app(case):
    value = evaluate(parse(case["source"]), case.get("where", {}))
    if case["value"] is None:
        assert value is None
    elif isinstance(case["value"], bool):
        assert value is case["value"]
    else:
        assert value == pytest.approx(case["value"], rel=1e-12, abs=1e-12)


@pytest.mark.parametrize("case", VECTORS["nothing_left"], ids=lambda c: c["source"])
def test_what_cancels_leaves_nothing(case):
    """Otherwise a learner reads “6.1 × 10⁻¹⁷” in the very place where two waves cancel."""
    assert evaluate(parse(case["source"]), case.get("where", {})) == 0


@pytest.mark.parametrize("case", VECTORS["still_something"], ids=lambda c: c["source"])
def test_a_small_number_is_not_nothing(case):
    assert evaluate(parse(case["source"]), case.get("where", {})) == pytest.approx(case["value"], rel=1e-4, abs=0)


@pytest.mark.parametrize("source", VECTORS["refused"])
def test_sources_refused_here_and_in_the_app(source):
    with pytest.raises(ExpressionError):
        parse(source)


def test_names_in_a_formula_without_constants_and_functions():
    assert names(parse("a*sin(x) + pi*b^2 - e")) == {"a", "x", "b"}


def test_an_unknown_name_is_an_error_that_says_which():
    with pytest.raises(ExpressionError, match="speed"):
        evaluate(parse("2*speed"), {"mass": 1})


def test_log_is_refused_because_it_has_two_meanings():
    with pytest.raises(ExpressionError, match="log10"):
        parse("log(x)")


@pytest.mark.parametrize("case", VECTORS["same"], ids=lambda c: f"{c['a']} and {c['b']}")
def test_the_same_formula_written_differently(case):
    assert same(parse(case["a"]), parse(case["b"]), case["symbols"]) is case["same"]


def test_same_needs_somewhere_to_compare():
    with pytest.raises(ExpressionError, match="no value"):
        same(parse("ln(x)"), parse("sqrt(x)"), {"x": (-3, -1)})


def test_nothing_is_ever_run_as_code():
    for source in ["__import__('os')", "x.real", "open('f')", "(lambda: 1)()", "x[0]"]:
        with pytest.raises(ExpressionError):
            parse(source)


def test_a_formula_that_is_too_long_or_too_deep_is_refused():
    with pytest.raises(ExpressionError):
        parse("(" * 500 + "1" + ")" * 500)
    with pytest.raises(ExpressionError):
        parse("+".join(["1"] * 5000))


def test_huge_powers_do_not_hang():
    assert evaluate(parse("9^9^9^9"), {}) is None
    assert evaluate(parse("10^400"), {}) is None
    assert evaluate(parse("factorial(100000)"), {}) is None
    assert math.isclose(evaluate(parse("factorial(20)"), {}), 2432902008176640000)
