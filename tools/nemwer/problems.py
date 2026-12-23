"""One finding of the checks: where it is, which rule it breaks, and what to do about it."""

from __future__ import annotations

from dataclasses import dataclass

ERROR = "error"
WARNING = "warning"
# Something that only a person or an independent reviewer can judge. It has to be rewritten, or
# cleared in review.yaml with a reason.
FLAG = "flag"
# A review that has not been done yet, or that no longer fits because the lesson has changed.
TODO = "todo"


@dataclass(frozen=True)
class Problem:
    path: str
    line: int
    rule: str
    message: str
    level: str = ERROR

    def __str__(self) -> str:
        return f"{self.path}:{self.line}  {self.level}  {self.rule}  {self.message}"
