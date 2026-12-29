"""The small formula language that lessons, the app and the checks share.

    numbers  names  + - * / ^  ( )  functions such as sqrt(x)  comparisons such as a < b

`2x` and `2(x + 1)` mean multiplication. Nothing is ever run as code: a formula is read into a tree
and worked out piece by piece. `tools/runtime/expr.js` does the same in the app, and
`tools/tests/vectors/expressions.json` holds the examples that both must agree on.
"""

from __future__ import annotations

import math
import random
import re
from collections.abc import Mapping

MAX_LENGTH = 2000
MAX_DEPTH = 60
CLOSE = 1e-9
REST = 1e-14  # of the larger part: what rounding can leave behind when two parts cancel

CONSTANTS = {"pi": math.pi, "e": math.e}


class ExpressionError(Exception):
    """The formula can't be read, or uses a name that nobody defined."""


def _whole(value: float) -> int:
    if value < 0 or value != int(value) or value > 170:
        raise ValueError
    return int(value)


def _choose(n: float, k: float) -> float:
    return float(math.comb(_whole(n), _whole(k)))


def _exact(function):
    """sin(pi) is 0, and not 1.2e-16, because pi has only 16 digits here."""

    def exact(angle: float) -> float:
        value = function(angle)
        return 0.0 if abs(value) <= REST * abs(angle) else value

    return exact


# name: (function, fewest arguments, most arguments)
FUNCTIONS = {
    "sqrt": (math.sqrt, 1, 1),
    "cbrt": (math.cbrt, 1, 1),
    "exp": (math.exp, 1, 1),
    "ln": (math.log, 1, 1),
    "log10": (math.log10, 1, 1),
    "log2": (math.log2, 1, 1),
    "sin": (_exact(math.sin), 1, 1),
    "cos": (_exact(math.cos), 1, 1),
    "tan": (_exact(math.tan), 1, 1),
    "asin": (math.asin, 1, 1),
    "acos": (math.acos, 1, 1),
    "atan": (math.atan, 1, 1),
    "sinh": (math.sinh, 1, 1),
    "cosh": (math.cosh, 1, 1),
    "tanh": (math.tanh, 1, 1),
    "abs": (abs, 1, 1),
    "floor": (math.floor, 1, 1),
    "ceil": (math.ceil, 1, 1),
    "round": (lambda x: math.floor(x + 0.5), 1, 1),
    "factorial": (lambda n: float(math.factorial(_whole(n))), 1, 1),
    "choose": (_choose, 2, 2),
    "min": (min, 2, 20),
    "max": (max, 2, 20),
}
COMPARISONS = ("==", "!=", "<=", ">=", "<", ">")

_TOKEN = re.compile(
    r"\s*(?:(?P<number>(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)(?![\d.])"
    r"|(?P<name>[A-Za-z][A-Za-z0-9_]*)"
    r"|(?P<sign>==|!=|<=|>=|[-+*/^(),<>\[\]]))"
)


class Parser:
    """A formula becomes nested tuples, such as ("+", ("number", 1), ("name", "x"))."""

    def __init__(self, source: str, functions: Mapping[str, tuple] = FUNCTIONS, lists: bool = False):
        self.functions = functions
        self.lists = lists
        self.depth = 0
        self.tokens = self._read(str(source))
        self.at = 0

    def _read(self, source: str) -> list[tuple[str, str]]:
        if len(source) > MAX_LENGTH:
            raise ExpressionError(f"The formula is longer than {MAX_LENGTH} characters.")
        tokens, position, source = [], 0, source.rstrip()
        while position < len(source):
            match = _TOKEN.match(source, position)
            if not match:
                left = source[position:].strip()
                if left.startswith("="):
                    raise ExpressionError("Use == to compare two sides.")
                raise ExpressionError(f"“{left[:12]}” can't be read in a formula.")
            tokens.append((match.lastgroup, match[match.lastgroup]))
            position = match.end()
        return tokens

    def peek(self) -> tuple[str, str]:
        return self.tokens[self.at] if self.at < len(self.tokens) else ("end", "")

    def take(self, sign: str | None = None) -> tuple[str, str]:
        token = self.peek()
        if sign is not None and token != ("sign", sign):
            found = f"“{token[1]}”" if token[1] else "the end"
            raise ExpressionError(f"Expected “{sign}” but found {found}.")
        self.at += 1
        return token

    def parse(self) -> tuple:
        if not self.tokens:
            raise ExpressionError("The formula is empty.")
        tree = self.comparison()
        kind, value = self.peek()
        if kind != "end":
            hint = " Write * between two factors." if kind in ("name", "number") or value == "(" else ""
            raise ExpressionError(f"“{value}” doesn't fit here.{hint}")
        return tree

    def comparison(self) -> tuple:
        left = self.sum()
        kind, value = self.peek()
        if kind == "sign" and value in COMPARISONS:
            self.take()
            right = self.sum()
            if self.peek()[0] == "sign" and self.peek()[1] in COMPARISONS:
                raise ExpressionError("Compare two sides only. Write a second condition on its own.")
            return (value, left, right)
        return left

    def sum(self) -> tuple:
        self.depth += 1
        if self.depth > MAX_DEPTH:
            raise ExpressionError("The formula is nested too deeply.")
        tree = self.product()
        while self.peek() in (("sign", "+"), ("sign", "-")):
            sign = self.take()[1]
            tree = (sign, tree, self.product())
        self.depth -= 1
        return tree

    def product(self) -> tuple:
        tree = self.signed()
        while True:
            token = self.peek()
            if token in (("sign", "*"), ("sign", "/")):
                sign = self.take()[1]
                tree = (sign, tree, self.signed())
            elif self._number_before() and (token[0] == "name" or token == ("sign", "(")):
                tree = ("*", tree, self.power())
            else:
                return tree

    def _number_before(self) -> bool:
        return self.at > 0 and self.tokens[self.at - 1][0] == "number"

    def signed(self) -> tuple:
        if self.peek() == ("sign", "-"):
            self.take()
            self.depth += 1
            if self.depth > MAX_DEPTH:
                raise ExpressionError("The formula is nested too deeply.")
            tree = ("minus", self.signed())
            self.depth -= 1
            return tree
        if self.peek() == ("sign", "+"):
            self.take()
            return self.signed()
        return self.power()

    def power(self) -> tuple:
        base = self.atom()
        if self.peek() == ("sign", "^"):
            self.take()
            self.depth += 1
            if self.depth > MAX_DEPTH:
                raise ExpressionError("The formula is nested too deeply.")
            tree = ("^", base, self.signed())
            self.depth -= 1
            return tree
        return base

    def atom(self) -> tuple:
        kind, value = self.take()
        if kind == "number":
            return ("number", float(value))
        if kind == "name":
            if self.peek() == ("sign", "(") or value in self.functions:
                return self.call(value)
            if value == "i":
                raise ExpressionError("“i” is kept for complex numbers, which formulas can't hold yet. Use another name.")
            return ("name", value)
        if (kind, value) == ("sign", "("):
            tree = self.sum()
            self.take(")")
            return tree
        if self.lists and (kind, value) == ("sign", "["):
            items = [self.sum()]
            while self.peek() == ("sign", ","):
                self.take()
                items.append(self.sum())
            self.take("]")
            return ("list", *items)
        raise ExpressionError(f"“{value}” doesn't fit here." if value else "The formula stops too early.")

    def call(self, name: str) -> tuple:
        if name not in self.functions:
            if name == "log":
                raise ExpressionError("“log” means different things in different fields. Write ln, log10 or log2.")
            raise ExpressionError(f"“{name}” is not a function that formulas know. For a product, write {name}*(…).")
        fewest, most = self.functions[name][1:3]
        self.take("(")
        items = [self.argument()]
        while self.peek() == ("sign", ","):
            self.take()
            items.append(self.argument())
        self.take(")")
        if not fewest <= len(items) <= most:
            raise ExpressionError(f"{name}() takes {fewest if fewest == most else f'{fewest} to {most}'} values, not {len(items)}.")
        return ("call", name, *items)

    def argument(self) -> tuple:
        return self.comparison() if self.lists else self.sum()


def parse(source: str | int | float) -> tuple:
    return Parser(source).parse()


def names(tree: tuple) -> set[str]:
    """The variables in a formula, without constants and functions."""
    if tree[0] == "name":
        return set() if tree[1] in CONSTANTS else {tree[1]}
    return set().union(*(names(part) for part in tree[1:] if isinstance(part, tuple)), set())


def evaluate(tree: tuple, where: Mapping[str, float]) -> float | bool | None:
    """The value of a formula, or None where it has none (such as 1/0) or gets too large."""
    try:
        value = _value(tree, where)
    except (ValueError, ZeroDivisionError, OverflowError):
        return None
    if isinstance(value, bool):
        return value
    return value if math.isfinite(value) else None


def _value(tree: tuple, where: Mapping[str, float]) -> float | bool:
    kind = tree[0]
    if kind == "number":
        return tree[1]
    if kind == "name":
        name = tree[1]
        if name in where:
            if where[name] is None:
                raise ValueError
            return float(where[name])
        if name in CONSTANTS:
            return CONSTANTS[name]
        raise ExpressionError(f"“{name}” is not defined here.")
    if kind == "minus":
        return -_value(tree[1], where)
    if kind == "call":
        return float(FUNCTIONS[tree[1]][0](*(_value(part, where) for part in tree[2:])))
    left, right = _value(tree[1], where), _value(tree[2], where)
    if not (math.isfinite(left) and math.isfinite(right)):
        raise ValueError
    if kind in "+-":
        value = left + right if kind == "+" else left - right
        return 0.0 if abs(value) <= REST * max(abs(left), abs(right)) else value
    if kind == "*":
        return left * right
    if kind == "/":
        return left / right
    if kind == "^":
        value = left**right
        if isinstance(value, complex):
            raise ValueError
        return value
    equal = close(left, right)
    return {
        "==": equal,
        "!=": not equal,
        "<": left < right and not equal,
        ">": left > right and not equal,
        "<=": left < right or equal,
        ">=": left > right or equal,
    }[kind]


def close(a: float, b: float) -> bool:
    """Equal up to rounding. Only the ratio counts, so 1e-31 and 2e-31 are different."""
    return math.isclose(a, b, rel_tol=CLOSE, abs_tol=1e-300)


def sample(symbols: Mapping[str, tuple[float, float]], count: int = 24) -> list[dict[str, float]]:
    """Places to compare two formulas. They are the same on every machine."""
    dice = random.Random(20261222)
    spots = []
    for _ in range(count):
        spots.append({name: low + (high - low) * dice.random() for name, (low, high) in sorted(symbols.items())})
    return spots


def same(a: tuple, b: tuple, symbols: Mapping[str, tuple[float, float]]) -> bool:
    """Whether two formulas have the same value wherever either of them has one."""
    compared = 0
    scale = 0.0
    pairs = []
    for spot in sample(symbols):
        left, right = evaluate(a, spot), evaluate(b, spot)
        if left is None and right is None:
            continue
        if left is None or right is None:
            return False
        compared += 1
        scale = max(scale, abs(left), abs(right))
        pairs.append((left, right))
    if not compared:
        raise ExpressionError("The formulas have no value anywhere in the ranges given under `symbols`.")
    # terms that cancel leave rounding noise, so differences are measured against the largest value
    return all(math.isclose(l, r, rel_tol=1e-9, abs_tol=scale * 1e-12) for l, r in pairs)
