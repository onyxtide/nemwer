"""Asking the registries about our sources. The tests never use the network: they answer with saved records."""

import pytest

from nemwer.online import check_sources
from nemwer.repo import Repo

BRIDGES = "10.1000/bridges.12"

# shaped like the answers of api.crossref.org in December 2026
GOOD = {
    "DOI": BRIDGES,
    "title": ["Falling from bridges"],
    "author": [{"given": "Ada", "family": "Müller", "sequence": "first"}],
    "issued": {"date-parts": [[2019, 10]]},
}
RETRACTED = {
    **GOOD,
    "title": ["RETRACTED: Falling from bridges"],
    "updated-by": [
        {"DOI": "10.1000/bridges.90", "type": "correction", "label": "Correction", "source": "retraction-watch"},
        {"DOI": "10.1000/bridges.99", "type": "retraction", "label": "Retraction", "source": "retraction-watch"},
    ],
}


class Registry:
    """Stands in for the network: known addresses give an answer, all others are not found."""

    def __init__(self, **answers):
        self.answers = {"https://api.crossref.org/works/10.1000%2Fbridges.12": (200, {"message": GOOD})}
        self.asked = []
        for name, answer in answers.items():
            self.answers[{"crossref": "https://api.crossref.org/works/10.1000%2Fbridges.12", "datacite": "https://api.datacite.org/dois/10.1000%2Fbridges.12"}[name]] = answer

    def __call__(self, address, want_json=True):
        self.asked.append(address)
        return self.answers.get(address, (404, None))


@pytest.fixture
def ask(small):
    def go(registry, refs=None, **facts):
        record = {"title": "Falling from bridges", "authors": ["Ada Muller", "Bo Chen"], "year": 2019, "doi": BRIDGES}
        small.source("open-book", **{"use": "adapt", "licence": "CC-BY-4.0", "ai_terms": "none-seen", "kind": "paper", **record, **facts})
        small.save()
        return check_sources(Repo(small.root), refs, fetch=registry)

    return go


def said(problems) -> list[tuple[str, str]]:
    return [(p.level, p.rule) for p in problems]


def test_a_source_that_is_what_it_says(ask):
    registry = Registry()
    assert ask(registry) == []
    assert registry.asked == ["https://api.crossref.org/works/10.1000%2Fbridges.12"]


def test_a_retracted_source_stops_the_lessons_that_use_it(ask):
    found = ask(Registry(crossref=(200, {"message": RETRACTED})))
    assert ("error", "source/retracted") in said(found)
    problem = next(p for p in found if p.rule == "source/retracted")
    assert "10.1000/bridges.99" in problem.message and "physics/drop-a-stone" in problem.message
    assert problem.path == "sources/records/open-book.yaml"


@pytest.mark.parametrize("title", ["RETRACTED: Falling from bridges", "Withdrawn: Falling from bridges", "Retracted Article: Falling from bridges"])
def test_a_title_can_say_that_a_paper_was_retracted(ask, title):
    assert said(ask(Registry(crossref=(200, {"message": {**GOOD, "title": [title]}})))) == [("error", "source/retracted")]


def test_a_correction_and_a_concern_are_worth_a_look(ask):
    notices = [{"DOI": "10.1000/a", "type": "erratum"}, {"DOI": "10.1000/b", "type": "expression_of_concern"}]
    found = ask(Registry(crossref=(200, {"message": {**GOOD, "updated-by": notices}})))
    assert said(found) == [("warning", "source/concern"), ("warning", "source/corrected")]


def test_a_doi_of_another_paper(ask):
    other = {**GOOD, "title": ["Soil bacteria of the Alps"]}
    found = ask(Registry(crossref=(200, {"message": other})))
    assert said(found) == [("error", "source/another-paper")]
    assert "Soil bacteria of the Alps" in found[0].message


@pytest.mark.parametrize(
    "title",
    [
        "Falling From Bridges",
        "Falling from <i>bridges</i>",
        "Falling from bridges: a study in three parts",
        "Falling from bridges.",
        "A dynamic survey of falling from bridges",
        "SECTION OF MECHANICS: FALLING FROM BRIDGES",
        "Caer desde puentes / Falling from bridges",
    ],
)
def test_small_differences_in_a_title_do_not_count(ask, title):
    assert ask(Registry(crossref=(200, {"message": {**GOOD, "title": [title]}}))) == []


def test_a_subtitle_of_our_own_does_not_count_either(ask):
    assert ask(Registry(), title="Falling from bridges: a study in three parts") == []


def test_a_short_title_must_stand_as_whole_words(ask):
    other = {**GOOD, "title": ["Earthquakes in history"]}
    assert said(ask(Registry(crossref=(200, {"message": other})), title="Art")) == [("error", "source/another-paper")]


def test_another_first_author_or_year(ask):
    assert said(ask(Registry(), authors=["Cy Twombly"])) == [("warning", "source/authors")]
    assert said(ask(Registry(), year=2009)) == [("warning", "source/year")]
    assert ask(Registry(), year=2020) == []  # online first, in print a year later


def test_a_name_that_the_registry_has_damaged(ask):
    """Crossref has lost letters of some old names. It writes a replacement character there."""
    registry = Registry(crossref=(200, {"message": {**GOOD, "author": [{"family": "M\ufffdller"}]}}))
    assert ask(registry) == []
    assert said(ask(registry, authors=["Ada Mills"])) == [("warning", "source/authors")]


def test_a_doi_from_datacite(ask):
    record = {"data": {"attributes": {"titles": [{"title": "Falling from bridges"}], "creators": [{"familyName": "Muller"}], "publicationYear": 2019}}}
    assert ask(Registry(crossref=(404, None), datacite=(200, record))) == []


def test_a_doi_that_nobody_knows(ask):
    found = ask(Registry(crossref=(404, None)))
    assert said(found) == [("error", "source/unknown-doi")]


def test_a_registry_that_does_not_answer_proves_nothing(ask):
    for status in (0, 403, 429, 503):
        assert said(ask(Registry(crossref=(status, None)))) == [("warning", "source/not-checked")]


def test_a_source_without_a_doi_is_opened(ask, small):
    registry = Registry()
    registry.answers["https://example.org/open-book"] = (200, None)
    assert ask(registry, doi=None) == []
    registry.answers["https://example.org/open-book"] = (410, None)
    assert said(ask(registry, doi=None)) == [("error", "source/dead-link")]
    registry.answers["https://example.org/open-book"] = (403, None)
    assert said(ask(registry, doi=None)) == [("warning", "source/not-checked")]


def test_a_link_to_the_exact_place_is_opened_too(ask, small):
    small.lesson["evidence"][0]["link"] = "https://example.org/open-book/page-7"
    found = ask(Registry())
    assert said(found) == [("error", "source/dead-link")]
    assert found[0].path == "lessons/physics/drop-a-stone/lesson.yaml"


def test_a_publisher_503_is_a_warning_while_crossref_still_succeeds(ask, small):
    springer_url = "https://link.springer.com/article/10.1000/bridges.12"
    small.lesson["evidence"][0]["link"] = springer_url
    registry = Registry()
    registry.answers[springer_url] = (503, None)
    found = ask(registry)
    assert said(found) == [("warning", "source/not-checked")]
    assert found[0].path == "lessons/physics/drop-a-stone/lesson.yaml"
    assert "503" in found[0].message
    assert found.answered is True
    assert (found.dois_total, found.dois_checked, found.dois_unchecked) == (1, 1, 0)

    # A link-only source returning 503 is also a warning, not an error.
    small.lesson["evidence"][0]["link"] = None
    registry = Registry()
    registry.answers["https://link.springer.com/book/10.1007/978-3-030-00000-0"] = (503, None)
    found = ask(registry, doi=None, link="https://link.springer.com/book/10.1007/978-3-030-00000-0")
    assert said(found) == [("warning", "source/not-checked")]
    assert "503" in found[0].message


def test_only_sources_in_use_are_asked_about(ask, small):
    small.source("never-used", use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper", doi="10.1000/unused")
    assert ask(Registry()) == []
    assert ask(Registry(), refs=["physics/drop-a-stone"]) == []
    registry = Registry()
    small.save()
    check_sources(Repo(small.root), None, fetch=registry, everything=True)
    assert any("unused" in address for address in registry.asked)


def test_the_same_address_is_asked_only_once(ask, small):
    small.source("second-record", use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper", doi=BRIDGES, title="Falling from bridges")
    registry = Registry()
    check_sources(Repo(small.root), None, fetch=registry, everything=True)
    assert len(registry.asked) == len(set(registry.asked))


def test_a_computer_that_does_not_answer_is_not_asked_again(ask, small):
    for name in ("second", "third"):
        small.source(name, use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper", doi=f"10.1000/{name}")
    asked = []

    def silence(address, want_json=True):
        asked.append(address)
        return 0, None

    small.save()
    found = check_sources(Repo(small.root), None, fetch=silence, everything=True)
    assert sum("api.crossref.org" in address for address in asked) == 1
    assert sum("10.1000/" in problem.message for problem in found) == 2


def test_a_record_that_can_not_be_read_was_not_checked(ask):
    found = ask(Registry(), use="whatever")
    assert said(found) == [("warning", "source/not-checked")]
    assert "nemwer check" in found[0].message


def test_a_short_title_substring_match_needs_author_and_year(ask):
    other = {**GOOD, "title": ["Population genetics of Drosophila"], "author": [{"family": "Smith"}], "issued": {"date-parts": [[2019]]}}
    assert said(ask(Registry(crossref=(200, {"message": other})), title="Genetics", authors=["Ada Muller"], year=2019)) == [
        ("error", "source/another-paper")
    ]
    wrong_year = {**GOOD, "title": ["Population genetics of Drosophila"], "author": [{"family": "Muller"}], "issued": {"date-parts": [[2001]]}}
    assert said(ask(Registry(crossref=(200, {"message": wrong_year})), title="Genetics", authors=["Ada Muller"], year=2019)) == [
        ("error", "source/another-paper")
    ]
    survey = {**GOOD, "title": ["A Dynamic Survey of Graph Labeling"], "author": [{"family": "Gallian"}], "issued": {"date-parts": [[2022]]}}
    assert ask(Registry(crossref=(200, {"message": survey})), title="Graph Labeling", authors=["Joseph Gallian"], year=2022) == []
    # Exact short title match still reports author/year warnings rather than another-paper
    assert said(ask(Registry(crossref=(200, {"message": {**GOOD, "title": ["Genetics"]}})), title="Genetics", authors=["Cy Twombly"], year=2019)) == [
        ("warning", "source/authors")
    ]


def test_checked_tracks_real_doi_responses(ask, small):
    found = ask(Registry(crossref=(429, None)))
    assert (found.dois_total, found.dois_checked, found.dois_unchecked) == (1, 0, 1)

    found = ask(Registry(crossref=(200, {"message": GOOD})))
    assert (found.dois_total, found.dois_checked, found.dois_unchecked) == (1, 1, 0)

    found = ask(Registry(crossref=(404, None), datacite=(404, None)))
    assert (found.dois_total, found.dois_checked, found.dois_unchecked) == (1, 1, 0)

    found = ask(Registry(crossref=(404, None), datacite=(500, None)))
    assert (found.dois_total, found.dois_checked, found.dois_unchecked) == (1, 0, 1)

    small.source("second", use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper", title="Other", authors=["Ada Muller"], year=2019, doi="10.1000/second")
    small.unit["concepts"][0]["sources"].append("second")
    registry = Registry(crossref=(200, {"message": GOOD}))
    registry.answers["https://api.crossref.org/works/10.1000%2Fsecond"] = (429, None)
    found = ask(registry)
    assert (found.dois_total, found.dois_checked, found.dois_unchecked) == (2, 1, 1)

    # Plain website link (no DOI) does not increment DOI counts
    registry = Registry()
    registry.answers["https://example.org/open-book"] = (403, None)
    small.unit["concepts"][0]["sources"] = ["open-book"]
    found = ask(registry, doi=None)
    assert (found.dois_total, found.dois_checked, found.dois_unchecked) == (0, 0, 0)


def test_fetch_retries_on_429_and_honors_retry_after(monkeypatch):
    import io
    import json
    import urllib.error
    import urllib.request

    from nemwer import online

    sleeps = []
    monkeypatch.setattr(online.time, "sleep", sleeps.append)
    calls = 0

    class Answer(io.BytesIO):
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    def fake_open(request, timeout=30):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise urllib.error.HTTPError(request.full_url, 429, "Too Many Requests", {"Retry-After": "12"}, None)
        if calls == 2:
            raise urllib.error.HTTPError(request.full_url, 429, "Too Many Requests", {"Retry-After": "999"}, None)
        return Answer(json.dumps({"ok": True}).encode())

    monkeypatch.setattr(urllib.request, "urlopen", fake_open)
    assert online.fetch("https://api.crossref.org/works/10.1000%2Ftest") == (200, {"ok": True})
    assert calls == 3
    assert sleeps[1] == 12
    assert sleeps[2] == 60


def test_fetch_asks_again_when_the_line_breaks(monkeypatch):
    import io
    import urllib.error
    import urllib.request

    from nemwer import online

    monkeypatch.setattr(online.time, "sleep", lambda _: None)
    lines = [urllib.error.URLError("reset by peer"), ConnectionResetError()]

    class Answer(io.BytesIO):
        status = 200

    def fake_open(request, timeout=30):
        if lines:
            raise lines.pop()
        return Answer(b"{}")

    monkeypatch.setattr(urllib.request, "urlopen", fake_open)
    assert online.fetch("https://api.crossref.org/works/10.1000%2Ftest") == (200, {})
