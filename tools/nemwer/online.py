"""Asks the DOI registries whether our sources are what their records say, and whether one has been retracted.

This needs the network, so it is not part of `nemwer check`. GitHub runs it for everything once a week, and in
each pull request for what has changed.
"""

from __future__ import annotations

import difflib
import json
import re
import time
import unicodedata
import urllib.error
import urllib.request
from collections.abc import Callable, Iterable, Iterator
from typing import Any
from urllib.parse import quote, urlsplit

from . import schema
from .problems import ERROR, WARNING, Problem
from .repo import File, Repo

CROSSREF = "https://api.crossref.org/works/"
DATACITE = "https://api.datacite.org/dois/"
# generic on purpose: it names neither a person nor an account
_AGENT = "source-check/1.0"
_PAUSE = 0.3  # seconds between two questions, so that nobody is flooded
_TAKEN_BACK = ("retraction", "partial_retraction", "withdrawal", "removal")
_CORRECTED = ("correction", "corrigendum", "erratum")
_TITLE_SAYS = re.compile(r"\W*(retracted|withdrawn|removed|retraction)\b( article| paper)?\W+", re.IGNORECASE)

# (status, content): 0 when nobody answered
Answer = tuple[int, Any]
Fetch = Callable[..., Answer]


def fetch(address: str, want_json: bool = True) -> Answer:
    request = urllib.request.Request(address, headers={"User-Agent": _AGENT, "Accept": "application/json" if want_json else "*/*"})
    for attempt in range(3):
        time.sleep(_PAUSE + 3 * attempt)
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                return answer.status, json.load(answer) if want_json else None
        except urllib.error.HTTPError as error:
            status = error.code
            if status != 429 and status < 500:
                break
        except TimeoutError:
            status = 0
        except (OSError, ValueError):
            return 0, None  # there is no way to this computer, or its answer makes no sense
    return status, None


class Checked(list[Problem]):
    """Problems found while checking sources, together with whether any server answered."""

    def __init__(self, problems: Iterable[Problem], *, answered: bool) -> None:
        super().__init__(problems)
        self.answered = answered


def check_sources(
    repo: Repo, refs: Iterable[str] | None = None, fetch: Fetch = fetch, everything: bool = False, records: Iterable[str] = ()
) -> Checked:
    """Looks up the sources of some lessons, of all lessons and maps, or of the whole catalogue.

    `records` names sources to look up as well, whether a lesson uses them or not.
    """
    asked: dict[tuple, Answer] = {}
    silent: set[str] = set()

    def ask(address: str, want_json: bool = True) -> Answer:
        host = urlsplit(address).netloc
        if (address, want_json) not in asked:
            asked[address, want_json] = (0, None) if host in silent else fetch(address, want_json)
            if asked[address, want_json][0] == 0:
                silent.add(host)
        return asked[address, want_json]

    used = _used(repo, refs)
    found: list[Problem] = []
    for name in repo.source_files if everything else dict.fromkeys([*used, *records]):
        file = repo.source_files.get(name)
        if file and file.model:
            found += _check_source(file, file.model, used.get(name, []), ask)
        elif file:
            message = f"This record can't be read, so nothing was looked up. Run `nemwer check {file.path}`."
            found.append(file.problem((), "source/not-checked", message, WARNING))
    for ref in repo.lesson_refs if refs is None else refs:
        file = repo.lesson(ref)
        if file.model:
            for n, item in enumerate(file.model.evidence):
                if item.link:
                    found += _check_link(file, ("evidence", n, "link"), item.link, ask)
    answered = not asked or any(status != 0 for status, _ in asked.values())
    return Checked(sorted(set(found), key=lambda p: (p.path, p.line, p.rule)), answered=answered)


def _used(repo: Repo, refs: Iterable[str] | None) -> dict[str, list[str]]:
    """The sources in use, with the lessons and maps that use them."""
    used: dict[str, list[str]] = {}

    def note(source: str, where: str) -> None:
        if where not in used.setdefault(source, []):
            used[source].append(where)

    for ref in repo.lesson_refs if refs is None else refs:
        lesson = repo.lesson(ref).model
        if lesson:
            for item in [*lesson.evidence, *lesson.adapted_from]:
                note(item.source, ref)
    if refs is None:
        for subject in repo.units:
            for _, unit in repo.unit_models(subject):
                for concept in unit.concepts:
                    for source in concept.sources:
                        note(source, f"the map of {subject}")
    return used


def _check_source(file: File, source: schema.Source, used: list[str], ask: Fetch) -> Iterator[Problem]:
    if not source.doi:
        yield from _check_link(file, ("link",), source.link, ask)
        return
    at = ("doi",)
    status, record = _registered(source.doi, ask)
    if status == 404:
        yield file.problem(at, "source/unknown-doi", f"No registry knows the DOI {source.doi}. Look the source up again.", ERROR)
        return
    if record is None:
        yield _not_checked(file, at, f"the DOI {source.doi}", status)
        return

    said = _TITLE_SAYS.match(record["title"])
    title = record["title"][said.end() :] if said else record["title"]
    if not _same_title(title, source.title):
        message = f"The DOI {source.doi} belongs to “{title}”, not to “{source.title}”."
        yield file.problem(at, "source/another-paper", message, ERROR)
        return
    if not _is_among(record["author"], source.authors):
        yield file.problem(("authors",), "source/authors", f"The registry names {record['author']} as the first author.", WARNING)
    if record["year"] and source.year and abs(record["year"] - source.year) > 1:
        yield file.problem(("year",), "source/year", f"The registry says {record['year']}, the record {source.year}.", WARNING)

    where = f" Used in: {', '.join(used)}." if used else ""
    notices = {kind: [notice for notice in record["notices"] if notice[0] in kind] for kind in (_TAKEN_BACK, _CORRECTED, ("expression_of_concern",))}
    if said or notices[_TAKEN_BACK]:
        notice = "".join(f" The notice: https://doi.org/{doi}" for _, doi in notices[_TAKEN_BACK][:1])
        message = f"“{source.title}” has been retracted. Replace it, and every claim that rests on it.{where}{notice}"
        yield file.problem(at, "source/retracted", message, ERROR)
        return
    for _, doi in notices[("expression_of_concern",)]:
        message = f"The journal has published a concern about this source: https://doi.org/{doi} Read it before you rely on the source.{where}"
        yield file.problem(at, "source/concern", message, WARNING)
    for _, doi in notices[_CORRECTED]:
        message = f"A correction has been published: https://doi.org/{doi} Check that it doesn't touch what we say.{where}"
        yield file.problem(at, "source/corrected", message, WARNING)


def _registered(doi: str, ask: Fetch) -> tuple[int, dict | None]:
    """What Crossref says about a DOI, or DataCite when Crossref doesn't know it."""
    status, answer = ask(CROSSREF + quote(doi, safe=""))
    if status == 200:
        return status, _from_crossref(answer["message"])
    if status != 404:
        return status, None
    status, answer = ask(DATACITE + quote(doi, safe=""))
    return status, _from_datacite(answer["data"]["attributes"]) if status == 200 else None


def _from_crossref(work: dict) -> dict:
    authors = work.get("author") or work.get("editor") or [{}]
    dates = (work.get("issued") or {}).get("date-parts") or [[None]]
    return {
        "title": " ".join(work.get("title") or [""]),
        "author": authors[0].get("family") or authors[0].get("name") or "",
        "year": dates[0][0] if dates[0] else None,
        "notices": [(notice.get("type", ""), notice.get("DOI", "")) for notice in work.get("updated-by") or []],
    }


def _from_datacite(work: dict) -> dict:
    author = (work.get("creators") or [{}])[0]
    return {
        "title": (work.get("titles") or [{}])[0].get("title", ""),
        "author": author.get("familyName") or author.get("name", ""),
        "year": work.get("publicationYear"),
        "notices": [],
    }


def _check_link(file: File, where: tuple, link: str, ask: Fetch) -> Iterator[Problem]:
    status, _ = ask(link, False)
    if status in (404, 410):
        yield file.problem(where, "source/dead-link", f"There is nothing at {link} any more.", ERROR)
    elif not 200 <= status < 400:
        yield _not_checked(file, where, link, status)


def _not_checked(file: File, where: tuple, what: str, status: int) -> Problem:
    why = f"the server answered {status}" if status else "nobody answered"
    return file.problem(where, "source/not-checked", f"Could not check {what}: {why}.", WARNING)


def _plain(words: str) -> str:
    """Letters and digits only, without accents and markup."""
    words = re.sub(r"<[^>]+>", "", words)
    words = "".join(sign for sign in unicodedata.normalize("NFKD", words) if not unicodedata.combining(sign))
    return re.sub(r"[\W_]+", " ", words).casefold().strip()


def _is_among(name: str, authors: list[str]) -> bool:
    """Whether we name this author too. Where the registry has lost a letter, any letter will do."""
    pieces = [re.escape(_plain(piece)) for piece in name.split("\N{REPLACEMENT CHARACTER}")]
    return re.search(r"\w*".join(pieces), _plain(" ".join(authors))) is not None


def _same_title(one: str, two: str) -> bool:
    one, two = _plain(one), _plain(two)
    # one of them may leave out a subtitle, a section heading or another language
    if one and two and (f" {two} " in f" {one} " or f" {one} " in f" {two} "):
        return True
    return difflib.SequenceMatcher(None, one, two).ratio() >= 0.85
