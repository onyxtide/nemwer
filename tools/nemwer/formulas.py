"""Draws the formulas of lessons with KaTeX, to see that they can be read and to make them accessible."""

from __future__ import annotations

import json
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

RUNTIME = Path(__file__).resolve().parent.parent / "runtime"


class ToolMissing(Exception):
    """Node.js or its packages are not there."""


@dataclass(frozen=True)
class Drawn:
    mathml: str | None = None
    say: str | None = None
    error: str | None = None


_known: dict[tuple[str, bool], Drawn] = {}


def render(formulas: list[tuple[str, bool]]) -> list[Drawn]:
    """Each formula, given as its TeX and whether it stands on its own line, as MathML and in words."""
    new = [formula for formula in dict.fromkeys(formulas) if formula not in _known]
    if new:
        _known.update(zip(new, _run(new), strict=True))
    return [_known[formula] for formula in formulas]


def _run(formulas: list[tuple[str, bool]]) -> list[Drawn]:
    install()
    task = json.dumps([{"tex": tex, "block": block} for tex, block in formulas])
    done = subprocess.run(
        ["node", str(RUNTIME / "formulas.mjs")], input=task, capture_output=True, text=True, encoding="utf-8", timeout=300, check=False
    )
    if done.returncode:
        raise ToolMissing(f"The formulas could not be drawn:\n{done.stderr.strip()}")
    return [Drawn(**item) for item in json.loads(done.stdout)]


def install() -> None:
    """Fetches the packages of tools/runtime the first time they are needed."""
    if (RUNTIME / "node_modules" / "katex").is_dir():
        return
    if not shutil.which("node") or not shutil.which("npm"):
        raise ToolMissing("Install Node.js 20 or later: the formulas of a lesson are drawn with it.")
    done = subprocess.run(["npm", "ci", "--prefix", str(RUNTIME)], capture_output=True, text=True, check=False)
    if done.returncode:
        raise ToolMissing(f"`npm ci` failed in tools/runtime:\n{done.stderr.strip()}")
