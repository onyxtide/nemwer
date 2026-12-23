"""Works out the licence of a lesson from the sources it adapts (CONTRIBUTING.md has the rules)."""

from __future__ import annotations

import re
from collections.abc import Iterator

from .. import schema
from ..problems import WARNING, Problem
from ..repo import File, Repo, closest

OPEN = "CC-BY-SA-4.0"
NONCOMMERCIAL = "CC-BY-NC-SA-4.0"

_FREE = re.compile(r"(CC0-1\.0|CC-BY(-[1-4]\.\d)?|LicenseRef-public-domain|PDDL-1\.0|OGL-UK-\d\.0|MIT|BSD-[23]-Clause|Apache-2\.0)")
_SHARE_ALIKE = re.compile(r"CC-BY-SA(-[2-4]\.\d)?")
_NONCOMMERCIAL = re.compile(r"CC-BY-NC(-SA)?(-[1-4]\.\d)?")

# how the notes of a record say that the owner wants to be credited in set words
_SET_WORDS = re.compile(r"\bcredit (line|text|format|to|it as)\b|\bset line\b", re.IGNORECASE)


def kind(source: schema.Source) -> str:
    """What adapting this source does to a lesson: free, share-alike, noncommercial or closed."""
    if source.use in ("cite-only", "ask-first"):
        return "closed"
    if _FREE.fullmatch(source.licence):
        return "free" if source.use == "adapt" else "noncommercial"
    if _SHARE_ALIKE.fullmatch(source.licence):
        return "share-alike"
    if _NONCOMMERCIAL.fullmatch(source.licence):
        return "noncommercial"
    return "closed"


def wants_credit_line(source: schema.Source) -> bool:
    """Whether the owner asks for a credit in set words, as OpenStax does for every book made from its older text."""
    return source.ai_terms == "unclear" or bool(_SET_WORDS.search(f"{source.licence_note} {source.notes}"))


def adapted_sources(lesson: schema.Lesson) -> list[tuple[str, tuple]]:
    """Every source whose words, exercises or pictures the lesson reuses, with its place in the file."""
    found = [(item.source, ("adapted_from", n, "source")) for n, item in enumerate(lesson.adapted_from)]
    known = {source for source, _ in found}
    for part, where in _pictures(lesson):
        if part.credit and part.credit.source not in known:
            found.append((part.credit.source, (*where, "credit", "source")))
            known.add(part.credit.source)
    return found


def _pictures(part: schema.Part, where: tuple = ()) -> Iterator[tuple[schema.Part, tuple]]:
    if getattr(part, "credit", None) is not None:
        yield part, where
    for name in type(part).model_fields:
        value = getattr(part, name)
        for n, item in enumerate(value) if isinstance(value, list) else [(None, value)]:
            if isinstance(item, schema.Part):
                yield from _pictures(item, (*where, name) if n is None else (*where, name, n))


def check_licence(repo: Repo, file: File, lesson: schema.Lesson) -> Iterator[Problem]:
    kinds: dict[str, list[str]] = {}
    for name, where in adapted_sources(lesson):
        source = repo.source(name)
        if source is None:
            message = f"There is no record sources/records/{name}.yaml.{closest(name, repo.source_files)}"
            yield file.problem(where, "source/unknown", message)
            continue
        if source.ai_terms in ("ask-first", "forbidden"):
            message = f"“{name}” does not allow AI tools to use its text without permission. Use another source."
            yield file.problem(where, "source/ai-terms", message)
        elif source.ai_terms == "unclear":
            message = (
                f"What “{name}” says about AI is unclear. Adapt it only when nothing else covers the topic, "
                "and only pages that show the open licence themselves. sources/README.md has the rules."
            )
            yield file.problem(where, "source/ai-terms", message, WARNING)
        if source.checked_how == "index-only":
            message = f"Nobody has read the licence of “{name}” on its own pages yet. Read it there and correct its record, or adapt another source."
            yield file.problem(where, "licence/not-read", message)
        effect = kind(source)
        kinds.setdefault(effect, []).append(name)
        if effect == "closed":
            message = f"“{name}” ({source.licence}, {source.use}) can be cited but not adapted. Say it in your own words and move it to `evidence`."
            yield file.problem(where, "licence/not-open", message)

    credits = [(item, ("adapted_from", n)) for n, item in enumerate(lesson.adapted_from)]
    credits += [(part.credit, (*where, "credit")) for part, where in _pictures(lesson)]
    for credit, where in credits:
        source = repo.source(credit.source)
        if source and not credit.credit_line and wants_credit_line(source):
            message = f"“{credit.source}” asks for a credit in its own words. Copy them exactly into `credit_line`. Its record says more."
            yield file.problem(where, "licence/credit-line", message)

    if "noncommercial" in kinds and "share-alike" in kinds:
        message = (
            f"“{kinds['noncommercial'][0]}” forbids commercial use and “{kinds['share-alike'][0]}” demands that it is allowed. "
            "One lesson can't adapt both."
        )
        yield file.problem(("licence",), "licence/mixed", message)
        return
    needed = NONCOMMERCIAL if "noncommercial" in kinds else OPEN
    if lesson.licence != needed:
        why = f" because it adapts “{kinds['noncommercial'][0]}”" if needed == NONCOMMERCIAL else ""
        yield file.problem(("licence",), "licence/wrong", f"This lesson must be {needed}{why}.")
