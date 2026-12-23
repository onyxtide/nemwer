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
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Any

import yaml
from pydantic import ValidationError

from . import marking, schema
from .checks.figures import pictures
from .problems import ERROR, TODO, Problem
from .repo import File, Repo, closest
from .text import parse

KINDS = ("questions", "sources", "reading")
# the reading review of everything that is not a step: title, outcomes, words, recap and cards
REST = "lesson"

_FEEDBACK = {"say", "right", "otherwise", "wrong", "hints"}
_FOR_AUTHORS = {"check", "given", "from"}


class RecordError(Exception):
    """A filled sheet can't be recorded."""


# --- seals ----------------------------------------------------------------------------------------


def seal(*parts: Any) -> str:
    text = json.dumps(parts, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def _dump(part: schema.Part, without: set[str] = frozenset()) -> Any:
    def goes(key: str, value: Any) -> bool:
        # `from` names a piece of evidence, or it is the number where a range starts, which stays
        return key in without and not (key == "from" and not isinstance(value, str))

    def strip(value):
        if isinstance(value, dict):
            return {key: strip(item) for key, item in value.items() if not goes(key, item)}
        return [strip(item) for item in value] if isinstance(value, list) else value

    return strip(part.model_dump(by_alias=True, exclude_none=True))


def _files(repo: Repo, ref: str, step: schema.Step) -> list[str]:
    """Fingerprints of the drawings in a step."""
    found = []
    for name in sorted({picture.file for picture, where in pictures([step])}):
        path = repo.lesson_folder(ref) / name
        found.append(hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "")
    return found


def _citing(lesson: schema.Lesson, evidence: str) -> list[str]:
    """Every text that cites a piece of evidence."""
    found = [text.text for text in schema.texts(lesson) if evidence in parse(text.text, gaps=True).cites]
    for step in lesson.steps:
        if getattr(step.exercise, "from_", None) == evidence:
            found.append(f"{step.exercise.ask} {step.exercise.answer:g} {step.exercise.unit or ''}".strip())
    return found


def seals(repo: Repo, ref: str, lesson: schema.Lesson, kind: str) -> dict[str, str]:
    """The parts that a kind of review looks at, each with its seal."""
    if kind == "questions":
        return {
            step.id: seal(_dump(step, without=_FEEDBACK | _FOR_AUTHORS), _files(repo, ref, step)) for step in lesson.steps if step.exercise
        }
    if kind == "sources":
        found = {}
        for item in lesson.evidence:
            source = repo.source(item.source)
            record = [source.title, source.doi, source.link, source.year] if source else []
            found[item.id] = seal(_dump(item), record, _citing(lesson, item.id))
        return found
    found = {step.id: seal(_dump(step), _files(repo, ref, step)) for step in lesson.steps}
    whole = _dump(lesson)
    found[REST] = seal({name: whole.get(name) for name in ("title", "outcomes", "terms", "recap", "cards")})
    return found


def lesson_seal(repo: Repo, ref: str) -> str:
    """For an expert, who signs for the lesson as a whole."""
    lesson = _lesson(repo, ref)
    return seal(_dump(lesson), [_files(repo, ref, step) for step in lesson.steps])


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
    if subject and subject.expert_review:
        now = lesson_seal(repo, ref)
        if not any(entry.seal == now for entry in _review(repo, ref).expert):
            message = f"A person who is qualified in {subject.title.lower()} has to read this lesson before it is published."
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
    write = {"questions": _question_sheet, "sources": _source_sheet, "reading": _reading_sheet}[kind]
    form = {"sheet": kind, "lesson": ref, "seals": {part: now[part] for part in wanted}}
    form[{"questions": "answers", "sources": "evidence", "reading": "parts"}[kind]] = dict.fromkeys(wanted)
    filled = yaml.safe_dump(form, sort_keys=False, allow_unicode=True, width=1000).replace(": null", ":")
    return f"{write(repo, ref, lesson, wanted, now)}\n\n## Your answers\n\n{_HOW[kind]}\n\n```yaml\n{filled}```\n"


def _stands(lesson: schema.Lesson, kind: str, part: str, state: Standing) -> bool:
    return state.done and _passed(lesson, kind, part, state.entry)


_HOW = {
    "questions": (
        "Copy this form into a file and fill it in. Leave `seals` as it is. If a question is unclear, or if you had to\n"
        "guess, say so under `notes`, such as `notes: {some-step: I could not tell which unit to use.}`"
    ),
    "sources": (
        "Copy this form into a file and give each piece of evidence a verdict and a note, such as\n"
        "`some-evidence: {verdict: supported, note: Read page 12 of the PDF.}` The verdicts are:\n\n"
        "- `supported`: you opened the source, it says what `Our summary` says, and every claim follows from it.\n"
        "- `partly`: some of it holds. Say in the note what goes further than the source.\n"
        "- `not-supported`: the source says something else, or nothing about it.\n"
        "- `not-opened`: you could not read the source. Never judge from memory."
    ),
    "reading": (
        "Copy this form into a file and give each part a verdict, such as `some-step: {verdict: ok}` or\n"
        "`some-step: {verdict: fix, note: The second sentence needs a word that comes later.}`\n\n"
        "If a sentence was flagged and is harmless, add it under `cleared` with its rule and your reason:\n"
        "`cleared: [{rule: safety/hazard, text: The exact sentence., reason: Why it is harmless.}]`"
    ),
}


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
    terms = {term.id: term for term in lesson.terms}
    for step in lesson.steps:
        page.append(f"## {step.id}: {step.title}")
        page.append(_plain(step.text))
        linked = dict.fromkeys(parse(step.text).terms)
        page += [f"*{terms[name].term}*: {_plain(terms[name].means)}" for name in linked if name in terms]
        page += _seen(repo, ref, step.visual)
        if step.analogy:
            page.append(f"Everyday picture: {_plain(step.analogy.picture)}")
            page.append("\n".join(f"- {_plain(pair.here)}: {_plain(pair.means)}" for pair in step.analogy.stands_for))
            page.append(f"Where the picture stops working: {_plain(step.analogy.stops_working)}")
        if step.exercise and step.id in wanted:
            page += _question(repo, ref, step.exercise, now[step.id])
    return "\n\n".join(page)


def _seen(repo: Repo, ref: str, visual: Any) -> list[str]:
    if visual is None:
        return []
    if isinstance(visual, schema.Table):
        rows = [visual.columns, ["---"] * len(visual.columns), *visual.rows]
        return ["\n".join(f"| {' | '.join(_plain(cell) for cell in row)} |" for row in rows)]
    if isinstance(visual, schema.Model3D):
        model = repo.model_files.get(visual.model)
        words = model.model.alt if model and model.model else visual.model
        return [f"3D model: {words}"]
    if isinstance(visual, schema.Picture):
        return [f"Picture (`lessons/{ref}/{visual.file}`): {visual.alt}"]
    return [_graph(visual)]


def _graph(plot: schema.Plot) -> str:
    axes = f"{plot.x.label} from {plot.x.from_:g} to {plot.x.to:g}, {plot.y.label} from {plot.y.from_:g} to {plot.y.to:g}"
    curves = "; ".join(f"{curve.label}: y = {curve.y}" for curve in plot.curves)
    return f"Graph: {plot.alt} Axes: {axes}. Curves: {curves or 'none'}."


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
            how = "one letter, such as [B]" if exercise.pick == "one" else "every letter that is right, such as [A, C]"
            out += [_lettered(shown), f"Answer with {how}."]
        case schema.Predict():
            out += [f"Change: {_plain(exercise.change)}", _numbered([item.text for item in exercise.items])]
            out.append("Answer with up, same or down for each line, such as [up, same].")
        case schema.Number():
            out.append(f"Answer with a number{f', in {exercise.unit}' if exercise.unit else ''}.")
        case schema.FormulaExercise():
            symbols = ", ".join(f"`{name}` for {symbol.means}" for name, symbol in exercise.symbols.items())
            out.append(f"Answer with a formula such as `2*x^3`, `sqrt(x)` or `exp(-x)`, in quotes. Use {symbols}.")
        case schema.Fill():
            tiles = sorted([*parse(exercise.text, gaps=True).gaps, *exercise.extra], key=str.casefold)
            out += [_plain(exercise.text), f"Tiles: {', '.join(tiles)}", "Answer with one tile for each gap, such as [first, second]."]
        case schema.Order():
            items = [exercise.items[n] for n in names]
            out.append(_lettered([item.text if isinstance(item, schema.OrderItem) else item for item in items]))
            ends = f", from “{exercise.ends.first}” to “{exercise.ends.last}”" if exercise.ends else ""
            out.append(f"Answer with all letters in order{ends}, such as [C, A, B].")
        case schema.Sort():
            out += [_numbered([group.name for group in exercise.groups]), _lettered(names)]
            out.append("Answer with the letters for each number, such as {1: [A, D], 2: [B, C]}.")
        case schema.Label():
            out.append(f"Drawing: `lessons/{ref}/{exercise.figure.file}`. {exercise.figure.alt}")
            out += [_numbered([place.find for place in exercise.places]), _lettered(names)]
            out.append("Answer with the letter of the name for each numbered place, such as [B, A]. Names can be left over.")
        case schema.Spot():
            if exercise.figure:
                out.append(f"Drawing: `lessons/{ref}/{exercise.figure.file}`. {exercise.figure.alt}")
            out.append(_lettered([line.text for line in exercise.lines] or [place.find for place in exercise.places]))
            out.append("Answer with one letter.")
        case schema.Explore():
            for control in exercise.controls:
                unit = f" {control.unit}" if control.unit else ""
                out.append(
                    f"Control `{control.id}`, {control.label}: from {control.from_:g} to {control.to:g}{unit} in steps of {control.step:g}."
                )
            values = "; ".join(f"{name} = {formula}" for name, formula in exercise.values.items())
            readouts = "; ".join(f"{readout.label}: {readout.value}{' (as a percentage)' * (readout.as_ == 'percent')}" for readout in exercise.readouts)
            out += [f"Only for you, because learners see just the results: {values}" if values else "", f"It shows {readouts}."]
            if exercise.graph:
                out.append(_graph(exercise.graph))
            out.append("Answer with the setting of each control, such as {x: 3}.")
    return [part for part in out if part]


def _source_sheet(repo: Repo, ref: str, lesson: schema.Lesson, wanted: list[str], now: dict[str, str]) -> str:
    page = [
        f"# Sources: {lesson.title}",
        "Open each source yourself and find the place. Compare three things: what the source says, our summary of it, and "
        "every claim in the lesson that cites it. A claim is supported only when it follows from the source. Simpler words "
        "are fine, but nothing may be stronger, wider or more certain than the source.",
        "If a page is blocked where you are, read it through a web connector, or find another copy of the same work, such "
        "as its preprint. Say in your note which copy you read.",
    ]
    for item in lesson.evidence:
        if item.id not in wanted:
            continue
        source = repo.source(item.source)
        page.append(f"## {item.id}")
        if source:
            where = [f"“{source.title}”", ", ".join(source.authors), str(source.year or ""), source.journal or ""]
            page.append(f"Source: {'. '.join(part for part in where if part)}. {source.kind.capitalize()}.")
            links = [link for link in (item.link, source.link, source.doi and f"https://doi.org/{source.doi}") if link]
            page.append(f"Links: {' and '.join(dict.fromkeys(links))}")
        page.append(f"Place: {item.where}")
        page.append(f"Our summary: {_plain(item.says)}")
        if item.quote:
            page.append(f"Exact words: “{item.quote}”")
        page.append("Claims that cite it:\n\n" + "\n".join(f"- {_mark(text, item.id)}" for text in _citing(lesson, item.id)))
    return "\n\n".join(page)


def _mark(text: str, evidence: str) -> str:
    """The claim with a sign where this evidence is cited."""
    return " ".join(_plain(text.replace(f"[@{evidence}]", " (here) ")).split()).replace(" (here)", " **(here)**")


def _reading_sheet(repo: Repo, ref: str, lesson: schema.Lesson, wanted: list[str], now: dict[str, str]) -> str:
    from .checks import check_lesson  # the checks import this module too

    unit, entry = repo.lesson_on_map(ref) or (None, None)
    page = [
        f"# Reading: {lesson.title}",
        "Read this as the learner it is made for, then as a specialist. For each part, ask:\n\n"
        "- Is every sentence true, and still true for somebody who knows more?\n"
        "- Can the learner follow it with what came before? Is each new word explained?\n"
        "- Does the analogy help, and is its limit the right one?\n"
        "- Is there only one good answer to the exercise? Does the feedback explain why, for each likely slip?\n"
        "- Is anything medical, legal or financial advice, a dose, or an instruction for an experiment or an operation?\n"
        "- Could it exclude or hurt somebody? Does it work without seeing the picture or its colours?\n"
        "- Is it worth the learner's time, or is it filler?",
    ]
    if entry:
        page.append(f"The lesson is part of “{unit.title}”. Its goal: {entry.goal}")
    flags = [problem for problem in check_lesson(repo, ref) if problem.level == "flag"]
    if flags:
        page.append("Flagged by the safety check, to rewrite or to clear:\n\n" + "\n".join(f"- `{f.rule}` line {f.line}: {f.message}" for f in flags))
    for step in lesson.steps:
        if step.id in wanted:
            notes = [name for name in ("challenge", "unsettled") if getattr(step, name)]
            page.append(f"## {step.id}{f' ({', '.join(notes)})' if notes else ''}")
            page.append(_everything(step))
    if REST in wanted:
        page.append(f"## {REST}")
        page.append(_everything(lesson, ("title", "outcomes", "terms", "recap", "cards")))
    return "\n\n".join(page)


def _everything(part: schema.Part, fields: tuple[str, ...] | None = None) -> str:
    """All that a learner can meet, with the names of the fields."""
    content = _dump(part, without=_FOR_AUTHORS)
    if fields:
        content = {name: content[name] for name in fields if name in content}
    return "```\n" + yaml.safe_dump(content, sort_keys=False, allow_unicode=True, width=1000).strip() + "\n```"


def _expert_sheet(repo: Repo, ref: str, lesson: schema.Lesson) -> str:
    form = {"sheet": "expert", "lesson": ref, "seal": lesson_seal(repo, ref), "name": None, "role": None, "note": None}
    filled = yaml.safe_dump(form, sort_keys=False).replace(": null", ":")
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
    review = _review(repo, ref)
    if kind == "expert":
        results = _record_expert(repo, ref, review, form, by, on)
    elif kind in KINDS:
        results = _record_parts(repo, ref, lesson, review, kind, form, by, on)
    else:
        raise RecordError(f"“sheet” must be {', '.join(KINDS)} or expert.")
    _save(repo, ref, review)
    return results


def _record_expert(repo: Repo, ref: str, review: schema.Review, form: dict, by: str, on: str) -> dict[str, bool]:
    if by != "person":
        raise RecordError("Only a person can be the expert. Use `--by person`.")
    now = lesson_seal(repo, ref)
    if form.get("seal") != now:
        raise RecordError("The lesson has changed since this sheet was made. The expert has to see the new version.")
    fields = {name: form[name] for name in ("name", "role", "note") if form.get(name)}
    review.expert = [entry for entry in review.expert if entry.seal == now and entry.name != fields.get("name")]
    review.expert.append(_make(schema.ExpertReview, seal=now, by=by, on=on, **fields))
    return {"lesson": True}


def _record_parts(
    repo: Repo, ref: str, lesson: schema.Lesson, review: schema.Review, kind: str, form: dict, by: str, on: str
) -> dict[str, bool]:
    now = seals(repo, ref, lesson, kind)
    seen = form.get("seals") or {}
    given = form.get({"questions": "answers", "sources": "evidence", "reading": "parts"}[kind]) or {}
    notes = form.get("notes") or {}
    made, results = {}, {}
    for part, value in given.items():
        if part not in now:
            raise RecordError(f"“{part}” is not a part of this sheet.{closest(part, now)}")
        if value is None:
            continue
        if seen.get(part) != now[part]:
            raise RecordError(f"“{part}” has changed since this sheet was made. Make a new sheet and look at it again.")
        facts = {"seal": now[part], "by": by, "on": on}
        if kind == "questions":
            exercise = next(step.exercise for step in lesson.steps if step.id == part)
            answer = _read(exercise, value, now[part], part)
            right = marking.is_right(exercise, answer)
            made[part] = _make(schema.AnswerReview, step=part, answer=answer, right=right, note=notes.get(part), **facts)
        else:
            value = {"verdict": value} if isinstance(value, str) else value
            model, name = (schema.SourceReview, "evidence") if kind == "sources" else (schema.ReadingReview, "part")
            made[part] = _make(model, **{name: part}, **facts, **value)
        results[part] = _passed(lesson, kind, part, made[part])

    field, name = {"questions": ("answers", "step"), "sources": ("sources", "evidence"), "reading": ("reading", "part")}[kind]
    old = {getattr(entry, name): entry for entry in getattr(review, field)}
    setattr(review, field, [entry for part in now if (entry := made.get(part) or old.get(part))])
    if kind == "reading":
        new = [_make(schema.Cleared, by=by, on=on, **item) for item in form.get("cleared") or []]
        known = {(item.rule, item.text) for item in new}
        review.cleared = [item for item in review.cleared if (item.rule, item.text) not in known] + new
    return results


def _make(model: type[schema.Part], **facts: Any) -> Any:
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
                return [str(word) for word in value]
    except (TypeError, ValueError, AttributeError):
        raise RecordError(f"The answer to “{part}” has the wrong shape. The sheet shows an example under each question.") from None


def _save(repo: Repo, ref: str, review: schema.Review) -> None:
    content = review.model_dump(by_alias=True, exclude_none=True)
    content = {name: value for name, value in content.items() if value != []}
    text = yaml.safe_dump(content, sort_keys=False, allow_unicode=True, width=110)
    path = repo.lesson_folder(ref) / "review.yaml"
    path.write_text(f"# Written by `nemwer record`. Changing it by hand proves nothing: answers are marked again.\n{text}", encoding="utf-8")
