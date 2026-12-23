"""Decides whether an answer is right. `tools/runtime/mark.js` does the same in the app.

What an answer looks like, for each type:

    choice    [0]                     the places of the picked options, counted from 0
    predict   ["down", "up"]          one word per item
    number    36                      in the unit shown next to the field
    formula   "2^(-t)"
    fill      ["tile", "tile"]        one tile per gap
    order     [2, 0, 1]               the items in the learner's order
    sort      [["Wind"], ["Rope"]]    the items put into each group
    label     ["Stone", "Bridge"]     one name per place
    spot      1                       the place of the picked line or part, counted from 0
    explore   {"t": 2}                where the controls stand
"""

from __future__ import annotations

from typing import Any

from . import expr, schema


def tolerance(exercise: schema.Number) -> float:
    """How far from the answer still counts as right, in the unit of the answer."""
    if isinstance(exercise.tolerance, str):
        return abs(exercise.answer) * float(exercise.tolerance.rstrip("%")) / 100
    return exercise.tolerance


def number_is_right(exercise: schema.Number, value: float) -> bool:
    far = abs(value - exercise.answer)
    return far <= tolerance(exercise) * (1 + 1e-9) or expr.close(value, exercise.answer)


def ranges(exercise: schema.FormulaExercise) -> dict[str, tuple[float, float]]:
    return {name: (symbol.from_, symbol.to) for name, symbol in exercise.symbols.items()}


def settings(control: schema.Control) -> list[float]:
    """Every place where a control can stand."""
    count = int((control.to - control.from_) / control.step + 1e-6) + 1
    return [control.from_ + n * control.step for n in range(count)]


def explore_values(exercise: schema.Explore, controls: dict[str, float]) -> dict[str, float | None]:
    """The controls together with everything that is worked out from them."""
    known: dict[str, float | None] = dict(controls)
    for name, formula in exercise.values.items():
        known[name] = expr.evaluate(expr.parse(formula), known)
    return known


def goals(exercise: schema.Explore) -> list[str]:
    return exercise.goal if isinstance(exercise.goal, list) else [exercise.goal]


def tiles(exercise: schema.Fill) -> list[str]:
    from .text import parse

    return [*parse(exercise.text, gaps=True).gaps, *exercise.extra]


def is_right(exercise: Any, answer: Any) -> bool:
    try:
        return _RULES[exercise.type](exercise, answer)
    except (TypeError, KeyError, ValueError, IndexError, AttributeError, expr.ExpressionError):
        return False


def _choice(exercise: schema.Choice, answer: list[int]) -> bool:
    return sorted(set(answer)) == [i for i, option in enumerate(exercise.options) if option.correct]


def _predict(exercise: schema.Predict, answer: list[str]) -> bool:
    return list(answer) == [item.goes for item in exercise.items]


def _number(exercise: schema.Number, answer: float) -> bool:
    return not isinstance(answer, bool) and number_is_right(exercise, float(answer))


def _formula(exercise: schema.FormulaExercise, answer: str) -> bool:
    tree = expr.parse(answer)
    if not expr.names(tree) <= set(exercise.symbols):
        return False
    return expr.same(expr.parse(exercise.answer), tree, ranges(exercise))


def _fill(exercise: schema.Fill, answer: list[str]) -> bool:
    from .text import parse

    return list(answer) == parse(exercise.text, gaps=True).gaps


def _order(exercise: schema.Order, answer: list[int]) -> bool:
    return list(answer) == list(range(len(exercise.items)))


def _sort(exercise: schema.Sort, answer: list[list[str]]) -> bool:
    return [set(group) for group in answer] == [{item.text for item in group.items} for group in exercise.groups]


def _label(exercise: schema.Label, answer: list[str]) -> bool:
    return list(answer) == [place.name for place in exercise.places]


def _spot(exercise: schema.Spot, answer: int) -> bool:
    return not isinstance(answer, bool) and (exercise.lines or exercise.places)[answer].correct and answer >= 0


def _explore(exercise: schema.Explore, answer: dict[str, float]) -> bool:
    if set(answer) != {control.id for control in exercise.controls}:
        return False
    known = explore_values(exercise, {name: float(value) for name, value in answer.items()})
    return all(expr.evaluate(expr.parse(goal), known) is True for goal in goals(exercise))


_RULES = {
    "choice": _choice,
    "predict": _predict,
    "number": _number,
    "formula": _formula,
    "fill": _fill,
    "order": _order,
    "sort": _sort,
    "label": _label,
    "spot": _spot,
    "explore": _explore,
}
