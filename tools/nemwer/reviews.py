"""The second look at a lesson, by a reader who did not write it.

There are three sheets. On `questions` the reader answers every exercise without seeing the answers, on
`sources` they open each source and compare it with the claims that cite it, and on `reading` they judge
every step as a learner. `record` marks what comes back and keeps it in review.yaml next to the lesson.

Each entry carries a seal, a fingerprint of exactly what was reviewed. When that changes, the seal no
longer fits and only this part has to be looked at again.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from . import expr, marking, schema
from .checks.figures import pictures
from .problems import ERROR, TODO, Problem
from .repo import File, Repo, closest
from .text import parse
from .yamlfile import write_text

KINDS = ("questions", "sources", "reading")
# the reading review of everything that is not a step: title, outcomes, words, recap and cards
REST = "lesson"

# fields that are on no sheet, and those that are left out when somebody answers the questions
_FOR_AUTHORS = {"check", "given", "from"}
_NOT_ASKED = {"say", "right", "otherwise", "wrong", "hints", "about", "mixes_up", "challenge", "unsettled", "uncited"}


class RecordError(Exception):
    """A filled sheet can't be recorded."""


# --- seals ----------------------------------------------------------------------------------------


def seal(*parts: Any) -> str:
    text = json.dumps(parts, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def written(part: schema.Part, without: set[str] = frozenset()) -> Any:
    """What somebody wrote into a part of a file, for its seal. A field that was left alone is not in it, so that a new
    field of the format makes no review old."""

    def goes(key: str, value: Any) -> bool:
        # `from` names a piece of evidence, or it is the number where a range starts, which stays
        return key in without and not (key == "from" and not isinstance(value, str))

    def strip(value):
        if isinstance(value, dict):
            return {key: strip(item) for key, item in value.items() if not goes(key, item)}
        return [strip(item) for item in value] if isinstance(value, list) else value

    return strip(part.model_dump(by_alias=True, exclude_defaults=True))


def _files(repo: Repo, ref: str, step: schema.Step) -> list[str]:
    """Fingerprints of the drawings in a step."""
    found = []
    for name in sorted({picture.file for picture, where in pictures([step])}):
        path = repo.lesson_folder(ref) / name
        found.append(hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "")
    return found


@dataclass
class Claim:
    """A text that cites a piece of evidence."""

    text: str
    place: str
    around: dict[str, str]  # what somebody who sees only this claim has to know, each with a word that says what it is

    def for_seal(self) -> list[str]:
        """Without the words that say what is what, so that better ones make no review old."""
        return [self.text, *self.around.values()]


def _citing(lesson: schema.Lesson, evidence: str) -> list[Claim]:
    found = []
    for text in schema.texts(lesson):
        if evidence in parse(text.text, gaps=True).cites:
            step = lesson.steps[text.where[1]] if text.where[0] == "steps" else None
            around = {}
            if step and "exercise" in text.where:
                around = _around(step.exercise, text.owner)
            elif step and "visual" in text.where:
                around = _beside(step.visual)
            found.append(Claim(text.text, _place(lesson, text), around))
    for step in lesson.steps:
        if getattr(step.exercise, "from_", None) == evidence:
            found.append(Claim(f"{step.exercise.ask} {_solution(step.exercise)}", f"`{step.id}`, question and answer", {}))
    return found


def _around(exercise: Any, owner: Any) -> dict[str, str]:
    """The rest of the exercise, as far as a reply in it needs that."""
    if isinstance(exercise, schema.Predict):
        goes = owner.goes if isinstance(owner, schema.PredictItem) else ", ".join(item.goes for item in exercise.items)
        return {"Change": _plain(exercise.change), "Right answer, out of up, same and down": goes}
    if isinstance(exercise, schema.Sort):
        home = [group.name for group in exercise.groups if any(item is owner for item in group.items)]
        return {"Right answer": home[0]} if home else {}
    return {"Right answer": _solution(exercise)}


def _beside(visual: Any) -> dict[str, str]:
    """What a caption stands under, in words."""
    match visual:
        case schema.Table():
            return {"Table": "; ".join(" | ".join(_plain(cell) for cell in row) for row in [visual.columns, *visual.rows])}
        case schema.Model3D():
            return {"3D model": f"`assets/models/{visual.model}/poster.webp`"}
        case schema.Picture():
            return {f"Picture (`{visual.file}`)": visual.alt}
        case _:
            return {"Graph": _graph(visual)}


def _solution(exercise: Any) -> str:
    match exercise:
        case schema.Choice():
            return " and ".join(_plain(option.text) if option.text else option.picture.alt for option in exercise.options if option.correct)
        case schema.Number():
            return f"{exercise.answer:g} {exercise.unit or ''}".strip()
        case schema.FormulaExercise():
            return exercise.answer
        case schema.Fill():
            return _plain(re.sub(r"\[\[(.+?)\]\]", r"\1", exercise.text))
        case schema.Order():
            return ", then ".join(_plain(item.text if isinstance(item, schema.OrderItem) else item) for item in exercise.items)
        case schema.Label():
            return ". ".join(f"{place.name}: {place.find}" for place in exercise.places)
        case schema.Spot():
            return next((_plain(line.text) for line in exercise.lines if line.correct), "") or next(
                (place.find for place in exercise.places if place.correct), ""
            )
        case _:
            return ", ".join(f"{name} = {value:g}" for name, value in exercise.solution.items())


def _place(lesson: schema.Lesson, text: schema.Found) -> str:
    """Where a text stands, for somebody who sees nothing else of the lesson."""
    part, n, *way = (*text.where, None)
    if part == "cards":
        return f"Card `{lesson.cards[n].id}`, answer to “{_plain(lesson.cards[n].ask)}”"
    if part == "terms":
        return f"Word list, “{lesson.terms[n].term}”"
    if part != "steps":
        return part.replace("_", " ").capitalize()
    step = lesson.steps[n]
    if way[0] != "exercise":
        return f"`{step.id}`, {way[0].replace('_', ' ')}"
    ask = _plain(step.exercise.ask)
    names = {"right": "after the right answer to", "otherwise": "after a wrong answer to", "hints": "hint for"}
    if text.field in names:
        return f"`{step.id}`, {names[text.field]} “{ask}”"
    owner = text.owner
    about = next((value for name in ("text", "find", "tile", "answer", "when") if (value := getattr(owner, name, None)) is not None), None)
    limits = [f"{name} {value:g}" for name in ("above", "below") if (value := getattr(owner, name, None)) is not None]
    if text.field == "say" and limits:
        return f"`{step.id}`, about answers {limits[0]} in “{ask}”"
    if text.field == "say" and (gap := getattr(owner, "gap", None)):
        about = f"{about or 'another word'}” in the gap for “{gap}"
    if text.field != "say" or about is None:
        return f"`{step.id}`, in “{ask}”"
    return f"`{step.id}`, about “{about if isinstance(about, float) else _plain(about)}” in “{ask}”"


def seals(repo: Repo, ref: str, lesson: schema.Lesson, kind: str) -> dict[str, str]:
    """The parts that a kind of review looks at, each with its seal."""
    if kind == "questions":
        return {
            step.id: seal(written(step, without=_NOT_ASKED | _FOR_AUTHORS), _files(repo, ref, step)) for step in lesson.steps if step.exercise
        }
    if kind == "sources":
        found = {}
        for item in lesson.evidence:
            source = repo.source(item.source)
            found[item.id] = seal(written(item), work(source), [claim.for_seal() for claim in _citing(lesson, item.id)])
        return found
    found = {step.id: seal(written(step, without=_FOR_AUTHORS), _files(repo, ref, step)) for step in lesson.steps}
    whole = written(lesson)
    found[REST] = seal({name: whole.get(name) for name in ("title", "outcomes", "terms", "recap", "cards")})
    return found


def work(source: schema.Source | None) -> list[Any]:
    """Which work it is, for a seal."""
    return [source.title, source.doi, source.link, source.year] if source else []


def lesson_seal(repo: Repo, ref: str) -> str:
    """For an expert, who signs for the lesson as a whole."""
    lesson = _lesson(repo, ref)
    return seal(written(lesson), [_files(repo, ref, step) for step in lesson.steps])


def _lesson(repo: Repo, ref: str) -> schema.Lesson:
    lesson = repo.lesson(ref).model if ref in repo.lesson_refs else None
    if lesson is None:
        raise RecordError(f"There is no readable lesson “{ref}”.{closest(ref, repo.lesson_refs)}")
    return lesson


# --- what is still to do --------------------------------------------------------------------------


def _review(repo: Repo, ref: str) -> schema.Review:
    file = repo.review(ref)
    return file.model if file and file.model else schema.Review(format="review/1", lesson=ref.split("/")[1])


@dataclass
class Standing:
    """Where the review of one part stands."""

    done: bool
    entry: Any = None


def standing(repo: Repo, ref: str, kind: str) -> dict[str, Standing]:
    lesson = _lesson(repo, ref)
    review = _review(repo, ref)
    entries = {
        "questions": {item.step: item for item in review.answers},
        "sources": {item.evidence: item for item in review.sources},
        "reading": {item.part: item for item in review.reading},
    }[kind]
    found = {}
    for part, now in seals(repo, ref, lesson, kind).items():
        entry = entries.get(part)
        found[part] = Standing(entry is not None and entry.seal == now, entry)
    return found


def _passed(lesson: schema.Lesson, kind: str, part: str, entry: Any) -> bool:
    if kind == "questions":
        exercise = next(step.exercise for step in lesson.steps if step.id == part)
        return marking.is_right(exercise, entry.answer)
    return entry.verdict == ("supported" if kind == "sources" else "ok")


_ASKS = {
    "questions": "No independent reader has answered",
    "sources": "Nobody has compared the source with the claims for",
    "reading": "No independent reader has read",
}


def check_reviews(repo: Repo, ref: str, file: File, lesson: schema.Lesson) -> Iterator[Problem]:
    review_file = repo.review(ref)
    if review_file:
        yield from review_file.problems
    for kind in KINDS:
        waiting = []
        for part, state in standing(repo, ref, kind).items():
            if not state.done:
                waiting.append(part)
            elif not _passed(lesson, kind, part, state.entry):
                yield _failed(file, lesson, kind, part, state.entry)
        if waiting:
            message = f"{_ASKS[kind]}: {', '.join(waiting)}. Run `nemwer sheet {ref} {kind}`."
            yield file.problem((), f"review/{kind}", message, TODO)
    subject = repo.subjects.get(ref.split("/")[0])
    from .checks.licence import adapted_sources

    person_sources = sorted(
        {
            name
            for name in ({item.source for item in lesson.evidence} | {name for name, _ in adapted_sources(lesson)})
            if (source := repo.source(name)) is not None and source.person_check
        }
    )
    needed = bool(subject and subject.expert_review)
    if needed or person_sources:
        now = lesson_seal(repo, ref)
        if not any(entry.seal == now for entry in _review(repo, ref).expert):
            if needed and person_sources:
                message = (
                    f"A person who is qualified in {subject.title.lower()} has to read this lesson before it is published "
                    f"(also required by {', '.join(person_sources)})."
                )
            elif needed:
                message = f"A person who is qualified in {subject.title.lower()} has to read this lesson before it is published."
            else:
                message = (
                    f"A person has to check this lesson for accuracy before it is published, "
                    f"because it uses {', '.join(person_sources)}."
                )
            yield file.problem((), "review/expert", message, TODO)


def _failed(file: File, lesson: schema.Lesson, kind: str, part: str, entry: Any) -> Problem:
    note = f" The reader wrote: {entry.note}" if entry.note else ""
    if kind == "questions":
        n = next(n for n, step in enumerate(lesson.steps) if step.id == part)
        message = f"An independent reader answered {_shown(entry.answer)}, which is marked wrong. Is the exercise clear, and is its answer right?{note}"
        return file.problem(("steps", n, "exercise"), "review/wrong-answer", message, ERROR)
    if kind == "sources":
        n = next(n for n, item in enumerate(lesson.evidence) if item.id == part)
        message = f"The source check says “{entry.verdict}” for “{part}”. Change the claim or find a better source.{note}"
        return file.problem(("evidence", n), "review/source", message, ERROR)
    n = next((n for n, step in enumerate(lesson.steps) if step.id == part), None)
    return file.problem(() if n is None else ("steps", n), "review/reading", f"The reader wants this fixed.{note}", ERROR)


def _shown(answer: Any) -> str:
    return json.dumps(answer, ensure_ascii=False)


def cleared(repo: Repo, ref: str) -> set[tuple[str, str]]:
    """The flagged sentences that a reader has looked at and found harmless."""
    return {(item.rule, item.text) for item in _review(repo, ref).cleared}


# --- the sheets -----------------------------------------------------------------------------------


def sheet(repo: Repo, ref: str, kind: str, everything: bool = False) -> str:
    """A page to read, with a form to fill in at the end."""
    lesson = _lesson(repo, ref)
    if kind == "expert":
        return _expert_sheet(repo, ref, lesson)
    if kind not in KINDS:
        raise RecordError(f"There is no sheet called “{kind}”. The sheets are {', '.join(KINDS)} and expert.")
    now = seals(repo, ref, lesson, kind)
    wanted = [part for part, state in standing(repo, ref, kind).items() if everything or not _stands(lesson, kind, part, state)]
    if not wanted:
        return f"Nothing is left to do on the {kind} of {ref}.\n"
    how = _HOW[kind]
    if kind == "questions":
        page = _question_sheet(repo, ref, lesson, wanted, now)
    elif kind == "sources":
        page = _source_sheet(repo, ref, lesson, wanted)
    else:
        flags = _flags(repo, ref)
        page = _reading_sheet(repo, ref, lesson, wanted, flags)
        how += _HOW_TO_CLEAR if flags else ""
    facts = {"sheet": kind, "lesson": ref, "seals": {part: now[part] for part in wanted}}
    blank = form(facts, _FIELD[kind], wanted, verdicts=kind != "questions")
    return f"{page}\n\n## Your answers\n\n{how}\n\n```yaml\n{blank}```\n"


# where the answers of each sheet go
_FIELD = {"questions": "answers", "sources": "evidence", "reading": "parts"}


def form(facts: dict, field: str, parts: list[str], verdicts: bool = True) -> str:
    """The end of a sheet, to be copied and filled in. A note has a line of its own, where every sign is allowed."""
    room = "    verdict:\n    note: >-\n" if verdicts else ""
    blanks = "".join(f"  {part}:\n{room}" for part in parts)
    notes = "" if verdicts else "notes:\n" + "".join(f"  {part}: >-\n" for part in parts)
    return f"{write_text(facts)}{field}:\n{blanks}{notes}"


def _stands(lesson: schema.Lesson, kind: str, part: str, state: Standing) -> bool:
    return state.done and _passed(lesson, kind, part, state.entry)


# what every reader is told, here and on the sheet of a map
COPY = (
    "Copy this form into a file. Leave `seals` and the lines above it as they are, because they say what you have read. Notes "
    "are published, so keep them short and leave out everything private."
)
LINKS = "All links of a source lead to the same work. The first link is the one closest to the place."
BLOCKED = (
    "If a page is blocked where you are, read it through a web connector, or find another copy of the same work, such as its "
    "preprint or a published translation. A page that quotes the whole passage will do as well. Say in your note which page you "
    "read, and when it didn't show the page or section number. A request that is denied to you stays denied: don't try the same "
    "page another way. When all of them were blocked, say which ones you tried, and write `not-opened`. That is a good answer."
)

_HOW = {
    "questions": f"""\
{COPY} Write each answer behind its name. If a question was unclear, or if you had to guess, say so under `notes`, like \
this:

```yaml
notes:
  some-step: >-
    I could not tell which unit to use.
```""",
    "sources": f"""\
{COPY} Write a verdict behind each `verdict:`, and under `note: >-` what you opened and what you found, like this:

```yaml
some-evidence:
  verdict: partly
  note: >-
    Page 12 of the PDF. The source says “most”, and our summary says “all”.
```

- `supported`: you opened the source, the place is right, and our summary and every claim follow from it. The note can \
still hold a remark about something that is not wrong.
- `partly`: something is not right. One word that is too strong is enough, and so are exact words that differ, or a place \
that is wrong or that doesn't cover our whole summary. Say which.
- `not-supported`: the source says something else, or nothing about it.
- `not-opened`: you could not read the source. Never judge from memory. If you could read only a part of it, such as the \
caption of a figure, judge by that part and say so in the note.""",
    "reading": f"""\
{COPY} Write `ok` or `fix` behind each `verdict:`, and your reasons under `note: >-`, like this:

```yaml
some-step:
  verdict: fix
  note: >-
    The second sentence needs a word that is only explained later.
```

`fix` is for places where the learner could get stuck or pick up a wrong idea, where a specialist would object, or where \
something should stay out, and for a reply that says the right answer outright. Everything else is `ok`, also when you have \
an idea for better words, when a hint is a strong one, or when the next sentence puts a daring one right. Put that into the note, which can stay empty otherwise. A usual simplification is `ok` as long as \
nobody draws a wrong conclusion from it in this lesson. When one step causes a slip that shows up in another, judge the one that has to change. \
When that one has no line in the form, write `fix` for the part where the slip shows up, and name the other in the note.""",
}
_HOW_TO_CLEAR = (
    "\n\nWhen a flagged sentence is harmless, add it under `cleared` with its rule and your reason, such as\n"
    "`cleared: [{rule: safety/hazard, text: The exact sentence., reason: Why it is harmless.}]`"
)


def _plain(text: str) -> str:
    """A text without citations, as a learner reads it. Formulas stay as they were written."""
    lines = []
    for block in parse(text, gaps=True).blocks:
        if block["type"] == "formula":
            lines.append(f"$${block['tex']}$$")
        elif block["type"] == "list":
            lines += [f"- {_line(item)}" for item in block["items"]]
        else:
            lines.append(_line(block["content"]))
    return "\n\n".join(lines)


def _line(content: list[dict]) -> str:
    out = []
    for piece in content:
        kind = piece["type"]
        if kind == "maths":
            out.append(f"${piece['tex']}$")
        elif kind in ("strong", "emphasis"):
            out.append(_line(piece["content"]))
        elif kind == "gap":
            out.append(f"({piece['index'] + 1}) ____")
        elif kind != "cite":
            out.append(piece["text"])
    return "".join(out)


def _question_sheet(repo: Repo, ref: str, lesson: schema.Lesson, wanted: list[str], now: dict[str, str]) -> str:
    page = [
        f"# Questions: {lesson.title}",
        "You are the test reader of this lesson. Work through it from top to bottom and answer each question from the "
        "text above it and your own knowledge. Don't open the lesson file, its review or its answers: this test only "
        "helps when you don't know them. Work numbers and formulas out properly.",
    ]
    if any(step.exercise and step.id not in wanted for step in lesson.steps):
        page.append("Some of the exercises were already answered by another reader. They are here only so that you can follow.")
    terms = {term.id: term for term in lesson.terms}
    for step in lesson.steps:
        page.append(f"## {step.id}: {step.title}")
        page.append(_plain(step.text))
        linked = dict.fromkeys(parse(step.text).terms)
        page += [f"*{terms[name].term}*: {_plain(terms[name].means)}" for name in linked if name in terms]
        page += [*_seen(repo, ref, step.visual), *_caption(step.visual), *_analogy(step)]
        if step.exercise and step.id in wanted:
            page += _question(repo, ref, step.exercise, now[step.id])
        elif step.exercise:
            page += [*_asked(repo, ref, step), "Another reader has already answered the exercise of this step."]
    return "\n\n".join(page)


def _caption(visual: Any) -> list[str]:
    return [_plain(visual.caption)] if visual and visual.caption else []


def _analogy(step: schema.Step) -> list[str]:
    if not step.analogy:
        return []
    return [
        f"Everyday picture: {_plain(step.analogy.picture)}",
        "\n".join(f"- {_plain(pair.here)}: {_plain(pair.means)}" for pair in step.analogy.stands_for),
        f"Where the picture stops working: {_plain(step.analogy.stops_working)}",
    ]


def _seen(repo: Repo, ref: str, visual: Any) -> list[str]:
    if visual is None:
        return []
    if isinstance(visual, schema.Table):
        rows = [visual.columns, ["---"] * len(visual.columns), *visual.rows]
        return ["\n".join(f"| {' | '.join(_plain(cell) for cell in row)} |" for row in rows)]
    if isinstance(visual, schema.Model3D):
        file = repo.model_files.get(visual.model)
        if not file or not file.model:
            return [f"3D model: {visual.model}"]
        more = [file.model.not_to_scale, visual.animation and f"It moves: {file.model.animations.get(visual.animation, visual.animation)}"]
        words = " ".join([file.model.alt, *filter(None, more)])
        return [f"3D model (picture: `assets/models/{visual.model}/poster.webp`): {words}"]
    if isinstance(visual, schema.Picture):
        return [f"Picture (`lessons/{ref}/{visual.file}`): {visual.alt}"]
    return [f"Graph: {_graph(visual, as_drawn=True)}"]


def _graph(plot: schema.Plot, as_drawn: bool = False) -> str:
    """A graph in words. As it is drawn, it has no formulas, because one could be the answer to a later exercise."""

    def on(axis: schema.Axis, value: float) -> str:
        return _amount(value, axis.as_) if as_drawn else f"{value:g}"

    axes = ", ".join(f"{axis.label} from {on(axis, axis.from_)} to {on(axis, axis.to)}" for axis in (plot.x, plot.y))
    curves = "; ".join(f"{curve.label}: {_read_off(plot, curve) if as_drawn else f'y = {curve.y}'}" for curve in plot.curves)
    spots = [(point, _constant(point.x), _constant(point.y)) for point in plot.points]
    points = ", ".join(f"{f'{point.label} ' if point.label else ''}({on(plot.x, x)}, {on(plot.y, y)})" for point, x, y in spots if None not in (x, y))
    return f"{plot.alt} Axes: {axes}.{f' Curves: {curves}.' if curves else ''}{f' Points: {points}.' if points else ''}"


def _constant(formula: str) -> float | None:
    """The value of a formula, unless it moves with the controls."""
    tree = expr.parse(formula)
    return None if expr.names(tree) else expr.evaluate(tree, {})


def _read_off(plot: schema.Plot, curve: schema.Curve) -> str:
    tree = expr.parse(curve.y)
    if expr.names(tree) - {"x"}:
        return "it moves with the controls"
    start, end = plot.x.from_, plot.x.to
    spots = [start * (end / start) ** (n / 10) if plot.x.scale == "log" else start + (end - start) * n / 10 for n in range(11)]
    heights = [(x, expr.evaluate(tree, {"x": x})) for x in spots]
    return ", ".join(f"{_amount(y, plot.y.as_)} at {_amount(x, plot.x.as_)}" for x, y in heights if y is not None and plot.y.from_ <= y <= plot.y.to)


def _amount(value: float | None, shown_as: str) -> str:
    if value is None:
        return "nothing"
    return f"{round(100 * value, 1):g}%" if shown_as == "percent" else f"{value:.4g}"


def _mixed(count: int, by: str, never_sorted: bool = False) -> list[int]:
    """The places 0, 1, 2 … in an order that depends only on the seal."""
    dice = random.Random(by)
    places = list(range(count))
    dice.shuffle(places)
    while never_sorted and places == sorted(places):
        dice.shuffle(places)
    return places


def _letter(number: int) -> str:
    return "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[number]


def _lettered(words: list[str]) -> str:
    return "\n".join(f"- {_letter(n)}. {_plain(word)}" for n, word in enumerate(words))


def _numbered(words: list[str]) -> str:
    return "\n".join(f"{n}. {_plain(word)}" for n, word in enumerate(words, 1))


def _example(count: int, word: str | None = None) -> str:
    """The shape of an answer, with letters from the end of the alphabet that no question uses."""
    letters = [_letter(26 - max(count, 3) + n) for n in range(count)]
    return f"[{', '.join([word] * count if word else letters)}]"


def _names(exercise: Any, by: str) -> list[Any]:
    """What the letters on a sheet stand for. `record` uses the same list to read the answers."""
    if isinstance(exercise, schema.Choice):
        count = len(exercise.options)
        return list(range(count)) if exercise.keep_order else _mixed(count, by)
    if isinstance(exercise, schema.Order):
        return _mixed(len(exercise.items), by, never_sorted=True)
    if isinstance(exercise, schema.Sort):
        items = [item.text for group in exercise.groups for item in group.items]
        return [items[n] for n in _mixed(len(items), by)]
    if isinstance(exercise, schema.Label):
        names = [*(place.name for place in exercise.places), *exercise.extra]
        return [names[n] for n in _mixed(len(names), by, never_sorted=True)]
    if isinstance(exercise, schema.Spot):
        return list(range(len(exercise.lines or exercise.places)))
    return []


def _question(repo: Repo, ref: str, exercise: Any, by: str) -> list[str]:
    out = [f"**{_plain(exercise.ask)}**"]
    names = _names(exercise, by)
    match exercise:
        case schema.Choice():
            options = [exercise.options[n] for n in names]
            shown = [option.text or f"Picture (`lessons/{ref}/{option.picture.file}`): {option.picture.alt}" for option in options]
            how = f"one letter, such as {_example(1)}" if exercise.pick == "one" else f"every letter that is right, such as {_example(2)}"
            out += [_lettered(shown), f"Answer with {how}."]
        case schema.Predict():
            out += [f"Change: {_plain(exercise.change)}", _numbered([item.text for item in exercise.items])]
            out.append(f"Answer with up, same or down for each line, such as {_example(len(exercise.items), 'word')}.")
        case schema.Number():
            out.append(f"Answer with a number{f', in {exercise.unit}' if exercise.unit else ''}.")
        case schema.FormulaExercise():
            symbols = ", ".join(f"`{name}` for {symbol.means}" for name, symbol in exercise.symbols.items())
            out.append(f"Answer with a formula such as `2*x^3`, `sqrt(x)` or `exp(-x)`, in quotes. Use {symbols}.")
        case schema.Fill():
            tiles = sorted([*parse(exercise.text, gaps=True).gaps, *exercise.extra], key=str.casefold)
            gaps = len(parse(exercise.text, gaps=True).gaps)
            out += [_plain(exercise.text), f"Tiles: {', '.join(tiles)}"]
            out.append(f"Answer with one tile for each gap, such as {_example(gaps, 'word')}.")
        case schema.Order():
            items = [exercise.items[n] for n in names]
            out.append(_lettered([item.text if isinstance(item, schema.OrderItem) else item for item in items]))
            ends = f", from “{exercise.ends.first}” to “{exercise.ends.last}”" if exercise.ends else ""
            out.append(f"Answer with all letters in order{ends}, such as {_example(len(items))}.")
        case schema.Sort():
            out += [_numbered([group.name for group in exercise.groups]), _lettered(names)]
            count = len(exercise.groups)
            shape = ", ".join(f"{n}: [{_letter(25 - count + n)}]" for n in range(1, count + 1))
            out.append(f"Answer with the letters for each number, such as {{{shape}}}.")
        case schema.Label():
            out.append(f"Drawing: `lessons/{ref}/{exercise.figure.file}`. {exercise.figure.alt}")
            out += [_numbered([place.find for place in exercise.places]), _lettered(names)]
            out.append("Names can be left over." if exercise.extra else "")
            out.append(f"Answer with the letter of the name for each numbered place, such as {_example(len(exercise.places))}.")
        case schema.Spot():
            if exercise.figure:
                out.append(f"Drawing: `lessons/{ref}/{exercise.figure.file}`. {exercise.figure.alt}")
            out.append(_lettered([line.text for line in exercise.lines] or [place.find for place in exercise.places]))
            out.append(f"Answer with one letter, such as {_example(1)}.")
        case schema.Explore():
            for control in exercise.controls:
                unit = f" {control.unit}" if control.unit else ""
                out.append(
                    f"Control `{control.id}`, {control.label}: from {control.from_:g} to {control.to:g}{unit} in steps of {control.step:g}."
                )
            out += _screen(exercise)
            if exercise.graph:
                out.append(f"Graph: {_graph(exercise.graph, as_drawn=True)}")
            out.append(f"Answer with the setting of each control, such as {{{', '.join(f'{control.id}: number' for control in exercise.controls)}}}.")
    return [part for part in out if part]


def _asked(repo: Repo, ref: str, step: schema.Step) -> list[str]:
    """The exercise of a step, for a reader who doesn't have to answer it. The last line only says how to answer."""
    return _question(repo, ref, step.exercise, step.id)[:-1]


def _screen(exercise: schema.Explore) -> list[str]:
    """What the controls do. One control has few enough places to say what appears at each of them."""
    first, *others = exercise.controls
    places = marking.settings(first)
    if others or len(places) > 101:
        values = "; ".join(f"{name} = {formula}" for name, formula in exercise.values.items())
        readouts = "; ".join(f"{readout.label}: {readout.value}{' (as a percentage)' * (readout.as_ == 'percent')}" for readout in exercise.readouts)
        return [f"Only for you, because learners see just the results: {values}" if values else "", f"It shows {readouts}."]
    lines = []
    for place in places:
        known = marking.explore_values(exercise, {first.id: place})
        shown = []
        for readout in exercise.readouts:
            unit = f" {readout.unit}" if readout.unit else ""
            shown.append(f"{readout.label} {_amount(expr.evaluate(expr.parse(readout.value), known), readout.as_)}{unit}")
        lines.append(f"- {place:g}{f' {first.unit}' if first.unit else ''}: {', '.join(shown)}")
    return ["It shows, for each place of the control:", "\n".join(lines)]


def _source_sheet(repo: Repo, ref: str, lesson: schema.Lesson, wanted: list[str]) -> str:
    page = [
        f"# Sources: {lesson.title}",
        "Open each source yourself and find the place. Compare three things: what the source says, our summary of it, and "
        "every claim in the lesson that cites it. A claim is supported only when it follows from the source. Other and "
        "simpler words are fine when they mean the same, but nothing may be stronger, wider or more certain than the source. "
        "A general rule may be applied to the case in the lesson, as long as that case falls under the rule. Questions, "
        "guesses and comparisons with everyday things are not claims. What everybody knows needs no source, and a claim may "
        "build on a sentence before it that has its own mark. When a claim is worked out from the source, do the sum again.",
        "The place has to cover our whole summary, and whatever else a claim takes from the source. A section includes its "
        "subsections. When we name a place in an original and one in its translation, reading one of them is enough. Where we "
        "give exact words, they must stand there like that.",
        "In a claim, **(here)** is the mark that points to this source, and **(other source: `name`)** points to another "
        "one, which is checked on its own, or has been before. A mark covers the words before it, back to the mark before it "
        "or to the start. Behind a caption, it covers what stands above the caption as well. The rest is only there so that "
        "you can follow. When two marks stand side by side, the sources share the claim. It is enough when this one carries "
        "its part, and the claim may be as certain as the more certain of the two. Words behind the last mark have no source. "
        "When they need one, and this source doesn't say them either, write `partly` for it, and say what is missing.",
        LINKS,
        BLOCKED,
    ]
    for item in lesson.evidence:
        if item.id not in wanted:
            continue
        page += [f"## {item.id}", *source_lines(repo, item.source, item.link), f"Place: {item.where}"]
        page.append(f"Our summary: {_plain(item.says)}")
        if item.quote:
            page.append(f"Exact words: “{item.quote}”")
        claims = []
        for claim in _citing(lesson, item.id):
            around = [f"{what}: {words}".replace("(`figures/", f"(`lessons/{ref}/figures/") for what, words in claim.around.items()]
            claims.append("\n  ".join([f"- {claim.place}", *around, f"> {_mark(claim.text, item.id)}"]))
        page.append("Claims that cite it:\n\n" + "\n".join(claims))
    return "\n\n".join(page)


def source_lines(repo: Repo, name: str, link: str | None = None) -> list[str]:
    """What a reader needs to find a source. The link leads to the place, if there is one."""
    source = repo.source(name)
    if source is None:
        return []
    facts = [f"“{source.title}”", ", ".join(source.authors), str(source.year or ""), source.journal or ""]
    links = [found for found in (link, source.link, source.doi and f"https://doi.org/{source.doi}") if found]
    return [
        f"Source: {'. '.join(fact for fact in facts if fact)}. {source.kind.capitalize()}.",
        f"Links: {' and '.join(dict.fromkeys(links))}",
    ]


def _mark(text: str, evidence: str) -> str:
    """The claim with a sign where this evidence is cited, and another one with the name of any other."""
    signed = re.sub(r"\[@([^\]]*)\]", lambda cite: " (here) " if cite[1] == evidence else f" (other source: {cite[1]}) ", text)
    words = " ".join(_plain(signed).split()).replace(" (here)", " **(here)**")
    return re.sub(r" \(other source: ([^)]+)\)", r" **(other source: `\1`)**", words)


_LEARNERS = {
    "foundations": "somebody without any training in {}",
    "core": "students in the first years of a {} degree",
    "advanced": "students in the later years of a {} degree",
    "expert": "graduate students and specialists in {}",
}


def _flags(repo: Repo, ref: str) -> list[Problem]:
    from .checks import check_lesson  # the checks import this module too

    return [problem for problem in check_lesson(repo, ref) if problem.level == "flag"]


def _learner(repo: Repo, ref: str) -> list[str]:
    """Who the lesson is for, and what they know already."""
    from .build import facts_on_map

    on_map = repo.lesson_on_map(ref)
    if not on_map:
        return []
    unit, entry = on_map
    subject = ref.split("/")[0]
    level, known = facts_on_map(repo, subject, unit, entry)
    out = f"It is made for {_LEARNERS[level].format(repo.subjects[subject].title.lower())}."
    if known:
        out += f" Lessons before it explain: {', '.join(known)}."
    if isinstance(entry, schema.Checkpoint):
        return [
            f"This is the checkpoint of “{unit.title}”, the exercises at the end of the unit. Its goal: {entry.goal}",
            out,
            f"It asks about all ideas of the unit. The lessons of the unit come first and explain them:\n\n{_ideas(unit.concepts)}",
            *_words_before(repo, subject, unit),
        ]
    taught = [concept for concept in unit.concepts if concept.id in entry.teaches]
    return [f"The lesson is part of “{unit.title}”. Its goal: {entry.goal}", out, f"It teaches these ideas:\n\n{_ideas(taught)}"]


def _ideas(concepts: list[schema.Concept]) -> str:
    return "\n".join(f"- `{concept.id}`: {concept.summary}" for concept in concepts)


def _words_before(repo: Repo, subject: str, unit: schema.Unit) -> list[str]:
    """The word lists of a unit, for somebody who reads only its checkpoint."""
    refs = [f"{subject}/{lesson.id}" for lesson in unit.lessons]
    lessons = [repo.lesson(ref).model for ref in refs if ref in repo.lesson_refs]
    words = dict.fromkeys(term.term for lesson in lessons if lesson for term in lesson.terms)
    return [f"The lessons also explain these words: {', '.join(words)}."] if words else []


def _signs(lesson: schema.Lesson) -> list[str]:
    """The marks that some steps carry."""
    meaning = {
        "challenge": "`(challenge)` marks an extra step for those who want more.",
        "unsettled": "`(unsettled)` marks a step about an open question.",
        "uncited": "`uncited` says why a step names no source. Learners don't see it.",
    }
    found = [words for name, words in meaning.items() if any(getattr(step, name) for step in lesson.steps)]
    return [" ".join(found)] if found else []


# everything that is not a step, by its field, in words
_NO_STEP = {
    "title": "the title",
    "outcomes": "what somebody can do after the lesson",
    "terms": "the word list",
    "recap": "the recap",
    "cards": "the cards for the reviews",
}


def _names_of_ideas(fields: list[str]) -> list[str]:
    what = {"about": "`about` names the idea that an exercise trains", "concept": "`concept` names the idea that a card trains"}
    words = [what[name] for name in fields if name in what]
    if len(words) == 2:
        words = ["`about` and `concept` name the idea that an exercise or a card trains"]
    if "mixes_up" in fields:
        words.append("`mixes_up` names the idea that a wrong answer really belongs to")
    if not words:
        return []
    return [
        f"{'. '.join(words)}. It is always one of the ideas above, and the profile of a learner counts by these names. Say so when "
        "another one fits better. When none fits well, the nearest one is fine."
    ]


def _reading_sheet(repo: Repo, ref: str, lesson: schema.Lesson, wanted: list[str], flags: list[Problem]) -> str:
    # a checkpoint has no analogy and no cards, and a reader would look for them
    analogy = "- Does the analogy help, and is its limit the right one?\n" if any(step.analogy for step in lesson.steps) else ""
    parts = [_everything(step) for step in lesson.steps if step.id in wanted] + [_everything(lesson, tuple(_NO_STEP))] * (REST in wanted)
    ideas = [name for name in ("about", "concept", "mixes_up") if any(re.search(rf"^[ -]*{name}:", part, re.M) for part in parts)]
    page = [
        f"# Reading: {lesson.title}",
        "Read this as the learner it is made for, then as a specialist. For each part, ask:\n\n"
        "- Is every sentence true, and still true for somebody who knows more?\n"
        "- Can the learner follow it with what came before? Is each new word explained?\n"
        f"{analogy}"
        "- Is there only one good answer to the exercise?\n"
        "- Read each reply as somebody who gave exactly this wrong answer. Does it meet the idea behind it, explain why it "
        "doesn't fit, and lead on without giving the answer away? Is it kind?\n"
        "- Is anything medical, legal or financial advice, a dose, or an instruction for an experiment or an operation?\n"
        "- Could it exclude or hurt somebody? Does it work without seeing the picture or its colours?\n"
        "- Is it worth the learner's time, or is it filler?",
        *_learner(repo, ref),
        "The app mixes options, tiles and items, so their order here gives nothing away. Marks such as `[@name]` become small "
        "numbers that open the source, and `[word](#name)` opens the meaning of a word. A typed number is right within its "
        "`tolerance`, and any way of writing a formula counts. The same room, in proportion to its size, goes for each number "
        "under `wrong`. The closest one counts, and it comes before `above` and `below`. The paths of pictures start at the top folder of the repository. "
        "You see a 3D model as a still picture, and what moves in it only in words. Learners see that picture too, until they "
        "open the model.",
        "Learners see the reply to their own answer, with the option, word or number that it is about. They can try again or go "
        "on, so a reply is no place for something new that a later step needs. After `predict` and `sort`, everybody sees the "
        "reply to each item. In an `order`, the `say` of an item appears when it stands before the one that belongs right in "
        "front of it. With `pick: many`, somebody who finds only some of the right options reads that something is missing. In a `fill`, the reply to a word "
        "in this gap comes before the one for the whole gap, and when several gaps are wrong, the first two get one. In `explore`, the numbers and the graph follow the control at once, percentages to one decimal place. "
        "The reply comes after a tap on “Check”, and it is the first one whose `when` is true.",
        *_names_of_ideas(ideas),
        *_signs(lesson),
    ]
    if flags:
        page.append("Flagged by the safety check, to rewrite or to clear:\n\n" + "\n".join(f"- `{f.rule}` line {f.line}: {f.message}" for f in flags))
    before = "(checked before, and here only so that you can follow)"
    for step in lesson.steps:
        notes = [name for name in ("challenge", "unsettled") if getattr(step, name)]
        if step.id in wanted:
            page.append(f"## {step.id}{f' ({", ".join(notes)})' if notes else ''}")
            shown = _everything(step).replace("file: figures/", f"file: lessons/{ref}/figures/")
            page += [shown, *(_seen(repo, ref, step.visual) if isinstance(step.visual, schema.Model3D) else [])]
        else:
            page += [f"## {step.id} {before}", _plain(step.text), *_seen(repo, ref, step.visual), *_caption(step.visual), *_analogy(step)]
            page += _asked(repo, ref, step) if step.exercise else []
    if REST in wanted:
        *others, last = [words for name, words in _NO_STEP.items() if getattr(lesson, name)]
        page.append(f"## {REST}")
        page.append(
            f"Everything that is not a step: {', '.join(others)} and {last}. This is also the place for a remark about the lesson "
            "as a whole."
        )
        page.append(_everything(lesson, tuple(_NO_STEP)))
    elif lesson.terms:
        page += [f"## The word list {before}", "\n".join(f"- *{term.term}*: {_plain(term.means)}" for term in lesson.terms)]
    page.append("## What the sources say\n\nSomebody else compares this with the sources. Here it only shows what a sentence rests on.")
    page.append("\n".join(f"- `{item.id}`: {_plain(item.says)} ({_named(repo, item.source)})" for item in lesson.evidence))
    return "\n\n".join(page)


def _named(repo: Repo, name: str) -> str:
    source = repo.source(name)
    return ", ".join(str(fact) for fact in (source.title, source.year) if fact) if source else name


def _everything(part: schema.Part, fields: tuple[str, ...] | None = None) -> str:
    """All that a learner can meet, with the names of the fields."""
    content = written(part, without=_FOR_AUTHORS)
    if fields:
        content = {name: content[name] for name in fields if name in content}
    return f"```\n{write_text(content).strip()}\n```"


def _expert_sheet(repo: Repo, ref: str, lesson: schema.Lesson) -> str:
    form = {"sheet": "expert", "lesson": ref, "seal": lesson_seal(repo, ref), "name": None, "role": None, "note": None}
    filled = write_text(form).replace(": null", ":")
    return (
        f"# Expert review: {lesson.title}\n\n"
        "Play the lesson from start to finish. If everything in it is correct and safe to publish, fill in this form. "
        "Your name and your role are shown to learners.\n\n"
        f"```yaml\n{filled}```\n"
    )


# --- recording what comes back --------------------------------------------------------------------


def record(repo: Repo, ref: str, form: dict, by: str, on: str) -> dict[str, bool]:
    """Keeps a filled sheet in review.yaml. Returns for each part whether it passed."""
    lesson = _lesson(repo, ref)
    kind = form.get("sheet")
    if form.get("lesson") not in (None, ref):
        raise RecordError(f"This sheet is about {form['lesson']}, not {ref}.")
    refuse_unread(repo.review(ref))
    review = _review(repo, ref)
    if kind == "expert":
        results = _record_expert(repo, ref, review, form, by, on)
    elif kind in KINDS:
        results = _record_parts(repo, ref, lesson, review, kind, form, by, on)
    else:
        raise RecordError(f"“sheet” must be {', '.join(KINDS)} or expert.")
    save_review(repo.lesson_folder(ref) / "review.yaml", review)
    return results


def _record_expert(repo: Repo, ref: str, review: schema.Review, form: dict, by: str, on: str) -> dict[str, bool]:
    if by != "person":
        raise RecordError("Only a person can be the expert. Use `--by person`.")
    now = lesson_seal(repo, ref)
    if form.get("seal") != now:
        raise RecordError("The lesson has changed since this sheet was made. The expert has to see the new version.")
    fields = {name: form[name] for name in ("name", "role", "note") if form.get(name)}
    review.expert = [entry for entry in review.expert if entry.seal == now and entry.name != fields.get("name")]
    review.expert.append(make(schema.ExpertReview, seal=now, by=by, on=on, **fields))
    return {"lesson": True}


def _record_parts(
    repo: Repo, ref: str, lesson: schema.Lesson, review: schema.Review, kind: str, form: dict, by: str, on: str
) -> dict[str, bool]:
    now = seals(repo, ref, lesson, kind)
    notes = form.get("notes") or {}
    made, results = {}, {}
    for part, value in given_parts(form, _FIELD[kind], now).items():
        facts = {"seal": now[part], "by": by, "on": on}
        if kind == "questions":
            exercise = next(step.exercise for step in lesson.steps if step.id == part)
            answer = _read(exercise, value, now[part], part)
            right = marking.is_right(exercise, answer)
            made[part] = make(schema.AnswerReview, step=part, answer=answer, right=right, note=notes.get(part) or None, **facts)
        else:
            model, name = (schema.SourceReview, "evidence") if kind == "sources" else (schema.ReadingReview, "part")
            made[part] = make(model, **{name: part}, **facts, **value)
        results[part] = _passed(lesson, kind, part, made[part])

    field, name = {"questions": ("answers", "step"), "sources": ("sources", "evidence"), "reading": ("reading", "part")}[kind]
    old = {getattr(entry, name): entry for entry in getattr(review, field)}
    setattr(review, field, [entry for part in now if (entry := made.get(part) or old.get(part))])
    if kind == "reading":
        new = [make(schema.Cleared, by=by, on=on, **item) for item in form.get("cleared") or []]
        known = {(item.rule, item.text) for item in new}
        review.cleared = [item for item in review.cleared if (item.rule, item.text) not in known] + new
    return results


def given_parts(form: dict, field: str, now: dict[str, str]) -> dict[str, Any]:
    """What a reader has filled in, for the parts that are still as they were on the sheet."""
    seen = form.get("seals") or {}
    found = {}
    for part, value in (form.get(field) or {}).items():
        if part not in now:
            raise RecordError(f"“{part}” is not a part of this sheet.{closest(part, now)}")
        if isinstance(value, dict) and "verdict" in value:
            # an empty note is no note
            value = {name: fact for name, fact in value.items() if name != "note" or fact} if value["verdict"] else None
        elif isinstance(value, str) and field != _FIELD["questions"]:
            value = {"verdict": value}
        if value is None:
            continue
        if seen.get(part) != now[part]:
            raise RecordError(f"“{part}” has changed since this sheet was made. Make a new sheet and look at it again.")
        found[part] = value
    return found


def make(model: type[schema.Part], **facts: Any) -> Any:
    try:
        return model.model_validate(facts)
    except ValidationError as error:
        slip = error.errors()[0]
        name = ".".join(str(step) for step in slip["loc"])
        what = "is missing" if slip["type"] == "missing" else f"can't be “{slip['input']}”: {slip['msg']}"
        raise RecordError(f"“{name}” {what}.") from None


def _read(exercise: Any, value: Any, by: str, part: str) -> Any:
    """Turns the letters of a sheet back into an answer as the app would send it."""
    names = _names(exercise, by)

    def letters(given: Any) -> list[Any]:
        found = []
        for letter in given if isinstance(given, list) else [given]:
            place = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".find(str(letter).strip().upper()) if str(letter).strip() else -1
            if not 0 <= place < len(names):
                raise RecordError(f"“{letter}” is not a letter of the question “{part}”.")
            found.append(names[place])
        return found

    try:
        match exercise:
            case schema.Choice():
                return sorted(letters(value))
            case schema.Order() | schema.Label():
                return letters(value)
            case schema.Spot():
                return letters(value)[0]
            case schema.Sort():
                return [letters(value.get(n, value.get(str(n), []))) for n in range(1, len(exercise.groups) + 1)]
            case schema.Number():
                return float(value)
            case schema.FormulaExercise():
                return str(value)
            case schema.Explore():
                return {str(name): float(number) for name, number in value.items()}
            case _:
                known = {"up", "same", "down"} if isinstance(exercise, schema.Predict) else set(marking.tiles(exercise))
                strange = [word for word in value if str(word) not in known]
                if strange:
                    raise RecordError(f"“{strange[0]}” can't be an answer to “{part}”. Possible are {', '.join(sorted(known))}.")
                return [str(word) for word in value]
    except (TypeError, ValueError, AttributeError):
        raise RecordError(f"The answer to “{part}” has the wrong shape. The sheet shows an example under each question.") from None


def save_review(path: Path, review: schema.Part) -> None:
    content = review.model_dump(by_alias=True, exclude_none=True)
    content = {name: value for name, value in content.items() if value != []}
    note = "# Written by `nemwer record`. Changing it by hand proves nothing: answers are marked again.\n"
    path.write_text(note + write_text(content, width=110), encoding="utf-8")


def refuse_unread(file: File | None) -> None:
    """Reviews that can't be read would be lost when new ones are written."""
    if file and file.problems:
        slip = file.problems[0]
        raise RecordError(f"{slip.path} can't be read, see line {slip.line}: {slip.message} Bring the file back from git, and record again.")
