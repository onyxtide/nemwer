"""Words, marks, citations and the meanings of terms."""

from __future__ import annotations

import re
from collections.abc import Iterator

from .. import formulas, schema
from ..problems import WARNING, Problem
from ..repo import File, Repo, closest
from ..text import parse

_SENTENCE_END = re.compile(r"(?<=[.!?])\s+|\n")
_LONG_SENTENCE = 35
# worn-out or belittling phrases: “simply” makes a learner who is stuck feel stupid
_PHRASES = re.compile(
    r"\b(in this lesson,? (we|you) will|delve|it is important to note|it should be noted|let's dive|dive in(to)?|"
    r"fascinating world|unlock the|in conclusion|as we all know|obviously|clearly,|simply|trivial(ly)?|needless to say|"
    r"of course,|game[- ]changer|tapestry)\b",
    re.IGNORECASE,
)
_COLOURS = r"(red|green|blue|yellow|orange|purple|violet|gold|golden|pink|grey|gray|navy)"
_COLOUR_ONLY = re.compile(
    rf"\b(the {_COLOURS} (line|curve|dot|point|bar|area|part|box|arrow|circle|square|one|ones|region|shape|label)s?"
    rf"|(shown|drawn|marked|coloured|highlighted) in {_COLOURS})\b",
    re.IGNORECASE,
)


def check_texts(file: File, part: schema.Part, cites_allowed: bool = True) -> Iterator[Problem]:
    """What is true for every text, in lessons and in maps."""
    for found in schema.texts(part):
        text = parse(found.text, gaps=isinstance(found.owner, schema.Fill) and found.field == "text")
        for slip in text.problems:
            yield file.problem(found.where, slip.rule, slip.message)
        name = found.where[-1] if isinstance(found.where[-1], str) else found.where[-2]
        if not found.rule.marks and _has_marks(text):
            yield file.problem(found.where, "text/plain", f"“{name}” is shown and read out as it is, so use plain words without marks.")
        if not cites_allowed and text.cites:
            yield file.problem(found.where, "text/plain", f"“{name}” can't hold a citation. List sources under `sources`.")
        if text.words > found.rule.hard:
            message = f"“{name}” has {text.words} words. The limit is {found.rule.hard}, and {found.rule.soft} is better."
            yield file.problem(found.where, "style/too-long", message)
        elif text.words > found.rule.soft:
            message = f"“{name}” has {text.words} words. Aim for {found.rule.soft} at most, so it fits on a phone."
            yield file.problem(found.where, "style/long", message, WARNING)
        if found.owner.__class__ in (schema.Evidence, schema.Adapted):
            continue
        for sentence in _SENTENCE_END.split(text.plain):
            if len(sentence.split()) > _LONG_SENTENCE:
                message = f"A sentence with {len(sentence.split())} words is hard to follow. Split it: “{sentence[:40]}…”"
                yield file.problem(found.where, "style/long-sentence", message, WARNING)
        phrase = _PHRASES.search(text.plain)
        if phrase:
            yield file.problem(found.where, "style/phrase", f"Leave out “{phrase[0]}”.", WARNING)
        colour = _COLOUR_ONLY.search(text.plain)
        if colour:
            message = f"“{colour[0]}” means nothing to somebody who can't tell the colours apart. Name the thing by its label or its place."
            yield file.problem(found.where, "access/colour-only", message, WARNING)


def formulas_in(text) -> list[tuple[str, bool]]:
    """The formulas of a parsed text, each with whether it stands on its own line."""
    alone = {block["tex"] for block in text.blocks if block["type"] == "formula"}
    return [(tex, tex in alone) for tex in text.maths]


def check_formulas(file: File, part: schema.Part) -> Iterator[Problem]:
    """KaTeX can draw every formula, so the app can too."""
    places = []
    for found in schema.texts(part):
        gaps = isinstance(found.owner, schema.Fill) and found.field == "text"
        places += [(found.where, formula) for formula in formulas_in(parse(found.text, gaps=gaps))]
    for (where, (tex, _)), drawn in zip(places, formulas.render([formula for _, formula in places]), strict=True):
        if drawn.error:
            yield file.problem(where, "text/formula", f"The formula “{tex}” can't be drawn. {drawn.error}")


def _has_marks(text) -> bool:
    if text.maths or text.cites or text.terms:
        return True
    return any(piece["type"] != "text" for block in text.blocks for piece in block.get("content", []))


def cited_in(part: schema.Part | str) -> list[str]:
    """The evidence ids cited anywhere in a part of a lesson."""
    if isinstance(part, str):
        return parse(part).cites
    return [cite for found in schema.texts(part) for cite in parse(found.text, gaps=True).cites]


def check_citations(repo: Repo, file: File, lesson: schema.Lesson) -> Iterator[Problem]:
    evidence = {item.id: item for item in lesson.evidence}
    used: set[str] = set()

    for found in schema.texts(lesson):
        for cite in parse(found.text, gaps=True).cites:
            used.add(cite)
            if cite not in evidence:
                message = f"Nothing under `evidence` has the id “{cite}”.{closest(cite, evidence)}"
                yield file.problem(found.where, "cite/unknown-evidence", message)

    for n, step in enumerate(lesson.steps):
        from_source = getattr(step.exercise, "from_", None)
        if from_source:
            used.add(from_source)
            if from_source not in evidence:
                message = f"Nothing under `evidence` has the id “{from_source}”.{closest(from_source, evidence)}"
                yield file.problem(("steps", n, "exercise", "from"), "cite/unknown-evidence", message)
        cites = cited_in(step) or ([from_source] if from_source else [])
        if not cites and not step.uncited:
            message = "This step cites no source. Add [@evidence-id] after the claim, or say in `uncited` why it needs none."
            yield file.problem(("steps", n), "cite/missing", message)
        if cites and step.uncited:
            message = "This step cites a source, so it doesn't need `uncited`."
            yield file.problem(("steps", n, "uncited"), "cite/reason-not-needed", message)
        if not step.unsettled:
            for cite in dict.fromkeys(cites):
                source = repo.source(evidence[cite].source) if cite in evidence else None
                if source and source.kind == "preprint":
                    message = f"“{source.id}” is a preprint, so it can only back an open question. Mark the step `unsettled: true` or find a settled source."
                    yield file.problem(("steps", n), "source/preprint", message)

    for n, point in enumerate(lesson.recap):
        if not cited_in(point):
            yield file.problem(("recap", n), "cite/missing", "Each point of the recap needs a citation.")
    for n, card in enumerate(lesson.cards):
        if not cited_in(card):
            yield file.problem(("cards", n), "cite/missing", "Each recall card needs a citation in its answer.")

    for n, item in enumerate(lesson.evidence):
        if item.id not in used:
            message = f"No text cites “{item.id}”. Cite it where it backs a claim, or take it out."
            yield file.problem(("evidence", n), "cite/unused-evidence", message)
        yield from _check_source(repo, file, item.source, ("evidence", n, "source"))
        source = repo.source(item.source)
        if item.quote and source and source.use not in ("adapt", "adapt-nc"):
            message = f"“{source.id}” has no open licence, so leave its exact words out and say it in your own under `says`."
            yield file.problem(("evidence", n, "quote"), "source/quote", message)


def _check_source(repo: Repo, file: File, name: str, where: tuple) -> Iterator[Problem]:
    source = repo.source(name)
    if source is None:
        if name in repo.source_files:
            broken = repo.source_files[name]
            yield file.problem(where, "source/broken", f"The record {broken.path} can't be read. Run `nemwer check {broken.path}`.")
            return
        message = f"There is no record sources/records/{name}.yaml.{closest(name, repo.source_files)}"
        yield file.problem(where, "source/unknown", message)
        return
    if source.ai_terms in ("ask-first", "forbidden"):
        message = f"“{name}” does not allow AI tools to use its text without permission. Use another source."
        yield file.problem(where, "source/ai-terms", message)
    elif source.ai_terms == "unclear":
        message = f"What “{name}” says about AI is unclear, so take facts from it but no wording. Its record explains why."
        yield file.problem(where, "source/ai-terms", message, WARNING)


def check_terms(file: File, lesson: schema.Lesson) -> Iterator[Problem]:
    terms = {term.id for term in lesson.terms}
    linked: set[str] = set()
    for found in schema.texts(lesson):
        for term in parse(found.text, gaps=True).terms:
            linked.add(term)
            if term not in terms:
                message = f"Nothing under `terms` has the id “{term}”.{closest(term, terms)}"
                yield file.problem(found.where, "text/unknown-term", message)
    for n, term in enumerate(lesson.terms):
        if term.id not in linked:
            message = f"No text links to “{term.id}”. Write [{term.term}](#{term.id}) where the word first appears."
            yield file.problem(("terms", n), "text/unused-term", message)
