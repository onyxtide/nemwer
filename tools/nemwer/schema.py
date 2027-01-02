"""The shape of every file that people and agents write. `docs/format.md` explains it in words."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from typing import Annotated, Any, ClassVar, Literal

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, StringConstraints

LEVELS = ("foundations", "core", "advanced", "expert")
COLOURS = ("ink", "blue", "gold", "ember", "leaf", "violet")


class Part(BaseModel):
    """A piece of a file. Unknown fields are refused, so a slip can't pass unseen."""

    model_config = ConfigDict(extra="forbid", strict=True, populate_by_name=True)

    # which fields hold words that a learner reads, and how long they can be
    TEXTS: ClassVar[dict[str, TextRule]] = {}


@dataclass(frozen=True)
class TextRule:
    soft: int  # words: above this the check warns
    hard: int  # words: above this the check fails
    marks: bool = True  # False: plain words only, because a screen reader or a drawing shows them


BODY = TextRule(60, 90)
ASK = TextRule(35, 50)
SAY = TextRule(40, 60)
HINT = TextRule(25, 40)
ITEM = TextRule(14, 24)
RECAP = TextRule(25, 40)
ANSWER = TextRule(30, 45)
ALT = TextRule(50, 80, marks=False)
LABEL = TextRule(8, 14, marks=False)
FIND = TextRule(20, 30, marks=False)
CAPTION = TextRule(20, 35)
NOTE = TextRule(90, 150, marks=False)
SOURCE = TextRule(90, 150)
# what lists, search and notifications show, where nothing can be drawn or tapped
LINE = TextRule(25, 40, marks=False)
ABOUT = TextRule(40, 60, marks=False)


def _as_text(value: Any) -> Any:
    """A bare number is a fine formula."""
    if isinstance(value, bool) or not isinstance(value, int | float):
        return value
    return repr(value)


Id = Annotated[str, StringConstraints(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$", max_length=60)]
# a concept of the same subject, or subject/concept
ConceptRef = Annotated[str, StringConstraints(pattern=r"^([a-z0-9]+(-[a-z0-9]+)*/)?[a-z0-9]+(-[a-z0-9]+)*$")]
Name = Annotated[str, StringConstraints(pattern=r"^[A-Za-z][A-Za-z0-9_]*$", max_length=20)]
Words = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=60)]
Short = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=28)]
Formula = Annotated[str, BeforeValidator(_as_text), StringConstraints(strip_whitespace=True, min_length=1)]
Day = Annotated[str, StringConstraints(pattern=r"^\d{4}-\d{2}-\d{2}$")]
Colour = Literal["ink", "blue", "gold", "ember", "leaf", "violet"]
Level = Literal["foundations", "core", "advanced", "expert"]


# --- pictures, graphs, tables and 3D models -------------------------------------------------------


class Credit(Part):
    source: Id
    changes: Words
    credit_line: Words | None = None


class Picture(Part):
    file: Words
    alt: Words
    credit: Credit | None = None
    TEXTS = {"alt": ALT}


class Image(Picture):
    type: Literal["image"]
    caption: Words | None = None
    TEXTS = {"alt": ALT, "caption": CAPTION}


class Model3D(Part):
    type: Literal["model"]
    model: Id
    caption: Words | None = None
    highlight: list[Words] = []
    animation: Words | None = None
    TEXTS = {"caption": CAPTION}


class Table(Part):
    type: Literal["table"]
    columns: list[Words] = Field(min_length=2, max_length=3)
    rows: list[list[Words]] = Field(min_length=1, max_length=6)
    caption: Words | None = None
    TEXTS = {"columns": LABEL, "rows": ITEM, "caption": CAPTION}


class Axis(Part):
    label: Words
    from_: float = Field(alias="from")
    to: float
    as_: Literal["number", "percent"] = Field("number", alias="as")
    scale: Literal["linear", "log"] = "linear"
    TEXTS = {"label": LABEL}


class Curve(Part):
    label: Words
    y: Formula
    colour: Colour = "blue"
    TEXTS = {"label": LABEL}


class Point(Part):
    x: Formula
    y: Formula
    label: Words | None = None
    TEXTS = {"label": LABEL}


class Plot(Part):
    alt: Words
    x: Axis
    y: Axis
    curves: list[Curve] = Field([], max_length=4)
    points: list[Point] = Field([], max_length=30)
    TEXTS = {"alt": ALT}


class Graph(Plot):
    type: Literal["graph"]
    caption: Words | None = None
    credit: Credit | None = None
    TEXTS = {"alt": ALT, "caption": CAPTION}


Visual = Annotated[Image | Model3D | Table | Graph, Field(discriminator="type")]


# --- exercises ------------------------------------------------------------------------------------


class Exercise(Part):
    ask: Words
    hints: list[Words] = Field([], max_length=2)


# `say` is what the app says to one answer. When that answer shows that somebody takes one idea for another,
# `mixes_up` names the other one.
class Option(Part):
    text: Words | None = None
    picture: Picture | None = None
    correct: bool = False
    say: Words
    mixes_up: ConceptRef | None = None
    check: Formula | None = None
    TEXTS = {"text": ITEM, "say": SAY}


class Choice(Exercise):
    type: Literal["choice"]
    pick: Literal["one", "many"] = "one"
    keep_order: bool = False
    options: list[Option] = Field(min_length=2, max_length=6)
    TEXTS = {"ask": ASK, "hints": HINT}


class BeforeAfter(Part):
    before: Formula
    after: Formula


class PredictItem(Part):
    text: Words
    goes: Literal["up", "same", "down"]
    say: Words
    mixes_up: ConceptRef | None = None
    check: BeforeAfter | None = None
    TEXTS = {"text": ITEM, "say": SAY}


class Predict(Exercise):
    type: Literal["predict"]
    change: Words
    items: list[PredictItem] = Field(min_length=2, max_length=5)
    TEXTS = {"ask": ASK, "hints": HINT, "change": ASK}


class WrongNumber(Part):
    """One slip with its number, or every number above or below a limit."""

    answer: float | None = None
    above: float | None = None
    below: float | None = None
    say: Words
    mixes_up: ConceptRef | None = None
    TEXTS = {"say": SAY}


class Number(Exercise):
    type: Literal["number"]
    answer: float
    unit: Words | None = None
    tolerance: float | Annotated[str, StringConstraints(pattern=r"^\d+(\.\d+)?%$")]
    given: dict[Name, Formula] = {}
    check: Formula | None = None
    from_: Id | None = Field(None, alias="from")
    right: Words
    wrong: list[WrongNumber] = Field([], max_length=8)
    otherwise: Words
    TEXTS = {"ask": ASK, "hints": HINT, "right": SAY, "otherwise": SAY}


class Symbol(Part):
    means: Words
    from_: float = Field(alias="from")
    to: float
    TEXTS = {"means": LABEL}


class WrongFormula(Part):
    answer: Formula
    say: Words
    mixes_up: ConceptRef | None = None
    TEXTS = {"say": SAY}


class FormulaExercise(Exercise):
    type: Literal["formula"]
    answer: Formula
    symbols: dict[Name, Symbol] = Field(min_length=1, max_length=6)
    check: Formula
    right: Words
    wrong: list[WrongFormula] = Field([], max_length=8)
    otherwise: Words
    TEXTS = {"ask": ASK, "hints": HINT, "right": SAY, "otherwise": SAY}


class WrongTile(Part):
    """A wrong tile in this gap. Without a tile it answers for all others there."""

    gap: Words
    tile: Words | None = None
    say: Words
    mixes_up: ConceptRef | None = None
    TEXTS = {"say": SAY}


class Fill(Exercise):
    type: Literal["fill"]
    text: Words
    extra: list[Words] = Field([], max_length=5)
    right: Words
    wrong: list[WrongTile] = Field([], max_length=12)
    TEXTS = {"ask": ASK, "hints": HINT, "text": BODY, "right": SAY}


class OrderItem(Part):
    text: Words
    say: Words | None = None  # why it comes after the one before it
    value: Formula | None = None
    TEXTS = {"text": ITEM, "say": SAY}


class Ends(Part):
    first: Words
    last: Words
    TEXTS = {"first": LABEL, "last": LABEL}


class Order(Exercise):
    type: Literal["order"]
    items: list[Words | OrderItem] = Field(min_length=3, max_length=7)
    ends: Ends | None = None
    right: Words
    TEXTS = {"ask": ASK, "hints": HINT, "items": ITEM, "right": SAY}


class SortItem(Part):
    text: Words
    say: Words
    mixes_up: ConceptRef | None = None
    TEXTS = {"text": ITEM, "say": SAY}


class SortGroup(Part):
    name: Words
    items: list[SortItem] = Field(min_length=1, max_length=6)
    TEXTS = {"name": LABEL}


class Sort(Exercise):
    type: Literal["sort"]
    groups: list[SortGroup] = Field(min_length=2, max_length=4)
    TEXTS = {"ask": ASK, "hints": HINT}


class LabelPlace(Part):
    part: Words
    name: Words
    find: Words
    say: Words | None = None
    TEXTS = {"name": LABEL, "find": FIND, "say": SAY}


class Label(Exercise):
    type: Literal["label"]
    figure: Picture
    places: list[LabelPlace] = Field(min_length=2, max_length=6)
    extra: list[Words] = Field([], max_length=3)
    right: Words
    TEXTS = {"ask": ASK, "hints": HINT, "extra": LABEL, "right": SAY}


class SpotLine(Part):
    text: Words
    correct: bool = False
    say: Words
    mixes_up: ConceptRef | None = None
    check: Formula | None = None
    TEXTS = {"text": ITEM, "say": SAY}


class SpotPlace(Part):
    part: Words
    find: Words
    correct: bool = False
    say: Words
    mixes_up: ConceptRef | None = None
    TEXTS = {"find": FIND, "say": SAY}


class Spot(Exercise):
    type: Literal["spot"]
    lines: list[SpotLine] = Field([], max_length=6)
    figure: Picture | None = None
    places: list[SpotPlace] = Field([], max_length=6)
    TEXTS = {"ask": ASK, "hints": HINT}


class Control(Part):
    id: Name
    label: Words
    unit: Words | None = None
    from_: float = Field(alias="from")
    to: float
    step: float = Field(gt=0)
    start: float
    TEXTS = {"label": LABEL}


class Readout(Part):
    label: Words
    value: Formula
    unit: Words | None = None
    as_: Literal["number", "percent"] = Field("number", alias="as")
    TEXTS = {"label": LABEL}


class WrongPosition(Part):
    when: Formula  # a condition, such as reach < 5
    say: Words
    mixes_up: ConceptRef | None = None
    TEXTS = {"say": SAY}


class Explore(Exercise):
    type: Literal["explore"]
    controls: list[Control] = Field(min_length=1, max_length=3)
    values: dict[Name, Formula] = {}
    graph: Plot | None = None
    readouts: list[Readout] = Field(min_length=1, max_length=4)
    goal: Formula | list[Formula]
    solution: dict[Name, float]
    right: Words
    wrong: list[WrongPosition] = Field([], max_length=8)
    TEXTS = {"ask": ASK, "hints": HINT, "right": SAY}


AnyExercise = Annotated[
    Choice | Predict | Number | FormulaExercise | Fill | Order | Sort | Label | Spot | Explore,
    Field(discriminator="type"),
]


# --- a lesson -------------------------------------------------------------------------------------


class StandsFor(Part):
    here: Words
    means: Words
    TEXTS = {"here": ITEM, "means": ITEM}


class Analogy(Part):
    picture: Words
    stands_for: list[StandsFor] = Field(min_length=1, max_length=5)
    stops_working: Words
    TEXTS = {"picture": ITEM, "stops_working": SAY}


class Step(Part):
    id: Id
    title: Title
    about: Id | None = None
    text: Words
    visual: Visual | None = None
    analogy: Analogy | None = None
    exercise: AnyExercise | None = None
    challenge: bool = False
    unsettled: bool = False
    uncited: Words | None = None
    TEXTS = {"title": LABEL, "text": BODY}


class Term(Part):
    id: Id
    term: Words
    means: Words
    TEXTS = {"term": LABEL, "means": ANSWER}


class Card(Part):
    id: Id
    concept: Id
    ask: Words
    answer: Words
    TEXTS = {"ask": ASK, "answer": ANSWER}


class Adapted(Part):
    source: Id
    parts: Words
    changes: Words
    credit_line: Words | None = None
    TEXTS = {"parts": NOTE, "changes": NOTE}


class Evidence(Part):
    id: Id
    source: Id
    where: Words
    says: Words
    quote: Words | None = None
    link: Annotated[str, StringConstraints(pattern=r"^https?://\S+$")] | None = None
    TEXTS = {"where": NOTE, "says": SOURCE}


class Lesson(Part):
    format: Literal["lesson/1"]
    id: Id
    kind: Literal["lesson", "checkpoint"] = "lesson"
    title: Title
    language: Annotated[str, StringConstraints(pattern=r"^[a-z]{2,3}$")]
    licence: Literal["CC-BY-SA-4.0", "CC-BY-NC-SA-4.0"]
    written_by: Literal["ai", "person", "both"]
    outcomes: list[Words] = Field(min_length=1, max_length=5)
    terms: list[Term] = Field([], max_length=10)
    steps: list[Step] = Field(min_length=1)
    recap: list[Words] = Field([], max_length=6)
    cards: list[Card] = Field([], max_length=8)
    adapted_from: list[Adapted] = []
    evidence: list[Evidence] = Field(min_length=1)
    TEXTS = {"title": LABEL, "outcomes": RECAP, "recap": RECAP}


# --- the maps -------------------------------------------------------------------------------------


class Subject(Part):
    id: Id
    title: Title
    area: Title
    line: Words
    expert_review: bool = False
    TEXTS = {"title": LABEL, "line": LINE}


class Subjects(Part):
    format: Literal["subjects/1"]
    subjects: list[Subject] = Field(min_length=1)


class SubjectMap(Part):
    format: Literal["map/1"]
    subject: Id
    complete: bool
    units: list[Id] = []


class Concept(Part):
    id: Id
    title: Title
    summary: Words
    level: Level
    needs: list[ConceptRef] = []
    related: list[ConceptRef] = []
    aliases: list[ConceptRef] = []
    sources: list[Id] = []
    TEXTS = {"title": LABEL, "summary": LINE}


class MapLesson(Part):
    id: Id
    title: Title
    short: Short
    goal: Words
    teaches: list[Id] = Field(min_length=1, max_length=3)
    TEXTS = {"title": LABEL, "short": LABEL, "goal": LINE}


class Checkpoint(Part):
    id: Id
    title: Title
    short: Short
    goal: Words
    TEXTS = {"title": LABEL, "short": LABEL, "goal": LINE}


class Animal(Part):
    """It stands on the page of its unit as raw stone, and each concept that is learned polishes a part of it."""

    model: Id
    name: Title
    story: Words
    source: Id
    where: Words
    link: Annotated[str, StringConstraints(pattern=r"^https?://\S+$")] | None = None
    TEXTS = {"name": LABEL, "story": ABOUT, "where": NOTE}


class Unit(Part):
    format: Literal["unit/1"]
    id: Id
    title: Title
    question: Words
    summary: Words
    animal: Animal
    concepts: list[Concept] = Field(min_length=1)
    lessons: list[MapLesson] = Field(min_length=1)
    checkpoint: Checkpoint | None = None
    TEXTS = {"title": LABEL, "question": LINE, "summary": ABOUT}


# --- tools of other scientists --------------------------------------------------------------------

SafeLink = Annotated[str, StringConstraints(pattern=r"^https://[\w-]+(\.[\w-]+)+(:\d+)?([/?#]\S*)?$")]


class ToolView(Part):
    """One place in a tool, and what a learner can do there."""

    title: Title
    link: SafeLink
    try_: Words = Field(alias="try")
    shows: list[ConceptRef] = Field(min_length=1, max_length=3)
    large_screen: bool = False
    TEXTS = {"title": LABEL, "try_": LINE}


class Tool(Part):
    id: Id
    title: Title
    made_by: Words
    link: SafeLink
    code: SafeLink
    licence: Words
    checked_on: Day
    views: list[ToolView] = Field(min_length=1)
    TEXTS = {"title": LABEL}


class Tools(Part):
    format: Literal["tools/1"]
    tools: list[Tool] = Field(min_length=1)


# --- the 3D library -------------------------------------------------------------------------------


class ModelFile(Part):
    format: Literal["model/1"]
    id: Id
    title: Title
    kind: Literal["character", "everyday", "scientific", "animal"]
    alt: Words
    polish: list[Words] = []
    parts: dict[Words, Words] = {}
    animations: dict[Words, Words] = {}
    licence: Literal["CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0"]
    made_by: Words
    made_with: Words
    link: Annotated[str, StringConstraints(pattern=r"^https?://\S+$")] | None = None
    sources: list[Id] = []
    not_to_scale: Words | None = None
    TEXTS = {"title": LABEL, "alt": ALT, "not_to_scale": ABOUT}


# --- reviews --------------------------------------------------------------------------------------


class Reviewed(Part):
    seal: Words
    by: Literal["ai", "person"]
    on: Day
    note: Words | None = None


class AnswerReview(Reviewed):
    step: Id
    answer: Any
    right: bool


class SourceReview(Reviewed):
    evidence: Id
    verdict: Literal["supported", "partly", "not-supported", "not-opened"]


class ReadingReview(Reviewed):
    part: Id
    verdict: Literal["ok", "fix"]


class Cleared(Part):
    rule: Words
    text: Words
    reason: Words
    by: Literal["ai", "person"]
    on: Day


class ExpertReview(Reviewed):
    name: Words
    role: Words


class Review(Part):
    format: Literal["review/1"]
    lesson: Id
    answers: list[AnswerReview] = []
    sources: list[SourceReview] = []
    reading: list[ReadingReview] = []
    cleared: list[Cleared] = []
    expert: list[ExpertReview] = []


class MapReview(Part):
    format: Literal["map-review/1"]
    subject: Id
    units: list[ReadingReview] = []


# --- a record of the source catalogue, owned by sources/ ------------------------------------------


class Source(BaseModel):
    """Only what the checks need. The catalogue has its own rules for the rest."""

    model_config = ConfigDict(extra="allow")

    id: Id
    title: str
    authors: list[str]
    kind: str
    link: str
    licence: str
    use: Literal["adapt", "adapt-nc", "ask-first", "cite-only"]
    ai_terms: Literal["none-seen", "allowed-noncommercial", "not-checked", "unclear", "ask-first", "forbidden"]
    checked_on: str
    checked_how: str | None = None
    year: int | None = None
    doi: str | None = None
    journal: str | None = None
    institution: str | None = None
    licence_note: str | None = None
    person_check: bool = False
    notes: str | None = None


# --- walking through a file -----------------------------------------------------------------------


def parts(part: Part, where: tuple[str | int, ...] = ()) -> Iterator[tuple[tuple[str | int, ...], Part]]:
    """This part of a file and every part inside it, each after the way to it."""
    yield where, part
    for name, info in type(part).model_fields.items():
        value = getattr(part, name)
        here = (*where, info.alias or name)
        if isinstance(value, Part):
            yield from parts(value, here)
        elif isinstance(value, list | dict):
            for key, item in value.items() if isinstance(value, dict) else enumerate(value):
                if isinstance(item, Part):
                    yield from parts(item, (*here, key))


@dataclass(frozen=True)
class Found:
    """One piece of text in a file, with the way to it."""

    where: tuple[str | int, ...]
    text: str
    rule: TextRule
    owner: Part
    field: str


def texts(part: Part, where: tuple[str | int, ...] = ()) -> Iterator[Found]:
    """Every text a learner can read in this part of a file, in the order of the file."""
    for name, info in type(part).model_fields.items():
        value = getattr(part, name)
        here = (*where, info.alias or name)
        rule = part.TEXTS.get(name)
        yield from _texts(value, here, rule, part, name)


def _texts(value: Any, here: tuple, rule: TextRule | None, owner: Part, field: str) -> Iterator[Found]:
    if isinstance(value, Part):
        yield from texts(value, here)
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from _texts(item, (*here, i), rule, owner, field)
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from _texts(item, (*here, key), rule, owner, field)
    elif isinstance(value, str) and rule:
        yield Found(here, value, rule, owner, field)
