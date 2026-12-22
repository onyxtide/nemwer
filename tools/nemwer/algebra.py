"""The longer formula language of a `check`: derivatives, integrals, limits, sums and matrices.

Learners and the app never see these functions. They let a check reach an answer on another road,
such as working out an integral when the answer was found with a rule.
"""

from __future__ import annotations

import math
import signal
from collections.abc import Mapping
from contextlib import contextmanager

import sympy

from . import expr
from .expr import ExpressionError

SECONDS = 20

MORE = {
    "diff": (None, 2, 3),
    "integrate": (None, 2, 4),
    "limit": (None, 3, 3),
    "sum": (None, 4, 4),
    "product": (None, 4, 4),
    "root": (None, 4, 4),
    "det": (None, 1, 1),
    "trace": (None, 1, 1),
    "rank": (None, 1, 1),
    "erf": (None, 1, 1),
    "gamma": (None, 1, 1),
}
FUNCTIONS = {**expr.FUNCTIONS, **MORE}


def parse(source: str) -> tuple:
    return expr.Parser(source, FUNCTIONS, lists=True).parse()


def is_basic(tree: tuple) -> bool:
    """Whether a formula uses only what the app knows too."""
    if tree[0] == "list" or (tree[0] == "call" and tree[1] in MORE):
        return False
    return all(is_basic(part) for part in tree[1:] if isinstance(part, tuple))


@contextmanager
def _time_limit():
    """Some integrals never end. Stops after a while where the system can do that."""
    if not hasattr(signal, "setitimer"):
        yield
        return

    def stop(*_):
        raise ExpressionError(f"The check takes longer than {SECONDS} seconds. Use a simpler one.")

    try:
        before = signal.signal(signal.SIGALRM, stop)
    except ValueError:  # not in the main thread
        yield
        return
    signal.setitimer(signal.ITIMER_REAL, SECONDS)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, before)


def values(tree: tuple, spots: list[Mapping[str, float]], answer: tuple | None = None) -> list[float | None]:
    """The value of a check at each spot. The name `answer` stands for the answer of the exercise."""
    with _time_limit():
        found = _symbolic(tree, answer)
        return [_number(found, spot) for spot in spots]


def _number(found: sympy.Expr, spot: Mapping[str, float]) -> float | None:
    free = {str(symbol) for symbol in found.free_symbols}
    unknown = free - set(spot)
    if unknown:
        raise ExpressionError(f"“{sorted(unknown)[0]}” is not defined here.")
    # exact numbers keep integrals and limits exact until the last step
    exact = {sympy.Symbol(name, real=True): sympy.Rational(str(value)) for name, value in spot.items()}
    value = sympy.N(found.subs(exact), 20)
    if value.has(sympy.nan, sympy.zoo, sympy.oo, -sympy.oo) or not value.is_number:
        return None
    number = complex(value)
    if abs(number.imag) > 1e-12 * max(1.0, abs(number.real)):
        return None
    return number.real if math.isfinite(number.real) else None


def _name(tree: tuple) -> sympy.Symbol:
    if tree[0] != "name":
        raise ExpressionError("Name the variable here, such as x in diff(x^2, x).")
    return sympy.Symbol(tree[1], real=True)


def _symbolic(tree: tuple, answer: tuple | None):
    kind = tree[0]

    def part(piece: tuple):
        return _symbolic(piece, answer)

    if kind == "number":
        value = tree[1]
        return sympy.Integer(int(value)) if value == int(value) and abs(value) < 1e15 else sympy.Rational(repr(value))
    if kind == "name":
        if tree[1] == "answer" and answer is not None:
            return part(answer)
        return {"pi": sympy.pi, "e": sympy.E}.get(tree[1], sympy.Symbol(tree[1], real=True))
    if kind == "minus":
        return -part(tree[1])
    if kind == "list":
        return [part(piece) for piece in tree[1:]]
    if kind == "call":
        return _call(tree[1], tree[2:], part)
    left, right = part(tree[1]), part(tree[2])
    if kind == "+":
        return left + right
    if kind == "-":
        return left - right
    if kind == "*":
        return left * right
    if kind == "/":
        return left / right
    if kind == "^":
        return left**right
    raise ExpressionError("Compare two sides only once, at the top of a check.")


def _call(name: str, parts: tuple, part) -> sympy.Expr:
    if name == "diff":
        times = int(parts[2][1]) if len(parts) == 3 and parts[2][0] == "number" else 1
        return sympy.diff(part(parts[0]), _name(parts[1]), times)
    if name == "integrate":
        if len(parts) == 3:
            raise ExpressionError("integrate() takes a formula and a variable, and then both limits or none.")
        variable = _name(parts[1])
        if len(parts) == 2:
            return sympy.integrate(part(parts[0]), variable)
        inside = part(parts[0])
        # the limits can use the same letter as the variable
        hidden = sympy.Dummy(variable.name, real=True)
        return sympy.Integral(inside.subs(variable, hidden), (hidden, part(parts[2]), part(parts[3]))).doit()
    if name == "limit":
        return sympy.limit(part(parts[0]), _name(parts[1]), part(parts[2]))
    if name in ("sum", "product"):
        make = sympy.summation if name == "sum" else sympy.product
        return make(part(parts[0]), (_name(parts[1]), part(parts[2]), part(parts[3])))
    if name == "root":
        inside, variable = part(parts[0]), _name(parts[1])
        low, high = float(part(parts[2])), float(part(parts[3]))
        try:
            return sympy.Float(sympy.nsolve(inside, variable, (low, high), solver="bisect", verify=False), 20)
        except ValueError:
            raise ExpressionError(f"root() needs a change of sign between {low:g} and {high:g}.") from None
    if name in ("det", "trace", "rank"):
        rows = part(parts[0])
        if not isinstance(rows, list) or not all(isinstance(row, list) for row in rows):
            raise ExpressionError(f"{name}() takes a matrix, such as [[1, 2], [3, 4]].")
        matrix = sympy.Matrix(rows)
        return {"det": matrix.det, "trace": matrix.trace, "rank": lambda: sympy.Integer(matrix.rank())}[name]()
    items = [part(piece) for piece in parts]
    simple = {
        "sqrt": sympy.sqrt,
        "cbrt": lambda x: sympy.real_root(x, 3),
        "exp": sympy.exp,
        "ln": sympy.log,
        "log10": lambda x: sympy.log(x, 10),
        "log2": lambda x: sympy.log(x, 2),
        "sin": sympy.sin,
        "cos": sympy.cos,
        "tan": sympy.tan,
        "asin": sympy.asin,
        "acos": sympy.acos,
        "atan": sympy.atan,
        "sinh": sympy.sinh,
        "cosh": sympy.cosh,
        "tanh": sympy.tanh,
        "abs": sympy.Abs,
        "floor": sympy.floor,
        "ceil": sympy.ceiling,
        "round": lambda x: sympy.floor(x + sympy.Rational(1, 2)),
        "factorial": sympy.factorial,
        "choose": sympy.binomial,
        "min": sympy.Min,
        "max": sympy.Max,
        "erf": sympy.erf,
        "gamma": sympy.gamma,
    }
    return simple[name](*items)
