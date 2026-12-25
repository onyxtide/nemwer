"""Reaches every answer a second time on another road, and looks for slips that would confuse a learner."""

from __future__ import annotations

import itertools
import math
import re
from collections.abc import Iterator

from .. import algebra, expr, marking, schema, units
from ..expr import ExpressionError
from ..problems import WARNING, Problem
from ..repo import File, closest
from ..text import parse as parse_text

# at most this many positions of the controls are tried to see how easy a goal is
_POSITIONS = 4000


def check_answers(file: File, step: schema.Step, where: tuple) -> Iterator[Problem]:
    exercise = step.exercise
    if exercise is None:
        return
    here = (*where, "exercise")
    try:
        yield from _CHECKS[exercise.type](file, exercise, here)
    except ExpressionError as error:
        yield file.problem(here, "answer/formula", str(error))


def _same_words(word: str) -> str:
    return re.sub(r"[\W_]+", " ", word).strip().casefold() or word.strip()


def _twice(file: File, words: list[tuple[str, tuple]], what: str) -> Iterator[Problem]:
    seen: dict[str, str] = {}
    for word, where in words:
        key = _same_words(word)
        if key in seen:
            yield file.problem(where, "answer/twice", f"“{word}” is there twice among the {what}, so a learner can't tell which one counts.")
        seen[key] = word


def _holds(source: str) -> bool:
    """Whether a statement such as `sin(x)^2 + cos(x)^2 == 1` is true, wherever it has a value."""
    tree = algebra.parse(source)
    if tree[0] not in ("==", "!=", "<", ">", "<=", ">="):
        raise ExpressionError(f"“{source}” is not a statement. Compare two sides, such as 2 + 2 == 4.")
    names = _names(tree)
    spots = expr.sample({name: (0.3, 2.7) for name in names}) if names else [{}]
    compared = 0
    if tree[0] == "==" and names:
        if algebra.is_basic(tree):
            return expr.same(tree[1], tree[2], {name: (0.3, 2.7) for name in names})
    left, right = algebra.values(tree[1], spots), algebra.values(tree[2], spots)
    for a, b in zip(left, right, strict=True):
        if a is None or b is None:
            continue
        compared += 1
        if expr.evaluate((tree[0], ("number", a), ("number", b)), {}) is not True and not (tree[0] == "==" and abs(a - b) < 1e-9):
            return False
    if not compared:
        raise ExpressionError(f"“{source}” has no value to compare.")
    return True


def _names(tree: tuple) -> set[str]:
    """The free variables of a check, without the ones an integral or a sum uses up."""
    if tree[0] == "call" and tree[1] in ("integrate", "sum", "product", "limit", "root") and len(tree) > 4:
        inside = _names(tree[2]) - _names(tree[3])
        return inside.union(*(_names(part) for part in tree[4:]))
    if tree[0] == "name":
        return expr.names(tree)
    return set().union(*(_names(part) for part in tree[1:] if isinstance(part, tuple)), set())


def _check_statement(file: File, source: str, expected: bool, where: tuple) -> Iterator[Problem]:
    try:
        holds = _holds(source)
    except ExpressionError as error:
        yield file.problem(where, "answer/formula", str(error))
        return
    if holds != expected:
        message = f"“{source}” is {'true' if holds else 'false'}, but the exercise says otherwise."
        yield file.problem(where, "answer/check", message)


# --- one function for each type -------------------------------------------------------------------


def _choice(file: File, exercise: schema.Choice, here: tuple) -> Iterator[Problem]:
    right = [option for option in exercise.options if option.correct]
    if not right:
        yield file.problem((*here, "options"), "answer/none-right", "No option is marked `correct: true`.")
    if exercise.pick == "one" and len(right) > 1:
        message = "More than one option is marked as correct. Keep one, or write `pick: many`."
        yield file.problem((*here, "options"), "answer/one-right", message)
    if exercise.pick == "many" and len(right) == len(exercise.options):
        yield file.problem((*here, "options"), "answer/all-right", "Every option is correct, so there is nothing to decide.")
    for n, option in enumerate(exercise.options):
        if (option.text is None) == (option.picture is None):
            yield file.problem((*here, "options", n), "answer/option", "An option has either a `text` or a `picture`.")
        if option.check:
            yield from _check_statement(file, option.check, option.correct, (*here, "options", n, "check"))
    words = [(option.text, (*here, "options", n, "text")) for n, option in enumerate(exercise.options) if option.text]
    yield from _twice(file, words, "options")


def _predict(file: File, exercise: schema.Predict, here: tuple) -> Iterator[Problem]:
    yield from _twice(file, [(item.text, (*here, "items", n)) for n, item in enumerate(exercise.items)], "items")
    for n, item in enumerate(exercise.items):
        if not item.check:
            continue
        where = (*here, "items", n, "check")
        try:
            before, after = (algebra.values(algebra.parse(side), [{}])[0] for side in (item.check.before, item.check.after))
        except ExpressionError as error:
            yield file.problem(where, "answer/formula", str(error))
            continue
        if before is None or after is None:
            yield file.problem(where, "answer/formula", "One side of the check has no value.")
            continue
        goes = "same" if expr.close(before, after) else "up" if after > before else "down"
        if goes != item.goes:
            message = f"It goes from {before:g} to {after:g}, so “goes” should be {goes}, not {item.goes}."
            yield file.problem(where, "answer/check", message)


def _number(file: File, exercise: schema.Number, here: tuple) -> Iterator[Problem]:
    if exercise.check is None:
        if exercise.from_ is None:
            message = "Nothing backs this number. Add a `check` that works it out, or `from: <evidence id>` when a source states it."
            yield file.problem(here, "answer/no-check", message)
    else:
        yield from _check_number(file, exercise, here)
    for n, slip in enumerate(exercise.wrong):
        limits = [value for value in (slip.answer, slip.above, slip.below) if value is not None]
        if len(limits) != 1:
            message = "Say which answers this is a reply to: one number with `answer`, or all of them `above` or `below` a limit."
            yield file.problem((*here, "wrong", n), "answer/no-reply", message)
        elif slip.answer is not None and marking.number_is_right(exercise, slip.answer):
            message = f"{slip.answer:g} is listed as a mistake, but the tolerance accepts it as right."
            yield file.problem((*here, "wrong", n), "answer/wrong-is-right", message)
        elif (slip.above is not None and slip.above < exercise.answer) or (slip.below is not None and slip.below > exercise.answer):
            message = f"The right answer, {exercise.answer:g}, lies in this range as well. Move the limit to the other side of it."
            yield file.problem((*here, "wrong", n), "answer/wrong-is-right", message)
    exact = [(repr(slip.answer), (*here, "wrong", n)) for n, slip in enumerate(exercise.wrong) if slip.answer is not None]
    yield from _twice(file, exact, "mistakes")
    yield from _enough_slips(file, exercise, here)


def _enough_slips(file: File, exercise: schema.Number | schema.FormulaExercise, here: tuple) -> Iterator[Problem]:
    if len(exercise.wrong) < 2:
        message = "Think of two slips that people really make, and answer each under `wrong`. `otherwise` is only for the ones nobody expects."
        yield file.problem((*here, "wrong") if exercise.wrong else here, "answer/no-reply", message)


def _check_number(file: File, exercise: schema.Number, here: tuple) -> Iterator[Problem]:
    where = (*here, "check")
    try:
        tree = algebra.parse(exercise.check)
        if tree[0] == "number" or (tree[0] == "minus" and tree[1][0] == "number"):
            yield file.problem(where, "answer/same-road", "This check only repeats a number. Work the answer out from what is given.")
            return
        if algebra.is_basic(tree):
            value = units.work_out(tree, exercise.given, exercise.unit)
        else:
            value = _long_check(tree, exercise)
    except units.UnitError as error:
        yield file.problem(where, "answer/units", str(error))
        return
    except ExpressionError as error:
        yield file.problem(where, "answer/formula", str(error))
        return
    if not marking.number_is_right(exercise, value):
        unit = f" {exercise.unit}" if exercise.unit else ""
        yield file.problem(where, "answer/check", f"The check gives {value:.6g}{unit}, but the answer says {exercise.answer:g}{unit}.")


def _long_check(tree: tuple, exercise: schema.Number) -> float:
    try:
        given = {name: float(value) for name, value in exercise.given.items()}
    except ValueError:
        raise ExpressionError("A check with integrals, derivatives or matrices takes plain numbers under `given`, without units.") from None
    value = algebra.values(tree, [given])[0]
    if value is None:
        raise ExpressionError("The check has no value.")
    return value * 100 if exercise.unit == "%" else value


def _formula(file: File, exercise: schema.FormulaExercise, here: tuple) -> Iterator[Problem]:
    known = set(exercise.symbols)
    ranges = marking.ranges(exercise)
    for name, (low, high) in ranges.items():
        if low >= high:
            yield file.problem((*here, "symbols", name), "answer/range", f"“{name}” needs a range, with `from` below `to`.")
            return
    answer = expr.parse(exercise.answer)
    _only_known(answer, known)
    for name in sorted(known - expr.names(answer)):
        message = f"The answer doesn't use “{name}”. Take it out of `symbols`, unless it is there to tempt."
        yield file.problem((*here, "symbols", name), "answer/unused-symbol", message, WARNING)

    where = (*here, "check")
    try:
        check = algebra.parse(exercise.check)
        if check == answer:
            message = "The check is the answer again, so it proves nothing. Reach it on another road, such as a derivative, a sum or an equation it must satisfy."
            yield file.problem(where, "answer/same-road", message)
        else:
            _only_known(check, known | {"answer"}, _names)
            if not _formula_holds(check, answer, ranges):
                yield file.problem(where, "answer/check", f"The answer {exercise.answer} doesn't agree with its check.")
    except ExpressionError as error:
        yield file.problem(where, "answer/formula", str(error))

    for n, slip in enumerate(exercise.wrong):
        try:
            tree = expr.parse(slip.answer)
            _only_known(tree, known)
            same = expr.same(answer, tree, ranges)
        except ExpressionError as error:
            yield file.problem((*here, "wrong", n), "answer/formula", str(error))
            continue
        if same:
            message = f"{slip.answer} is listed as a mistake, but it equals the right answer."
            yield file.problem((*here, "wrong", n), "answer/wrong-is-right", message)
    yield from _enough_slips(file, exercise, here)


def _only_known(tree: tuple, known: set[str], names=expr.names) -> None:
    unknown = names(tree) - known
    if unknown:
        name = sorted(unknown)[0]
        raise ExpressionError(f"“{name}” is not explained under `symbols`.{closest(name, known)}")


def _formula_holds(check: tuple, answer: tuple, ranges: dict[str, tuple[float, float]]) -> bool:
    spots = expr.sample(ranges)
    sides = (check[1], check[2]) if check[0] == "==" else (check, answer)
    left, right = (algebra.values(side, spots, answer) for side in sides)
    pairs = [(a, b) for a, b in zip(left, right, strict=True) if a is not None or b is not None]
    if not pairs:
        raise ExpressionError("The check has no value anywhere in the ranges given under `symbols`.")
    if any(a is None or b is None for a, b in pairs):
        return False
    scale = max(max(abs(a), abs(b)) for a, b in pairs)
    return all(abs(a - b) <= 1e-8 * max(abs(a), abs(b)) + 1e-11 * scale for a, b in pairs)


def _fill(file: File, exercise: schema.Fill, here: tuple) -> Iterator[Problem]:
    gaps = parse_text(exercise.text, gaps=True).gaps
    if not gaps:
        message = "The text has no gap. Put the words to find in double brackets, such as [[energy]]."
        yield file.problem((*here, "text"), "answer/no-gap", message)
    if len(gaps) > 5:
        yield file.problem((*here, "text"), "answer/many-gaps", "Five gaps are enough for one step.")
    words = [(gap, (*here, "text")) for gap in dict.fromkeys(gaps)]
    words += [(tile, (*here, "extra", n)) for n, tile in enumerate(exercise.extra)]
    yield from _twice(file, words, "tiles")
    if not exercise.extra and len(set(gaps)) < 3:
        yield file.problem(here, "answer/no-choice", "Add one or two wrong tiles under `extra`, so there is something to decide.")
    tiles = [*gaps, *exercise.extra]
    for n, slip in enumerate(exercise.wrong):
        if not slip.tile and not slip.gap:
            message = "Say which words this is a reply to, with a `tile`, a `gap` or both."
            yield file.problem((*here, "wrong", n), "answer/no-reply", message)
        for word, known, what in ((slip.tile, tiles, "one of the tiles"), (slip.gap, gaps, "a word in double brackets")):
            if word and word not in known:
                message = f"“{word}” is not {what}.{closest(word, known)}"
                yield file.problem((*here, "wrong", n), "answer/unknown-tile", message)
    for gap in dict.fromkeys(gaps):
        silent = [tile for tile in dict.fromkeys(tiles) if tile != gap and not _answers(exercise, gap, tile)]
        if silent:
            message = (
                f"Nobody hears why “{silent[0]}” is wrong in the gap for “{gap}”. Add a reply under `wrong` with this `tile`, "
                f"or one with `gap: {gap}` for every word that has none of its own."
            )
            yield file.problem((*here, "wrong") if exercise.wrong else here, "answer/no-reply", message)


def _answers(exercise: schema.Fill, gap: str, tile: str) -> bool:
    return any(slip.tile in (None, tile) and slip.gap in (None, gap) for slip in exercise.wrong if slip.tile or slip.gap)


def _order(file: File, exercise: schema.Order, here: tuple) -> Iterator[Problem]:
    items = [item if isinstance(item, schema.OrderItem) else schema.OrderItem(text=item) for item in exercise.items]
    yield from _twice(file, [(item.text, (*here, "items", n)) for n, item in enumerate(items)], "items")
    for n, item in enumerate(items[1:], 1):
        if not item.say:
            message = "Add a `say`: why does this come after the one before it? Learners read it when they put the two the wrong way round."
            yield file.problem((*here, "items", n), "answer/no-reply", message)
    values = [item.value for item in items]
    if not any(values):
        return
    if not all(values):
        yield file.problem((*here, "items"), "answer/order", "Give every item a `value`, or none.")
        return
    worked_out = [algebra.values(algebra.parse(value), [{}])[0] for value in values]
    if None in worked_out:
        yield file.problem((*here, "items"), "answer/formula", "One of the values can't be worked out.")
        return
    steps = [b - a for a, b in itertools.pairwise(worked_out)]
    if not (all(step > 0 for step in steps) or all(step < 0 for step in steps)):
        shown = ", ".join(f"{value:g}" for value in worked_out)
        yield file.problem((*here, "items"), "answer/order", f"The values must go up all the way or down all the way: {shown}.")


def _sort(file: File, exercise: schema.Sort, here: tuple) -> Iterator[Problem]:
    words = [
        (item.text, (*here, "groups", g, "items", n)) for g, group in enumerate(exercise.groups) for n, item in enumerate(group.items)
    ]
    yield from _twice(file, words, "items")
    yield from _twice(file, [(group.name, (*here, "groups", g)) for g, group in enumerate(exercise.groups)], "groups")
    if not 2 <= len(words) <= 8:
        yield file.problem((*here, "groups"), "answer/many-items", f"Sort between 2 and 8 items, not {len(words)}.")


def _label(file: File, exercise: schema.Label, here: tuple) -> Iterator[Problem]:
    words = [(place.name, (*here, "places", n, "name")) for n, place in enumerate(exercise.places)]
    words += [(name, (*here, "extra", n)) for n, name in enumerate(exercise.extra)]
    yield from _twice(file, words, "names")
    for n, place in enumerate(exercise.places):
        if re.search(rf"\b{re.escape(place.name)}\b", place.find, re.IGNORECASE):
            message = f"“find” says the name “{place.name}”. Describe where the place is instead, for somebody who can't see the drawing."
            yield file.problem((*here, "places", n, "find"), "answer/given-away", message)
        if not place.say:
            message = "Add a `say` for a learner who gave this place another name: what is there to notice, without saying its name?"
            yield file.problem((*here, "places", n), "answer/no-reply", message)


def _spot(file: File, exercise: schema.Spot, here: tuple) -> Iterator[Problem]:
    if bool(exercise.lines) == bool(exercise.places) or bool(exercise.places) != bool(exercise.figure):
        yield file.problem(here, "answer/spot", "Use either `lines`, or a `figure` with `places`.")
        return
    parts = exercise.lines or exercise.places
    name = "lines" if exercise.lines else "places"
    if len(parts) < 2:
        yield file.problem((*here, name), "answer/spot", f"Give at least two {name}.")
    if sum(part.correct for part in parts) != 1:
        yield file.problem((*here, name), "answer/one-right", f"Mark exactly one of the {name} with `correct: true`.")
    for n, line in enumerate(exercise.lines):
        if line.check:
            # the line to find is the wrong one, so its statement must be false
            yield from _check_statement(file, line.check, not line.correct, (*here, "lines", n, "check"))
    yield from _twice(file, [(part.text if exercise.lines else part.part, (*here, name, n)) for n, part in enumerate(parts)], name)


def _explore(file: File, exercise: schema.Explore, here: tuple) -> Iterator[Problem]:
    controls = {control.id: control for control in exercise.controls}
    for n, control in enumerate(exercise.controls):
        where = (*here, "controls", n)
        if control.from_ >= control.to:
            yield file.problem(where, "answer/range", f"“{control.id}” needs a range, with `from` below `to`.")
            return
        if not _reaches(control, control.start):
            yield file.problem(where, "answer/reach", f"“{control.id}” can't start at {control.start:g}: its steps never land there.")
            return
    if set(exercise.solution) != set(controls):
        yield file.problem((*here, "solution"), "answer/reach", f"“solution” must give one value for each control: {', '.join(controls)}.")
        return
    for name, value in exercise.solution.items():
        if not _reaches(controls[name], value):
            message = f"“{name}” can't be set to {value:g}. It goes from {controls[name].from_:g} to {controls[name].to:g} in steps of {controls[name].step:g}."
            yield file.problem((*here, "solution", name), "answer/reach", message)
            return

    known = set(controls)
    for name, formula in exercise.values.items():
        _only_defined(expr.parse(formula), known)
        known.add(name)
    for goal in marking.goals(exercise):
        tree = expr.parse(goal)
        _only_defined(tree, known)
        if tree[0] not in expr.COMPARISONS:
            message = f"“{goal}” is not a condition. Compare two sides, such as abs(x - 3) < 0.1."
            yield file.problem((*here, "goal"), "answer/goal", message)
            return
    for readout in exercise.readouts:
        _only_defined(expr.parse(readout.value), known)
    if exercise.graph:
        yield from check_plot(file, exercise.graph, (*here, "graph"), known)

    if not marking.is_right(exercise, exercise.solution):
        yield file.problem((*here, "goal"), "answer/goal", "The solution doesn't meet the goal.")
        return
    if marking.is_right(exercise, {name: control.start for name, control in controls.items()}):
        message = "The goal is met before the learner moves anything. Start somewhere else."
        yield file.problem((*here, "controls"), "answer/goal-at-start", message)
        return
    share = _share_that_works(exercise)
    if share > 0.25:
        message = f"{share:.0%} of all positions meet the goal, so guessing works. Make it more exact."
        yield file.problem((*here, "goal"), "answer/goal-loose", message, WARNING)
    yield from _replies_while_moving(file, exercise, here, known)


def _replies_while_moving(file: File, exercise: schema.Explore, here: tuple, known: set[str]) -> Iterator[Problem]:
    """Wherever the controls stand, a learner who checks too early reads something that fits this place."""
    if len(exercise.wrong) < 2:
        message = "Reply to at least two wrong places under `wrong`, each with a condition such as `when: reach < 5`: too little and too much, for example."
        yield file.problem((*here, "wrong") if exercise.wrong else here, "answer/no-reply", message)
        return
    trees = [expr.parse(slip.when) for slip in exercise.wrong]
    for n, tree in enumerate(trees):
        _only_defined(tree, known)
        if tree[0] not in expr.COMPARISONS:
            message = f"“{exercise.wrong[n].when}” is not a condition. Compare two sides, such as reach < 5."
            yield file.problem((*here, "wrong", n), "answer/goal", message)
            return
    used = set()
    silent = None
    for spot in _spots(exercise):
        if marking.is_right(exercise, spot):
            continue
        values = marking.explore_values(exercise, spot)
        hit = next((n for n, tree in enumerate(trees) if expr.evaluate(tree, values) is True), None)
        used.add(hit)
        if hit is None and silent is None:
            silent = ", ".join(f"{name} = {value:g}" for name, value in spot.items())
    if silent:
        message = f"Nobody hears why {silent} is wrong. Widen a condition under `wrong`, or add one."
        yield file.problem((*here, "wrong"), "answer/no-reply", message)
    for n, slip in enumerate(exercise.wrong):
        if n not in used:
            message = f"No learner ever reads the reply for “{slip.when}”: an earlier one always comes first, or it never happens."
            yield file.problem((*here, "wrong", n), "answer/unused-reply", message)


def _only_defined(tree: tuple, known: set[str]) -> None:
    unknown = expr.names(tree) - known
    if unknown:
        name = sorted(unknown)[0]
        raise ExpressionError(f"“{name}” is neither a control nor a value.{closest(name, known)}")


def _reaches(control: schema.Control, value: float) -> bool:
    if not control.from_ <= value <= control.to:
        return False
    steps = (value - control.from_) / control.step
    return abs(steps - round(steps)) < 1e-6


def _spots(exercise: schema.Explore) -> Iterator[dict[str, float]]:
    """Where the controls can stand: every place, or many of them when there are too many."""
    positions = [marking.settings(control) for control in exercise.controls]
    every = max(1, math.prod(len(places) for places in positions) // _POSITIONS)
    names = [control.id for control in exercise.controls]
    for spot in itertools.islice(itertools.product(*positions), 0, None, every):
        yield dict(zip(names, spot, strict=True))


def _share_that_works(exercise: schema.Explore) -> float:
    met = [marking.is_right(exercise, spot) for spot in _spots(exercise)]
    return sum(met) / len(met)


def check_plot(file: File, plot: schema.Plot, where: tuple, known: set[str] = frozenset()) -> Iterator[Problem]:
    """A graph has sensible axes, and every curve and point can be drawn."""
    for name, axis in (("x", plot.x), ("y", plot.y)):
        if axis.from_ >= axis.to:
            yield file.problem((*where, name), "graph/range", f"The {name} axis needs a range, with `from` below `to`.")
            return
        if axis.scale == "log" and axis.from_ <= 0:
            yield file.problem((*where, name), "graph/range", f"A log scale can't start at {axis.from_:g}.")
            return
    if not plot.curves and not plot.points:
        yield file.problem(where, "graph/empty", "The graph shows neither a curve nor a point.")
    for n, curve in enumerate(plot.curves):
        tree = expr.parse(curve.y)
        _only_defined(tree, set(known) | {"x"})
        if known:
            continue
        spots = [plot.x.from_ + (plot.x.to - plot.x.from_) * i / 60 for i in range(61)]
        heights = [expr.evaluate(tree, {"x": x}) for x in spots]
        if not any(y is not None and plot.y.from_ <= y <= plot.y.to for y in heights):
            message = f"The curve “{curve.label}” never enters the graph. Check its formula and the ranges."
            yield file.problem((*where, "curves", n), "graph/outside", message)
    for n, point in enumerate(plot.points):
        for source in (point.x, point.y):
            _only_defined(expr.parse(source), set(known))
        if known:
            continue
        x, y = (expr.evaluate(expr.parse(source), {}) for source in (point.x, point.y))
        if x is None or y is None or not (plot.x.from_ <= x <= plot.x.to and plot.y.from_ <= y <= plot.y.to):
            yield file.problem((*where, "points", n), "graph/outside", "This point lies outside the graph.")


_CHECKS = {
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
