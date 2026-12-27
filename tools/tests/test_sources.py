"""The source catalogue in sources/ has a script of its own, build.py. These tests run it on a small made-up catalogue."""

import csv
import importlib.util
import json
from pathlib import Path

import pytest

BUILD = Path(__file__).parents[2] / "sources" / "build.py"

ROW = {
    "title": "How birds fly", "first_author": "Ada Wing and others", "year": "2023", "journal": "Annual Review of Wings",
    "doi": "10.1000/fly", "pmc": "PMC1", "licence": "CC-BY-4.0", "licence_check": "publisher deposit", "notice": "",
    "audit": "", "kind": "review", "main_subject": "biology", "branch": "Ecology", "topic": "Bird flight", "tier": "1",
    "cited_by": "12",
}
BOOK = {
    "id": "wing-book-birds", "title": "A Book of Birds", "authors": ["Ada Wing"], "kind": "textbook",
    "subjects": ["biology"], "level": "core", "link": "https://example.org/birds", "licence": "CC-BY-4.0",
    "licence_page": "https://example.org/birds", "checked_on": "2026-12-26", "checked_how": "own-site",
    "ai_terms": "none-seen", "use": "adapt",
}
PAPER = {
    **BOOK, "id": "wing-how-birds-fly", "title": "How birds fly", "journal": "Annual Review of Wings", "year": 2023,
    "kind": "review", "link": "https://doi.org/10.1000/fly", "doi": "10.1000/fly",
}
OTHER = {
    **PAPER, "id": "beak-old-study", "title": "An old study of beaks", "link": "https://doi.org/10.1000/old",
    "doi": "10.1000/old", "kind": "paper",
}


class Catalogue:
    """The files of a small catalogue: change the attributes, then ask for what the script says."""

    def __init__(self, folder, build):
        self.folder, self.build = folder, build
        self.records = [dict(BOOK), dict(PAPER)]
        self.rows = {"biology": [dict(ROW)], "physics": []}
        self.outside = {"stricter_licence": [], "still_used": []}
        self.start_here = ["wing-book-birds", "wing-how-birds-fly"]

    def write(self):
        for name in ("records", "subjects", "papers"):
            (self.folder / name).mkdir(exist_ok=True)
        for record in self.records:
            self.build.write_record(record)
        for name, group in (("biology", "Life sciences"), ("physics", "Maths and physics")):
            subject = {
                "id": name, "title": name.capitalize(), "group": group, "covers": "Everything.", "gaps": "nothing",
                "leaves_to": [{"topic": "The rest", "subject": "physics" if name == "biology" else "biology"}],
                "watch_out": ["Take care."], "start_here": self.start_here if name == "biology" else ["wing-book-birds"],
                "work_packages": [{"title": "Birds", "sources": ["wing-book-birds"]}],
            }
            (self.folder / "subjects" / f"{name}.json").write_text(json.dumps(subject), encoding="utf-8")
            with (self.folder / "papers" / f"{name}.csv").open("w", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(file, self.build.PAPER_COLUMNS, lineterminator="\n")
                writer.writeheader()
                writer.writerows(self.rows[name])
        (self.folder / "papers" / "outside.json").write_text(json.dumps(self.outside), encoding="utf-8")
        (self.folder / "README.md").write_text(
            "<!-- built by build.py: start -->\n<!-- built by build.py: end -->\n", encoding="utf-8")

    def problems(self) -> str:
        self.write()
        errors = []
        found = self.build.read_all(errors)
        return "\n".join(errors + self.build.check(*found))

    def page(self, name="biology") -> str:
        self.write()
        assert self.build.main([]) is None
        return (self.folder / "subjects" / f"{name}.md").read_text(encoding="utf-8")


@pytest.fixture
def catalogue(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("sources_build", BUILD)
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)
    for name, path in (("RECORDS", "records"), ("SUBJECTS", "subjects"), ("PAPERS", "papers"), ("README", "README.md")):
        monkeypatch.setattr(build, name, tmp_path / path)
    monkeypatch.setattr(build, "crossref", lambda doi: None)
    return Catalogue(tmp_path, build)


def test_a_catalogue_whose_papers_are_all_listed_is_good(catalogue):
    assert catalogue.problems() == ""


# Papers come only from the lists


@pytest.mark.parametrize("change", [
    {},
    {"journal": None, "kind": "preprint"},
    {"journal": None, "kind": "review", "doi": None, "link": "https://arxiv.org/abs/2101.00001"},
    {"kind": "lecture-notes"},
    {"doi": None, "link": "https://example.org/old-study"},
], ids=["paper", "preprint", "review on arXiv", "lecture notes in a journal", "paper without a DOI"])
def test_a_paper_outside_the_lists_is_a_problem(catalogue, change):
    catalogue.records.append({**OTHER, **change})
    problems = catalogue.problems()
    assert "records/beak-old-study.yaml: this paper isn't in the paper lists" in problems
    assert "sources/papers/README.md" in problems


@pytest.mark.parametrize("change", [
    {"kind": "textbook"},
    {"kind": "lecture-notes", "doi": None, "link": "https://arxiv.org/abs/2101.00001"},
    {"kind": "review", "link": "https://example.org/report"},
], ids=["book", "lecture notes on arXiv", "report"])
def test_books_courses_and_reports_dont_have_to_be_listed(catalogue, change):
    catalogue.records.append({**OTHER, "journal": None, **change})
    assert catalogue.problems() == ""


def test_the_case_of_a_doi_makes_no_difference(catalogue):
    catalogue.records[1]["doi"] = "10.1000/FLY"
    assert catalogue.problems() == ""


def test_a_broken_record_hides_nothing_about_the_others(catalogue):
    catalogue.records += [{**OTHER, "id": "half-a-record", "licence": None}, dict(OTHER)]
    problems = catalogue.problems()
    assert "records/half-a-record.yaml: missing: licence" in problems
    assert "records/beak-old-study.yaml: this paper isn't in the paper lists" in problems


@pytest.mark.parametrize("group", ["stricter_licence", "still_used"])
def test_an_exception_has_to_be_named(catalogue, group):
    catalogue.records.append(dict(OTHER))
    catalogue.outside[group] = ["beak-old-study"]
    assert catalogue.problems() == ""


def test_an_exception_ends_when_its_record_goes(catalogue):
    catalogue.outside["still_used"] = ["beak-old-study"]
    assert 'papers/outside.json: there is no record "beak-old-study"' in catalogue.problems()


def test_an_exception_ends_when_its_paper_is_listed(catalogue):
    catalogue.outside["still_used"] = ["wing-how-birds-fly"]
    assert 'papers/outside.json: "wing-how-birds-fly" is in the paper lists' in catalogue.problems()


def test_the_file_with_the_exceptions_has_two_groups(catalogue):
    catalogue.outside = {"stricter_licence": []}
    assert "papers/outside.json: it needs the lists stricter_licence and still_used" in catalogue.problems()


def test_a_record_and_the_lists_name_the_same_licence(catalogue):
    catalogue.records[1].update(licence="CC-BY-NC-ND-4.0", use="cite-only")
    assert "records/wing-how-birds-fly.yaml: the licence is CC-BY-NC-ND-4.0, but the paper lists say CC-BY-4.0" \
        in catalogue.problems()


@pytest.mark.parametrize("listed, recorded, fits", [
    ("CC-BY", "CC-BY-4.0", True),  # the article names the version, and the lists don't always know it
    ("CC-BY", "CC-BY-SA-4.0", False),
    ("CC-BY-4.0", "CC-BY", False),
    ("CC-BY-4.0", "CC-BY-3.0", False),
])
def test_a_record_can_add_the_version_of_a_licence(catalogue, listed, recorded, fits):
    catalogue.rows["biology"][0]["licence"] = listed
    catalogue.records[1]["licence"] = recorded
    problem = f"the licence is {recorded}, but the paper lists say {listed}"
    assert (problem in catalogue.problems()) is not fits


def test_nothing_new_starts_from_an_exception(catalogue):
    catalogue.records.append(dict(OTHER))
    catalogue.outside["still_used"] = ["beak-old-study"]
    catalogue.start_here.append("beak-old-study")
    assert 'subjects/biology.json: "beak-old-study" isn\'t in the paper lists' in catalogue.problems()


def test_the_main_subject_of_a_paper_is_one_of_its_lists(catalogue):
    catalogue.rows["biology"][0]["main_subject"] = "physics"
    assert "papers/biology.csv, line 2: the paper is missing from the list of its main subject, physics" in catalogue.problems()


def test_a_paper_is_the_same_in_every_list(catalogue):
    catalogue.rows["physics"].append({**ROW, "tier": "2"})
    assert "10.1000/fly" in catalogue.problems()
    catalogue.rows["physics"][0]["tier"] = "1"
    assert catalogue.problems() == ""


# The page of a subject


def test_an_exception_stands_apart_on_the_page_of_its_subject(catalogue):
    catalogue.records.append(dict(OTHER))
    catalogue.outside["still_used"] = ["beak-old-study"]
    page = catalogue.page()
    begin, last = page.split("## Not for anything new")
    assert "`wing-how-birds-fly`" in begin.split("## Papers to begin with")[1]
    assert "beak-old-study" not in begin
    assert "`beak-old-study`" in last


def test_a_page_without_exceptions_says_nothing_about_them(catalogue):
    assert "Not for anything new" not in catalogue.page()


def test_an_exception_counts_for_nothing(catalogue):
    before = catalogue.page()
    catalogue.records.append({**OTHER, "licence": "CC-BY-NC-4.0", "use": "adapt-nc"})
    catalogue.outside["still_used"] = ["beak-old-study"]
    table = next(line for line in before.splitlines() if line.startswith("| 1 |"))
    assert table in catalogue.page()
    assert "| [Biology](subjects/biology.md) | 1 | 0 | 1 |" in (catalogue.folder / "README.md").read_text(encoding="utf-8")


# Starting a record


def started(catalogue, doi="10.1000/fly") -> dict:
    catalogue.records = [dict(BOOK)]
    catalogue.start_here = ["wing-book-birds"]
    catalogue.write()
    catalogue.build.main(["record", doi])
    path, = (path for path in (catalogue.folder / "records").glob("*.yaml") if path.stem != "wing-book-birds")
    return catalogue.build.read_record(path)


def test_a_record_starts_only_from_a_listed_paper(catalogue):
    with pytest.raises(SystemExit, match="isn't in the paper lists"):
        started(catalogue, "10.1000/other")


def test_a_new_record_passes_the_check(catalogue):
    record = started(catalogue)
    assert record["id"] == "wing-how-birds-fly" and record["kind"] == "review"
    assert catalogue.problems() == ""


def test_the_main_subject_comes_first_in_a_new_record(catalogue):
    row = {**ROW, "main_subject": "physics"}
    catalogue.rows = {"biology": [dict(row)], "physics": [dict(row)]}
    assert started(catalogue)["subjects"] == ["physics", "biology"]


@pytest.mark.parametrize("licence_check, page, how", [
    ("publisher deposit", "https://api.crossref.org/works/10.1000/fly", "publisher-deposit"),
    ("publisher deposit and PMC", "https://api.crossref.org/works/10.1000/fly", "publisher-deposit"),
    ("full text at PMC", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1", "own-site"),
    ("article page", "https://doi.org/10.1000/fly", "own-site"),
])
def test_a_new_record_says_where_the_licence_was_read(catalogue, licence_check, page, how):
    catalogue.rows["biology"][0]["licence_check"] = licence_check
    record = started(catalogue)
    assert (record["licence_page"], record["checked_how"]) == (page, how)


@pytest.mark.parametrize("listed, kind", [
    ("research paper", "paper"), ("comment", "paper"), ("book", "monograph"), ("tutorial", "review"),
    ("explainer for young readers", "review"), ("lecture notes", "lecture-notes"), ("preprint", "preprint"),
])
def test_every_kind_in_the_lists_has_a_kind_of_record(catalogue, listed, kind):
    catalogue.rows["biology"][0]["kind"] = listed
    assert started(catalogue)["kind"] == kind
    assert catalogue.problems() == ""


@pytest.mark.parametrize("listed, authors, more", [
    ("Ada Wing", ["Ada Wing"], {}),
    ("Ada Wing and Ben Beak", ["Ada Wing", "Ben Beak"], {}),
    ("Ada Wing and others", ["Ada Wing"], {"et_al": True}),
    ("Wing, Ada and others", ["Ada Wing"], {"et_al": True}),
    ("Ada Wing (editor)", ["Ada Wing"], {"editors": True}),
    ("Ada Wing and Ben Beak (editors)", ["Ada Wing", "Ben Beak"], {"editors": True}),
    ("Ada Wing and others (editors)", ["Ada Wing"], {"et_al": True, "editors": True}),
])
@pytest.mark.parametrize("answer", [None, {"volume": "7"}], ids=["Crossref out of reach", "Crossref without authors"])
def test_the_authors_come_from_the_lists_if_crossref_has_none(catalogue, monkeypatch, listed, authors, more, answer):
    monkeypatch.setattr(catalogue.build, "crossref", lambda doi: answer)
    catalogue.rows["biology"][0]["first_author"] = listed
    record = started(catalogue)
    assert (record["id"], record["authors"]) == ("wing-how-birds-fly", authors)
    assert {key: record[key] for key in ("et_al", "editors") if key in record} == more
    assert catalogue.problems() == ""


@pytest.mark.parametrize("kind, journal, doi, link", [
    ("book", "Feather eBooks", "10.1000/fly", "https://doi.org/10.1000/fly"),
    ("preprint", "arXiv", "10.48550/arxiv.2101.00001", "https://arxiv.org/abs/2101.00001"),
])
def test_books_and_preprints_have_no_journal(catalogue, kind, journal, doi, link):
    catalogue.rows["biology"][0].update(kind=kind, journal=journal, doi=doi, licence_check="article page")
    record = started(catalogue, doi)
    assert "journal" not in record
    assert (record["link"], record["licence_page"]) == (link, link)


def test_what_the_audit_says_is_passed_on(catalogue, capsys):
    catalogue.rows["biology"][0]["audit"] = "not peer reviewed"
    started(catalogue)
    assert "not peer reviewed" in capsys.readouterr().out
