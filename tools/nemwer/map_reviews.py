"""The second look at a map, by a reader who did not write it.

It works like the review of a lesson: the reader gets a sheet, `record` keeps what comes back in review.yaml
next to the map, and a seal ties each verdict to exactly what was read.
"""

from __future__ import annotations

from collections.abc import Iterator

from . import schema
from .checks.maps import aliases, concepts, full
from .problems import ERROR, TODO, Problem
from .repo import File, Repo, closest
from .reviews import BLOCKED, COPY, LINKS, RecordError, form, given_parts, make, refuse_unread, save_review, seal, source_lines, work, written

# the review of the list as a whole. No unit can have this id, because map.yaml is taken
WHOLE = "map"

# what the reader of a map doesn't judge
_ASIDE = {"format", "id", "short", "aliases", "related", "sources", "model"}


def _units(repo: Repo, subject: str) -> dict[str, tuple[File, schema.Unit]]:
    return {unit.id: (file, unit) for file, unit in repo.unit_models(subject)}


def _is_complete(repo: Repo, subject: str) -> bool:
    file = repo.maps.get(subject)
    return bool(file and file.model and file.model.complete)


def seals(repo: Repo, subject: str) -> dict[str, str]:
    """The parts of a map that a reader looks at, each with its seal."""
    units = [unit for _, unit in repo.unit_models(subject)]
    found = {unit.id: seal(written(unit, without=_ASIDE), work(repo.source(unit.animal.source))) for unit in units}
    if _is_complete(repo, subject):
        found[WHOLE] = seal([[unit.id, [concept.id for concept in unit.concepts]] for unit in units])
    return found


def _entries(repo: Repo, subject: str) -> dict[str, schema.ReadingReview]:
    file = repo.map_review(subject)
    return {entry.part: entry for entry in file.model.units} if file and file.model else {}


def _waiting(repo: Repo, subject: str) -> list[str]:
    """What nobody has read as it is now."""
    entries = _entries(repo, subject)
    return [part for part, now in seals(repo, subject).items() if part not in entries or entries[part].seal != now]


def check_map_reviews(repo: Repo) -> list[Problem]:
    return [problem for subject in repo.maps for problem in _check(repo, subject)]


def _check(repo: Repo, subject: str) -> Iterator[Problem]:
    review = repo.map_review(subject)
    if review:
        yield from review.problems
    waiting = _waiting(repo, subject)
    if waiting:
        message = f"No independent reader has read these parts of the map: {', '.join(waiting)}. Run `nemwer sheet {subject} map`."
        yield repo.maps[subject].problem((), "review/map", message, TODO)
    units = _units(repo, subject)
    for part, now in seals(repo, subject).items():
        entry = _entries(repo, subject).get(part)
        if entry and entry.seal == now and entry.verdict != "ok":
            file = units[part][0] if part in units else repo.maps[subject]
            note = f" The reader wrote: {entry.note}" if entry.note else ""
            yield file.problem((), "review/map", f"The reader wants this fixed.{note}", ERROR)


# --- the sheet ------------------------------------------------------------------------------------

_WHO = """\
You are the test reader of this map. Somebody else wrote it, and a whole course will be built on it. Read it as a \
teacher of {subject} who has the standard textbooks at hand."""

_ASK = """\
For each unit, ask:

- Is every summary true, and still true for somebody who knows more? Look a summary up when you have a doubt, and name \
the source in your note. The lessons cite their own.
- Is each concept one idea that can be explained, practised and repeated on its own?
- Is its level right? `foundations` is for somebody without any training in {subject}, `core` for the first years of \
university, `advanced` for the later years, and `expert` for graduates and specialists.
- Do its needs name what a learner must know first, and does each lesson build on earlier ones? Is an idea missing without \
which the others stay vague?
- Would the question make somebody curious, and can lessons with these goals answer it?
- Is the story of the animal true? Open its source and find the place. Every part of the story must follow from the \
source, and it must have to do with the unit. Never judge this from memory.
- Is anything medical, legal or financial advice, a dose, or an instruction for an experiment or an operation?"""

_GROWS = (
    "This map is not finished, so a unit that is still missing is no `fix`, and neither is an idea that a later unit can teach."
)

_ELSEWHERE = "Needs such as `{need}` belong to another subject. You see only their names here, so judge them by those."

_WHOLE = """\
The author says that this map is complete, from the basics to what specialists argue about. Open the table of contents \
of two standard textbooks of {subject}, one for beginners and one for later years, and compare them with the list of \
units on this sheet. Is something important missing? Is something in the wrong place? Name the books in your note."""

_NEIGHBOURS = """\
Nemwer has other subjects too, and each idea is taught in one of them only. What belongs to one of these is no gap here, \
even when textbooks of {subject} have a chapter on it. It is a `fix` only when an idea of this map can't be followed \
without it, and nothing here links to it:"""

_HOW = f"""\
{COPY} Write `ok` or `fix` behind each `verdict:`, and under `note: >-` what you checked and what you found, like this:

```yaml
some-unit:
  verdict: fix
  note: >-
    The story says that the ibis was painted. The source only says that it was drawn.
```

- `ok`: true, clear and at its place. Small remarks and ideas for better words go into the note, also when something \
true could say more, or when one more need would help.
- `fix`: something is wrong, or not in the source, or missing, so that a learner could not follow. A rule has well-known \
exceptions, and no word such as “usually” says so. A concept holds two ideas that need exercises of their own. Or the \
source of the story could not be opened. Say what."""


def map_sheet(repo: Repo, subject: str, everything: bool = False) -> str:
    if subject not in repo.maps:
        raise RecordError(f"There is no map curriculum/{subject}/map.yaml.{closest(subject, repo.maps)}")
    now = seals(repo, subject)
    entries = _entries(repo, subject)
    stands = {part for part in now if part not in _waiting(repo, subject) and entries[part].verdict == "ok"}
    wanted = [part for part in now if everything or part not in stands]
    if not wanted:
        return f"Nothing is left to do on the map of {subject}.\n"
    title = repo.subjects[subject].title if subject in repo.subjects else subject
    page = [f"# The map of {title}", _WHO.format(subject=title.lower())]
    if wanted != [WHOLE]:
        page.append(_ASK.format(subject=title.lower()))
    page += [LINKS, BLOCKED] if wanted != [WHOLE] else [BLOCKED]
    if not _is_complete(repo, subject):
        page.append(_GROWS)
    needs = [need for _, unit in repo.unit_models(subject) if unit.id in wanted for concept in unit.concepts for need in concept.needs]
    if elsewhere := [need for need in needs if "/" in need]:
        page.append(_ELSEWHERE.format(need=elsewhere[0]))
    known = [unit for _, unit in repo.unit_models(subject) if unit.id not in wanted]
    if known:
        listed = "\n".join(f"- {unit.title}: {', '.join(concept.title for concept in unit.concepts)}" for unit in known)
        page.append(f"These units have been read already, and are here only so that you can follow:\n\n{listed}")
    for _, unit in repo.unit_models(subject):
        if unit.id in wanted:
            page += [f"## {unit.id}: {unit.title}", *_shown(repo, unit)]
    if WHOLE in wanted:
        page += [f"## {WHOLE}: the list as a whole", _WHOLE.format(subject=title.lower()), *_neighbours(repo, subject, title)]
    blank = form({"sheet": "map", "subject": subject, "seals": {part: now[part] for part in wanted}}, "units", wanted)
    return "\n\n".join([*page, "## Your answers", _HOW, f"```yaml\n{blank}```\n"])


def _neighbours(repo: Repo, subject: str, title: str) -> list[str]:
    """What the other subjects teach, and which of their ideas this map already links to."""
    renamed = aliases(concepts(repo))
    links: dict[str, dict[str, None]] = {}
    for _, unit in repo.unit_models(subject):
        for concept in unit.concepts:
            for link in (*concept.needs, *concept.related):
                name = full(link, subject)
                home, _, idea = renamed.get(name, name).partition("/")
                links.setdefault(home, {})[idea] = None
    lines = []
    for other in repo.subjects.values():
        if other.id != subject:
            ideas = ", ".join(f"`{idea}`" for idea in links.get(other.id, ()))
            lines.append(f"- {other.title}: {other.line}" + (f" This map links to {ideas}." if ideas else ""))
    return [_NEIGHBOURS.format(subject=title.lower()), "\n".join(lines)] if lines else []


def _shown(repo: Repo, unit: schema.Unit) -> list[str]:
    concepts = [
        f"- **{concept.title}** (`{concept.id}`, {concept.level}, needs {', '.join(concept.needs) or 'nothing'}): {concept.summary}"
        for concept in unit.concepts
    ]
    lessons = [f"- **{lesson.title}** teaches {', '.join(lesson.teaches)}. Goal: {lesson.goal}" for lesson in unit.lessons]
    if unit.checkpoint:
        lessons.append(f"- Checkpoint, **{unit.checkpoint.title}**, asks about every concept of the unit. Goal: {unit.checkpoint.goal}")
    animal = unit.animal
    return [
        f"Question: {unit.question}",
        f"Summary: {unit.summary}",
        "Concepts:\n\n" + "\n".join(concepts),
        "Lessons:\n\n" + "\n".join(lessons),
        f"Animal: {animal.name}. Its story: {animal.story}",
        *source_lines(repo, animal.source, animal.link),
        f"Place: {animal.where}",
    ]


# --- recording ------------------------------------------------------------------------------------


def record_map(repo: Repo, subject: str, filled: dict, by: str, on: str) -> dict[str, bool]:
    """Keeps a filled sheet next to the map. Returns for each part whether it passed."""
    if filled.get("subject") not in (None, subject):
        raise RecordError(f"This sheet is about {filled['subject']}, not {subject}.")
    refuse_unread(repo.map_review(subject))
    now = seals(repo, subject)
    made = {
        part: make(schema.ReadingReview, part=part, seal=now[part], by=by, on=on, **facts)
        for part, facts in given_parts(filled, "units", now).items()
    }
    entries = {**_entries(repo, subject), **made}
    review = schema.MapReview(format="map-review/1", subject=subject, units=[entries[part] for part in now if part in entries])
    save_review(repo.root / "curriculum" / subject / "review.yaml", review)
    return {part: entry.verdict == "ok" for part, entry in made.items()}
