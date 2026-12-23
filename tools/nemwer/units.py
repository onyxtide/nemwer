"""Works a formula out with its units, so that 9.8 m/s^2 times 2 s can only be a speed."""

from __future__ import annotations

from collections.abc import Mapping
from functools import lru_cache

import pint

from .expr import CONSTANTS, FUNCTIONS, ExpressionError


class UnitError(Exception):
    """The units don't fit, or a unit is not known."""


@lru_cache(maxsize=1)
def _registry() -> pint.UnitRegistry:
    return pint.UnitRegistry(autoconvert_offset_to_baseunit=False)


def read(value: str) -> pint.Quantity:
    """“9.8 m/s^2” or “3” as a quantity."""
    try:
        quantity = _registry().Quantity(value)
    except (pint.UndefinedUnitError, pint.DefinitionSyntaxError, pint.OffsetUnitCalculusError) as error:
        raise UnitError(f"“{value}” can't be read as a number with a unit: {error}.") from None
    except Exception:  # pint raises many kinds for text that is not a quantity
        raise UnitError(f"“{value}” can't be read as a number with a unit.") from None
    if not isinstance(quantity.magnitude, int | float):
        raise UnitError(f"“{value}” can't be read as a number with a unit.")
    return quantity


def work_out(tree: tuple, given: Mapping[str, str], unit: str | None) -> float:
    """The value of a formula in the unit of the answer."""
    quantities = {name: read(value) for name, value in given.items()}
    try:
        result = _value(tree, quantities)
        result = result if isinstance(result, pint.Quantity) else _registry().Quantity(result)
        return float(result.to(_unit(unit)).magnitude)
    except pint.DimensionalityError as error:
        have = error.dim1 or error.units1 or "no unit"
        raise UnitError(f"The check gives {str(have).strip(' ()')}, which can't be turned into {unit or 'a plain number'}.") from None
    except pint.OffsetUnitCalculusError:
        raise UnitError("Work with temperatures in kelvin (K) in a check.") from None
    except (ZeroDivisionError, OverflowError, ValueError) as error:
        raise UnitError(f"The check has no value: {error}.") from None


def _unit(unit: str | None):
    if not unit:
        return _registry().dimensionless
    if unit == "%":
        return _registry().percent
    try:
        return _registry().Unit(unit.replace("^", "**"))
    except Exception:  # pint raises many kinds for text that is not a unit
        raise UnitError(f"The unit “{unit}” is not known. Write it like m, km/h, mol/L or kg*m^2.") from None


def _value(tree: tuple, where: Mapping[str, pint.Quantity]):
    kind = tree[0]
    if kind == "number":
        return tree[1]
    if kind == "name":
        if tree[1] in where:
            return where[tree[1]]
        if tree[1] in CONSTANTS:
            return CONSTANTS[tree[1]]
        raise ExpressionError(f"“{tree[1]}” is not defined here. Add it under `given`.")
    if kind == "minus":
        return -_value(tree[1], where)
    if kind == "call":
        return _call(tree[1], [_value(part, where) for part in tree[2:]])
    left, right = _value(tree[1], where), _value(tree[2], where)
    if kind == "+":
        return left + right
    if kind == "-":
        return left - right
    if kind == "*":
        return left * right
    if kind == "/":
        return left / right
    if kind == "^":
        return left ** _plain(right)
    raise ExpressionError("A check of a number is a formula, not a comparison.")


def _plain(value) -> float:
    if isinstance(value, pint.Quantity):
        return float(value.to(_registry().dimensionless).magnitude)
    return float(value)


def _call(name: str, items: list):
    if name == "sqrt":
        return items[0] ** 0.5
    if name == "cbrt":
        return items[0] ** (1 / 3)
    if name == "abs":
        return abs(items[0])
    if name in ("min", "max"):
        return FUNCTIONS[name][0](*items)
    return FUNCTIONS[name][0](*(_plain(item) for item in items))
