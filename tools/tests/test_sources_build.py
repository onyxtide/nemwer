"""Hardening checks for sources/build.py: watchlisted journals, preprints, Springer PMC links, and fraud lists."""

import csv
import importlib.util
import io
import json
import urllib.error
import urllib.request
from pathlib import Path

import pytest

BUILD = Path(__file__).parents[2] / "sources" / "build.py"

ROW = {
    "title": "How birds fly",
    "first_author": "Ada Wing and others",
    "year": "2023",
    "journal": "Annual Review of Wings",
    "doi": "10.1000/fly",
    "pmc": "PMC123456",
    "licence": "CC-BY-4.0",
    "licence_check": "publisher deposit",
    "notice": "",
    "audit": "",
    "kind": "review",
    "main_subject": "biology",
    "branch": "Ecology",
    "topic": "Bird flight",
    "tier": "1",
    "cited_by": "12",
}
BOOK = {
    "id": "wing-book-birds",
    "title": "A Book of Birds",
    "authors": ["Ada Wing"],
    "kind": "textbook",
    "subjects": ["biology"],
    "level": "core",
    "link": "https://example.org/birds",
    "licence": "CC-BY-4.0",
    "licence_page": "https://example.org/birds",
    "checked_on": "2026-12-26",
    "checked_how": "own-site",
    "ai_terms": "none-seen",
    "use": "adapt",
}


class SmallCatalogue:
    """Isolated catalogue layout matching sources/ for testing build.py without touching real files."""

    def __init__(self, folder, build):
        self.folder = folder
        self.build = build
        self.records = [dict(BOOK)]
        self.rows = {"biology": [dict(ROW)]}
        self.outside = {"stricter_licence": [], "still_used": []}

    def write(self):
        for name in ("records", "subjects", "papers"):
            (self.folder / name).mkdir(exist_ok=True)
        for record in self.records:
            self.build.write_record(record)
        subject = {
            "id": "biology",
            "title": "Biology",
            "group": "Life sciences",
            "covers": "Everything.",
            "gaps": "nothing",
            "leaves_to": [],
            "watch_out": ["Take care."],
            "start_here": ["wing-book-birds"],
            "work_packages": [{"title": "Birds", "sources": ["wing-book-birds"]}],
        }
        (self.folder / "subjects" / "biology.json").write_text(json.dumps(subject), encoding="utf-8")
        with (self.folder / "papers" / "biology.csv").open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, self.build.PAPER_COLUMNS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(self.rows["biology"])
        (self.folder / "papers" / "outside.json").write_text(json.dumps(self.outside), encoding="utf-8")
        (self.folder / "README.md").write_text(
            "<!-- built by build.py: start -->\n<!-- built by build.py: end -->\n",
            encoding="utf-8",
        )

    def read_and_check(self):
        self.write()
        errors = []
        found = self.build.read_all(errors)
        return errors + self.build.check(*found)


@pytest.fixture
def cat(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("sources_build_hardening", BUILD)
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)
    for name, path in (("RECORDS", "records"), ("SUBJECTS", "subjects"), ("PAPERS", "papers"), ("README", "README.md")):
        monkeypatch.setattr(build, name, tmp_path / path)
    monkeypatch.setattr(build, "crossref", lambda doi: None)
    return SmallCatalogue(tmp_path, build)


class FakeResponse(io.BytesIO):
    def __init__(self, text: str, status: int = 200):
        super().__init__(text.encode("utf-8"))
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def _retraction_watch_csv(extra_rows=(), count=50_000):
    header = "Record ID,Title,OriginalPaperDOI,RetractionDate,RetractionNature\n"
    filler = "".join(f"{i},Clean Paper {i},10.9999/clean.{i},01/01/2025 0:00,Correction\n" for i in range(count))
    extras = "".join(f"{900_000 + i},{title},{doi},{date},{nature}\n" for i, (title, doi, date, nature) in enumerate(extra_rows))
    return header + filler + extras


def test_constants_match_expected_values(cat):
    assert cat.build.BLACKLIGHT_LIST == "https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv"
    assert (
        cat.build.PUBLICPAPER_FLAGGED
        == "https://publicpaper.org/findings?view=papers&author=&category=&status=flagged&kind="
    )
    assert cat.build.SPRINGER_PREFIXES == ("10.1038/", "10.1007/", "10.1186/", "10.1057/")


@pytest.mark.parametrize("audit", ["journal on a watch list", "recent, few citations; journal on a watch list"])
def test_check_rejects_watchlisted_journal_in_paper_lists(cat, audit):
    cat.rows["biology"][0]["audit"] = audit
    problems = "\n".join(cat.read_and_check())
    assert "papers/biology.csv, line 2" in problems
    assert "watch list" in problems.lower()


def test_new_record_refuses_watchlisted_journal(cat):
    cat.rows["biology"][0]["audit"] = "journal on a watch list"
    cat.write()
    with pytest.raises(SystemExit, match="watch list"):
        cat.build.main(["record", "10.1000/fly"])
    assert list((cat.folder / "records").glob("*.yaml")) == [cat.folder / "records" / "wing-book-birds.yaml"]


def test_new_record_warns_prominently_for_preprint(cat, capsys):
    cat.rows["biology"][0]["audit"] = "not peer reviewed"
    cat.write()
    cat.build.main(["record", "10.1000/fly"])
    out = capsys.readouterr().out
    assert "not peer reviewed" in out
    assert "WARNING" in out
    assert "settled background" in out.lower()
    assert "empirical" in out.lower()


@pytest.mark.parametrize(
    "doi",
    [
        "10.1038/s41586-026-00001-1",
        "10.1007/s00220-026-00001-1",
        "10.1186/s13059-026-00001-1",
        "10.1057/s41599-026-00001-1",
    ],
)
def test_new_record_prefers_pmc_link_for_springer_doi(cat, doi):
    cat.rows["biology"][0].update(doi=doi, pmc="PMC9876543", licence_check="article page")
    cat.write()
    cat.build.main(["record", doi])
    record = cat.build.read_record(cat.folder / "records" / "wing-how-birds-fly.yaml")
    assert record["doi"] == doi
    assert record["link"] == "https://pmc.ncbi.nlm.nih.gov/articles/PMC9876543/"
    assert record["licence_page"] == "https://pmc.ncbi.nlm.nih.gov/articles/PMC9876543/"


def test_new_record_warns_for_springer_doi_without_pmc(cat, capsys):
    doi = "10.1038/s41586-026-00002-2"
    cat.rows["biology"][0].update(doi=doi, pmc="")
    cat.write()
    cat.build.main(["record", doi])
    record = cat.build.read_record(cat.folder / "records" / "wing-how-birds-fly.yaml")
    assert record["link"] == f"https://doi.org/{doi}"
    assert record["doi"] == doi
    out = capsys.readouterr().out
    assert "Springer Nature" in out
    assert "Jan 3" in out
    assert "PMC" in out


def test_new_record_keeps_doi_link_for_non_springer_with_pmc(cat):
    cat.rows["biology"][0].update(doi="10.1000/fly", pmc="PMC123456")
    cat.write()
    cat.build.main(["record", "10.1000/fly"])
    record = cat.build.read_record(cat.folder / "records" / "wing-how-birds-fly.yaml")
    assert record["link"] == "https://doi.org/10.1000/fly"


def test_retractions_passes_when_all_three_lists_are_clean(cat, monkeypatch, capsys):
    cat.write()
    rw_csv = _retraction_watch_csv()
    bl_csv = (
        "journal,year,title,citation_count,paper_link,source_data_link,summary,note\n"
        'Bad J,2026,Bad paper,1,https://doi.org/10.5555/bad.1,No,"• Fake",\n'
    )
    pages_seen = []

    def fake_urlopen(request, timeout=60):
        url = request.full_url if hasattr(request, "full_url") else request
        if url == cat.build.RETRACTION_LIST:
            return FakeResponse(rw_csv)
        if url == cat.build.BLACKLIGHT_LIST:
            return FakeResponse(bl_csv)
        if url.startswith(cat.build.PUBLICPAPER_FLAGGED):
            pages_seen.append(url)
            if url.endswith("&page=1"):
                return FakeResponse('<a href="https://doi.org/10.5555/pp1">1</a><a href="?page=2">next</a>')
            if url.endswith("&page=2"):
                return FakeResponse('<a href="https://doi.org/10.5555/pp2">2</a>')
        raise AssertionError(f"Unexpected URL: {url}")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    cat.build.main(["retractions"])
    out = capsys.readouterr().out
    assert "None of our papers is retracted or in doubt." in out
    assert len(pages_seen) == 2
    assert "Blacklight" in out
    assert "PublicPaper" in out


def test_retractions_hard_fails_on_blacklight_match_with_csv_delimiter_and_punctuation(cat, monkeypatch):
    cat.write()
    rw_csv = _retraction_watch_csv()
    bl_csv = (
        "journal,year,title,citation_count,paper_link,source_data_link,summary,note\n"
        'Bad J,2026,Seeded RNG,5,https://doi.org/10.1000/FLY.,No,"• See 10.1000/other).",\n'
    )

    def fake_urlopen(request, timeout=60):
        url = request.full_url if hasattr(request, "full_url") else request
        if url == cat.build.RETRACTION_LIST:
            return FakeResponse(rw_csv)
        if url == cat.build.BLACKLIGHT_LIST:
            return FakeResponse(bl_csv)
        if url.startswith(cat.build.PUBLICPAPER_FLAGGED):
            return FakeResponse("<p>none</p>")
        raise AssertionError(f"Unexpected URL: {url}")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    with pytest.raises(SystemExit, match="Blacklight|retracted|flagged") as exc:
        cat.build.main(["retractions"])
    assert "10.1000/fly" in str(exc.value).lower()


def test_retractions_hard_fails_on_publicpaper_match_across_pagination(cat, monkeypatch):
    cat.write()
    rw_csv = _retraction_watch_csv()

    def fake_urlopen(request, timeout=60):
        url = request.full_url if hasattr(request, "full_url") else request
        if url == cat.build.RETRACTION_LIST:
            return FakeResponse(rw_csv)
        if url == cat.build.BLACKLIGHT_LIST:
            return FakeResponse("journal,paper_link\n")
        if url.endswith("&page=1"):
            return FakeResponse('<a href="?status=flagged&page=2">Next</a>')
        if url.endswith("&page=2"):
            return FakeResponse('<a href="https://doi.org/10.1000/fly">Flagged paper</a>')
        raise AssertionError(f"Unexpected URL: {url}")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    with pytest.raises(SystemExit, match="PublicPaper|retracted|flagged") as exc:
        cat.build.main(["retractions"])
    assert "10.1000/fly" in str(exc.value).lower()


def test_retractions_caps_publicpaper_pagination_at_50(cat, monkeypatch):
    cat.write()
    rw_csv = _retraction_watch_csv()
    pages_seen = []

    def fake_urlopen(request, timeout=60):
        url = request.full_url if hasattr(request, "full_url") else request
        if url == cat.build.RETRACTION_LIST:
            return FakeResponse(rw_csv)
        if url == cat.build.BLACKLIGHT_LIST:
            return FakeResponse("journal,paper_link\n")
        if url.startswith(cat.build.PUBLICPAPER_FLAGGED):
            page_num = int(url.rsplit("page=", 1)[1])
            pages_seen.append(page_num)
            return FakeResponse(f'<a href="?page={page_num + 1}">Next</a>')
        raise AssertionError(f"Unexpected URL: {url}")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    cat.build.main(["retractions"])
    assert pages_seen == list(range(1, 51))


def test_retractions_warns_without_crashing_on_blacklight_and_publicpaper_network_errors(cat, monkeypatch, capsys):
    cat.write()
    rw_csv = _retraction_watch_csv()

    def fake_urlopen(request, timeout=60):
        url = request.full_url if hasattr(request, "full_url") else request
        if url == cat.build.RETRACTION_LIST:
            return FakeResponse(rw_csv)
        if url == cat.build.BLACKLIGHT_LIST:
            raise urllib.error.URLError("timed out")
        if url.startswith(cat.build.PUBLICPAPER_FLAGGED):
            raise TimeoutError("publicpaper timeout")
        raise AssertionError(f"Unexpected URL: {url}")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    cat.build.main(["retractions"])
    out = capsys.readouterr().out
    assert "Warning" in out or "WARNING" in out
    assert "Blacklight" in out
    assert "PublicPaper" in out


def test_retractions_still_fails_on_retraction_watch_when_other_lists_fail_network(cat, monkeypatch):
    cat.write()
    rw_csv = _retraction_watch_csv(extra_rows=[("How birds fly", "10.1000/fly", "01/02/2026 0:00", "Retraction")])

    def fake_urlopen(request, timeout=60):
        url = request.full_url if hasattr(request, "full_url") else request
        if url == cat.build.RETRACTION_LIST:
            return FakeResponse(rw_csv)
        raise urllib.error.URLError("offline")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    with pytest.raises(SystemExit, match="retracted or in doubt"):
        cat.build.main(["retractions"])
