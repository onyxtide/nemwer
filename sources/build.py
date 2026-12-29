#!/usr/bin/env python3
"""Checks the source catalogue and builds its pages. Needs Python 3.8 or later and no extra packages.

    python3 sources/build.py                rebuild the generated pages
    python3 sources/build.py check          check every record, subject file and paper list
    python3 sources/build.py record <doi>   start a record for a paper from the paper lists
    python3 sources/build.py retractions    look for our papers in the public list of retracted papers

Written by hand:  records/*.yaml, subjects/*.json, papers/*.csv and papers/outside.json
Generated:        subjects/*.md and the table in README.md

Papers come only from the lists in papers/. outside.json names the few records that are an exception.
"""
import csv
import datetime
import io
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDS, SUBJECTS, PAPERS, README = HERE / "records", HERE / "subjects", HERE / "papers", HERE / "README.md"

FIELDS = ["id", "title", "edition", "authors", "et_al", "editors", "institution", "journal", "volume", "issue",
          "pages", "year", "kind", "subjects", "level", "link", "doi", "licence", "licence_note", "licence_page",
          "checked_on", "checked_how", "ai_terms", "use", "person_check", "notes"]
REQUIRED = ["id", "title", "authors", "kind", "subjects", "level", "link", "licence", "licence_page",
            "checked_on", "checked_how", "ai_terms", "use"]
KINDS = {"textbook", "monograph", "course", "lecture-notes", "handbook", "reference", "review", "paper", "preprint",
         "database", "dataset", "image", "video", "exercises"}
LEVELS = ["foundations", "core", "advanced"]
CHECKED_HOW = {"own-site", "publisher-deposit", "index-only"}
AI_TERMS = {"none-seen", "allowed-noncommercial", "not-checked", "unclear", "ask-first", "forbidden"}
USES = ["adapt", "adapt-nc", "ask-first", "cite-only"]
SUBJECT_KEYS = {"id", "title", "group", "covers", "leaves_to", "gaps", "watch_out", "start_here", "work_packages"}
PAPER_COLUMNS = ["title", "first_author", "year", "journal", "doi", "pmc", "licence", "licence_check", "notice", "audit",
                 "kind", "main_subject", "branch", "topic", "tier", "cited_by"]
OUTSIDE = ("stricter_licence", "still_used")  # the two groups in papers/outside.json, see papers/README.md

# Licences whose text can go into CC BY-SA 4.0 lessons, and those that only fit NonCommercial ones.
# CC BY-SA 1.0 is missing on purpose: it has no way to move to a later version.
OPEN = re.compile(r"CC-BY(-[1-4]\.\d(-[A-Z]+)?)?|CC-BY-SA(-(2\.\d|3\.0|4\.0)(-[A-Z]+)?)?|CC0-1\.0|MIT|Apache-2\.0"
                  r"|LicenseRef-public-domain")
NONCOMMERCIAL = re.compile(r"CC-BY-NC(-SA)?(-[1-4]\.\d(-[A-Z]+)?)?")
OTHER = {"GFDL", "LicenseRef-none-shown", "LicenseRef-arXiv-default", "LicenseRef-all-rights-reserved",
         "LicenseRef-unclear", "LicenseRef-own-terms"}
NO_CHANGES = re.compile(r"CC-BY(-NC)?-ND(-[1-4]\.\d(-[A-Z]+)?)?")

LICENCE_NAMES = {"CC0-1.0": "CC0", "MIT": "MIT", "Apache-2.0": "Apache 2.0", "GFDL": "GNU FDL",
                 "LicenseRef-public-domain": "Public domain", "LicenseRef-none-shown": "None shown",
                 "LicenseRef-arXiv-default": "arXiv's default licence",
                 "LicenseRef-all-rights-reserved": "All rights reserved", "LicenseRef-unclear": "Unclear",
                 "LicenseRef-own-terms": "Its own terms"}
# The Retraction Watch list, which Crossref publishes and updates every working day. About 70 MB.
RETRACTION_LIST = "https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv"
# Public fraud and data-integrity lists checked alongside Retraction Watch.
BLACKLIGHT_LIST = "https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv"
PUBLICPAPER_FLAGGED = "https://publicpaper.org/findings?view=papers&author=&category=&status=flagged&kind="
SPRINGER_PREFIXES = ("10.1038/", "10.1007/", "10.1186/", "10.1057/")
AI_WARNINGS = {"unclear": "AI terms unclear.", "ask-first": "Needs permission for AI use.", "forbidden": "No AI use allowed.",
               "allowed-noncommercial": "AI use allowed for non-commercial work."}


def audit_flags(audit):
    """Returns individual audit tags from a paper list's semicolon-separated audit cell."""
    return {part.strip() for part in (audit or "").split(";") if part.strip()}


# Reading ------------------------------------------------------------------------------------------------------

def read_record(path):
    """A record is YAML in which every value is also valid JSON, one field per line."""
    record = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        key, separator, value = line.partition(": ")
        try:
            if not separator or key in record:
                raise ValueError
            record[key] = json.loads(value)
        except ValueError:
            raise ValueError(f"{path.name}, line {number}: write each field once, as `key: value` on one line, "
                             'with text in "double quotes"') from None
    return record


def write_record(record):
    lines = [f"{key}: {json.dumps(record[key], ensure_ascii=False)}" for key in FIELDS
             if record.get(key) not in (None, "", [])]
    (RECORDS / f"{record['id']}.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_all(errors):
    """Returns records, subjects, papers and exceptions, and adds a line to errors for every file that can't be read."""
    records, subjects, papers, outside = {}, {}, {}, {}
    for path in sorted(RECORDS.glob("*.yaml")):
        try:
            records[path.stem] = read_record(path)
        except ValueError as problem:
            errors.append(f"records/{problem}")
    for path in sorted(SUBJECTS.glob("*.json")):
        try:
            subjects[path.stem] = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as problem:
            errors.append(f"subjects/{path.name}: not valid JSON ({problem})")
    for name in subjects:
        path = PAPERS / f"{name}.csv"
        if not path.exists():
            errors.append(f"papers/{name}.csv is missing")
            papers[name] = []
            continue
        with path.open(encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            papers[name] = list(reader)
            if reader.fieldnames != PAPER_COLUMNS:
                errors.append(f"papers/{name}.csv: the columns should be {', '.join(PAPER_COLUMNS)}")
                papers[name] = []
    try:
        outside = json.loads((PAPERS / "outside.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as problem:
        errors.append(f"papers/outside.json: can't be read ({problem})")
    if set(outside) != set(OUTSIDE):
        errors.append(f"papers/outside.json: it needs the lists {' and '.join(OUTSIDE)}")
        outside = {group: [] for group in OUTSIDE}
    return records, subjects, papers, outside


def is_paper(record):
    """Articles and preprints. Books, courses and reports don't count, and neither do lecture notes on arXiv."""
    return ("journal" in record or record["kind"] in ("paper", "preprint")
            or record["kind"] == "review" and "arxiv.org/" in record["link"])


def by_doi(papers):
    """The line of every listed paper, by its DOI."""
    return {row["doi"].lower(): row for rows in papers.values() for row in rows}


# Checking -----------------------------------------------------------------------------------------------------

def check_record(name, record, subjects):
    """Yields one message per problem."""
    missing = [key for key in REQUIRED if key not in record]
    if missing:
        yield f"missing: {', '.join(missing)}"
        return
    unknown = [key for key in record if key not in FIELDS]
    if unknown:
        yield f"unknown fields: {', '.join(unknown)}"
    if record["id"] != name:
        yield f"the id is \"{record['id']}\", but it has to match the file name"
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        yield "the file name may only hold lower-case letters, digits and single hyphens"
    for key in ("title", "link", "licence", "licence_page"):
        if not isinstance(record[key], str) or not record[key].strip():
            yield f"{key} has to be text"
            return
    for key in ("authors", "subjects"):
        if not isinstance(record[key], list) or not record[key] or not all(isinstance(x, str) for x in record[key]):
            yield f"{key} has to be a list of texts"
            return
    for key in ("et_al", "editors", "person_check"):
        if key in record and record[key] is not True:
            yield f"{key} is either true or left out"
    for key, allowed in (("kind", KINDS), ("level", LEVELS), ("checked_how", CHECKED_HOW), ("ai_terms", AI_TERMS),
                         ("use", USES)):
        if record[key] not in allowed:
            yield f"{key} is \"{record[key]}\", but it has to be one of: {', '.join(sorted(allowed))}"
    for subject in record["subjects"]:
        if subject not in subjects:
            yield f"unknown subject \"{subject}\""
    for key in ("link", "licence_page"):
        if not re.match(r"https?://\S+$", record[key]):
            yield f"{key} has to be a web address"
    try:
        if datetime.date.fromisoformat(record["checked_on"]) > datetime.date.today() + datetime.timedelta(days=1):
            yield "checked_on is in the future"
    except (TypeError, ValueError):
        yield "checked_on has to be a date such as 2026-12-22"
    if "year" in record and not (isinstance(record["year"], int) and 1600 <= record["year"] <= 2100):
        yield "year has to be a number such as 2026"

    licence, use = record["licence"], record["use"]
    is_open, is_nc = OPEN.fullmatch(licence), NONCOMMERCIAL.fullmatch(licence)
    if not (is_open or is_nc or licence in OTHER or NO_CHANGES.fullmatch(licence)):
        yield f"unknown licence \"{licence}\""
    elif use == "adapt" and not (is_open or licence == "LicenseRef-own-terms"):
        yield f"{licence} does not fit CC BY-SA lessons, so use can't be \"adapt\""
    elif use == "adapt-nc" and not (is_nc or licence == "LicenseRef-own-terms"):
        yield f"use is \"adapt-nc\", but {licence} is not a NonCommercial licence"
    elif use == "cite-only" and (is_open or is_nc):
        yield f"{licence} allows adaptation, so \"cite-only\" is too strict; use \"ask-first\" if something is unclear"
    if licence in ("LicenseRef-own-terms", "LicenseRef-unclear") and not record.get("licence_note"):
        yield "say in licence_note what the terms allow"


def same_licence(listed, recorded):
    """The lists don't always know the version of a licence. Then the record can add it."""
    return recorded == listed or listed == "CC-BY" and re.fullmatch(r"CC-BY-\d\.\d(-[A-Z]+)?", recorded) is not None


def check_lists(records, papers, outside):
    """Papers come only from the lists. Yields one message per record that breaks this rule."""
    listed = by_doi(papers)
    exceptions = dict.fromkeys(name for group in OUTSIDE for name in outside[group])
    for name, record in records.items():
        if any(key not in record for key in REQUIRED):
            continue  # check_record says what is missing
        row = listed.get(record.get("doi", "").lower())
        if row and name in exceptions:
            yield f"papers/outside.json: \"{name}\" is in the paper lists, so take it out of this file"
        elif row and not same_licence(row["licence"], record["licence"]):
            yield f"records/{name}.yaml: the licence is {record['licence']}, but the paper lists say {row['licence']}"
        elif not row and name not in exceptions and is_paper(record):
            yield (f"records/{name}.yaml: this paper isn't in the paper lists, and papers come only from them. "
                   "See sources/papers/README.md")
    for name in exceptions:
        if name not in records:
            yield f"papers/outside.json: there is no record \"{name}\""


def check(records, subjects, papers, outside):
    errors = []
    for name, record in records.items():
        errors += [f"records/{name}.yaml: {problem}" for problem in check_record(name, record, subjects)]
    for key in ("doi", "link"):
        seen = {}
        for name, record in records.items():
            value = str(record.get(key, "")).lower().rstrip("/")
            if value and value in seen:
                errors.append(f"records/{name}.yaml: same {key} as {seen[value]}")
            seen.setdefault(value, name)
    errors += check_lists(records, papers, outside)

    for name, subject in subjects.items():
        where = f"subjects/{name}.json"
        if set(subject) != SUBJECT_KEYS or subject["id"] != name:
            errors.append(f"{where}: the keys should be {', '.join(sorted(SUBJECT_KEYS))}, and the id the file name")
            continue
        for item in subject["leaves_to"]:
            if item["subject"] not in subjects:
                errors.append(f"{where}: unknown subject \"{item['subject']}\"")
        packages = [source for package in subject["work_packages"] for source in package["sources"]]
        for source in dict.fromkeys(subject["start_here"] + packages):
            if source not in records:
                errors.append(f"{where}: there is no record \"{source}\"")
            elif records[source].get("use") != "adapt":
                errors.append(f"{where}: \"{source}\" can't go into CC BY-SA lessons, so it can't be listed there")
            elif source in outside["still_used"]:
                errors.append(f"{where}: \"{source}\" isn't in the paper lists, so nothing new may start from it")

    listed, places = by_doi(papers), {}
    for name, rows in papers.items():
        for row in rows:
            places.setdefault(row["doi"].lower(), set()).add(name)
    for name, rows in papers.items():
        for number, row in enumerate(rows, 2):
            where = f"papers/{name}.csv, line {number}"
            if "journal on a watch list" in audit_flags(row["audit"]):
                errors.append(f"{where}: journal on a watch list (excluded from the paper lists)")
            if not row["doi"] or not OPEN.fullmatch(row["licence"] or ""):
                errors.append(f"{where}: every paper needs a DOI and an open licence")
            elif row["main_subject"] not in places[row["doi"].lower()]:
                errors.append(f"{where}: the paper is missing from the list of its main subject, {row['main_subject']}")
            elif row != listed[row["doi"].lower()]:
                errors.append(f"{where}: another list says something else about https://doi.org/{row['doi']}")
    return errors


# Writing pages ------------------------------------------------------------------------------------------------

def cell(text):
    return " ".join(str(text).split()).replace("|", "\\|")


def licence_name(licence):
    if licence in LICENCE_NAMES:
        return LICENCE_NAMES[licence]
    parts = licence.split("-")
    kinds = [part for part in parts[1:] if part in ("BY", "NC", "SA", "ND")]
    return " ".join(["CC", "-".join(kinds)] + parts[1 + len(kinds):])


def author_names(record):
    names = record["authors"]
    if record.get("et_al") or len(names) > 3:
        text = f"{names[0]} and others"
    else:
        text = ", ".join(names[:-1]) + (" and " if len(names) > 1 else "") + names[-1]
    return f"edited by {text}" if record.get("editors") else text


def notes(record):
    warnings = []
    if record["ai_terms"] in AI_WARNINGS:
        warnings.append(f"**{AI_WARNINGS[record['ai_terms']]}**")
    if record["checked_how"] == "index-only":
        warnings.append("**Licence read in a library only.**")
    text = " ".join(warnings + [record.get("notes", "")]).strip()
    return cell(text.replace('"Older OpenStax copies" in sources/README.md',
                             "[Older OpenStax copies](../README.md#older-openstax-copies)"))


def source_table(records):
    lines = ["| Source | Licence | Notes |", "| --- | --- | --- |"]
    for record in records:
        details = ", ".join(str(part) for part in (author_names(record), record.get("edition"), record.get("year"))
                            if part)
        if is_paper(record) and record.get("journal"):
            details += f", *{record['journal']}*"
        lines.append(f"| [{cell(record['title'])}]({record['link']})<br>{cell(details)}<br>"
                     f"[`{record['id']}`](../records/{record['id']}.yaml) "
                     f"| [{licence_name(record['licence'])}]({record['licence_page']}) | {notes(record)} |")
    return lines


def subject_page(subject, subjects, records, papers, outside):
    name = subject["id"]
    mine = [record for record in records.values() if name in record["subjects"]]
    mine.sort(key=lambda r: (LEVELS.index(r["level"]), r["subjects"][0] != name, r["title"].lower()))
    leaving = [record for record in mine if record["id"] in outside["still_used"]]
    mine = [record for record in mine if record not in leaving]
    books = {use: [r for r in mine if r["use"] == use and not is_paper(r)] for use in USES}
    chosen = [r for r in mine if is_paper(r) and r["use"] == "adapt"]
    for use in USES[1:]:  # papers that aren't open follow the books with the same limits
        books[use] += [r for r in mine if is_paper(r) and r["use"] == use]
    rows = papers[name]
    explainers = sum(row["kind"].startswith("explainer") for row in rows)
    branches = Counter(row["branch"] for row in rows if row["branch"]).most_common(12)

    page = [f"<!-- Built by sources/build.py from {name}.json, the records and the paper list. Change those instead. -->",
            f"# {subject['title']}", "", subject["covers"], "",
            "| Books, courses and databases for CC BY-SA lessons | For NonCommercial lessons only | Ask first | Link only "
            "| Papers |", "| --- | --- | --- | --- | --- |",
            f"| {len(books['adapt'])} | {len(books['adapt-nc'])} | {len(books['ask-first'])} "
            f"| {len(books['cite-only'])} | {len(rows):,} |", "",
            "**Taught in other subjects:** " + "; ".join(
                f"{item['topic'][0].lower() if item['topic'][1:2].islower() else item['topic'][0]}{item['topic'][1:]} "
                f"([{subjects[item['subject']]['title']}]({item['subject']}.md))" for item in subject["leaves_to"]) + ".",
            "", "## Gaps and cautions", ""]
    page += [f"- {text}" for text in subject["watch_out"]]
    page += ["", "## Start here", ""] + source_table([records[source] for source in subject["start_here"]])
    page += ["", "## Work packages", "",
             "A suggested way to split the subject, so that several agents can work at the same time. Each one names the "
             "sources to begin with. The curriculum stage may change it.", "", "| | Package | Begin with |",
             "| --- | --- | --- |"]
    for number, package in enumerate(subject["work_packages"], 1):
        sources = ", ".join(f"[{cell(records[source]['title'])}](../records/{source}.yaml)"
                            for source in package["sources"])
        page.append(f"| {number} | {cell(package['title'])} | {sources}. {cell(package.get('note', ''))}".rstrip() + " |")
    page += ["", "## Everything for CC BY-SA lessons", ""]
    for level in LEVELS:
        found = [record for record in books["adapt"] if record["level"] == level]
        if found:
            page += [f"### {level.capitalize()}", ""] + source_table(found) + [""]
    for title, text, found in (
            ("For NonCommercial lessons only", "A lesson that adapts one of these has to be CC BY-NC-SA 4.0, and can't "
             "also adapt a CC BY-SA source.", books["adapt-nc"]),
            ("Ask first", "Don't adapt these until the owner has said yes or the licence is clear.", books["ask-first"]),
            ("Link only", "State the facts in our own words and cite them. Reuse no text or pictures.",
             books["cite-only"])):
        if found:
            page += [f"## {title}", "", text, ""] + source_table(found) + [""]
    page += ["## Papers to begin with", "",
             "Chosen by title, journal and number of citations. Nobody has read them in full yet, so read a paper before "
             "you build on it.", ""] + source_table(chosen)
    page += ["", "## More papers", "",
             f"[`papers/{name}.csv`](../papers/{name}.csv) lists {len(rows):,} papers, all with a confirmed open licence"
             + (f". {explainers} of them are short explainers written for young readers (`kind` starts with \"explainer\"), "
                "which are good for analogies and first lessons." if explainers else ".")
             + " [How the lists were made](../papers/README.md).", "",
             "Largest branches: " + ", ".join(f"{branch} ({count})" for branch, count in branches) + ".", ""]
    if leaving:
        page += ["## Not for anything new", "",
                 "These papers aren't in the paper lists, and papers come only from those. A map or a lesson still names "
                 "each of them, so its record stays until something else has taken its place. "
                 "[More about them](../papers/README.md#papers-outside-the-lists).", ""] + source_table(leaving) + [""]
    return "\n".join(page)


def readme_table(subjects, records, papers, outside):
    """The part of README.md between the two markers."""
    everything = {row["doi"] for rows in papers.values() for row in rows}
    lines = [f"{len(records)} records and {len(everything):,} papers, in {len(subjects)} subjects.", "",
             "| Subject | Open | NC only | Papers | Start with | Thin on |", "| --- | --- | --- | --- | --- | --- |"]
    groups = {}
    for subject in subjects.values():
        groups.setdefault(subject["group"], []).append(subject)
    for group in ("Maths and physics", "Computing", "Earth and space", "Chemistry", "Life sciences", "Medicine",
                  "Applied sciences"):
        lines.append(f"| **{group}** | | | | | |")
        for subject in groups.pop(group, []):
            count = Counter(r["use"] for r in records.values()
                            if subject["id"] in r["subjects"] and r["id"] not in outside["still_used"]
                            and (r["use"] == "adapt-nc" or not is_paper(r)))
            first = ", ".join(f"[{cell(records[source]['title'])}]({records[source]['link']})"
                              for source in subject["start_here"][:2])
            lines.append(f"| [{subject['title']}](subjects/{subject['id']}.md) | {count['adapt']} | {count['adapt-nc']} "
                         f"| {len(papers[subject['id']]):,} | {first} | {cell(subject['gaps'])} |")
    if groups:
        raise SystemExit(f"Unknown group: {', '.join(groups)}")
    return "\n".join(lines)


def pages(records, subjects, papers, outside):
    """Returns {path: text} for everything that is generated."""
    order = sorted(subjects)
    result = {SUBJECTS / f"{name}.md": subject_page(subjects[name], subjects, records, papers, outside) for name in order}
    text = README.read_text(encoding="utf-8")
    start, end = "<!-- built by build.py: start -->", "<!-- built by build.py: end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise SystemExit(f"README.md has to hold each marker once: {start} and {end}")
    before, rest = text.split(start)
    after = rest.split(end)[1]
    result[README] = f"{before}{start}\n{readme_table(subjects, records, papers, outside)}\n{end}{after}"
    return result


# Starting a record ----------------------------------------------------------------------------------------------

def crossref(doi):
    """The publisher's own data about a paper, or None if api.crossref.org can't be reached from here."""
    request = urllib.request.Request(f"https://api.crossref.org/works/{doi}", headers={"User-Agent": "nemwer-sources"})
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            return json.load(answer)["message"]
    except (urllib.error.URLError, OSError, ValueError, KeyError):
        return None


def make_id(author, title):
    plain = unicodedata.normalize("NFKD", f"{author.split()[-1]} {title}").encode("ascii", "ignore").decode().lower()
    words = [word for word in re.findall(r"[a-z0-9]+", plain)
             if word not in {"a", "an", "and", "the", "of", "in", "on", "to", "for", "from", "with", "at", "by", "as", "is"}]
    return "-".join(words[:5])


def listed_authors(names):
    """The authors in a line of the lists, such as "Ada Wing and others (editors)", and what a record adds to them."""
    without = re.sub(r" \(editors?\)$", "", names)
    more = {"editors": without != names or None, "et_al": without.endswith(" and others") or None}
    authors = re.sub(r" and others$", "", without).split(" and ")
    return [" ".join(reversed(author.split(", "))) for author in authors], more


def new_record(doi, records, papers):
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi.strip()).lower()
    for record in records.values():
        if record.get("doi", "").lower() == doi:
            raise SystemExit(f"There is a record already: records/{record['id']}.yaml")
    row = by_doi(papers).get(doi)
    if not row:
        raise SystemExit("This paper isn't in the paper lists, and papers come only from them. Choose one that is, or a "
                         "book or course. See sources/papers/README.md.")
    flags = audit_flags(row["audit"])
    if "journal on a watch list" in flags:
        raise SystemExit(f"Refused: {doi} ({row['journal']}) is marked \"journal on a watch list\". "
                         "Choose a paper from a reliable journal instead.")
    lists = [name for name, rows in papers.items() if row in rows]
    data = crossref(doi) or {}
    authors, more = listed_authors(row["first_author"])
    named = [" ".join(filter(None, (a.get("given"), a.get("family")))) or a.get("name", "")
             for a in data.get("author", [])]
    if named:
        authors, more = named[:10], {"et_al": len(named) > 10 or None}
    date = (data.get("published-print") or data.get("published") or {}).get("date-parts", [[None]])[0][0]
    kind = {"explainer for young readers": "review", "tutorial": "review", "research paper": "paper", "comment": "paper",
            "book": "monograph"}.get(row["kind"], row["kind"].replace(" ", "-"))
    arxiv = doi.startswith("10.48550/arxiv.")
    is_springer = doi.startswith(SPRINGER_PREFIXES)
    if is_springer and row["pmc"]:
        link = f"https://pmc.ncbi.nlm.nih.gov/articles/{row['pmc']}/"
    elif arxiv:
        link = doi.replace("10.48550/arxiv.", "https://arxiv.org/abs/")
    else:
        link = f"https://doi.org/{doi}"
    record = {
        "id": make_id(authors[0], row["title"]), "title": row["title"], "authors": authors, **more,
        "journal": None if row["kind"] in ("book", "preprint") else row["journal"], "volume": data.get("volume"),
        "issue": data.get("issue"), "pages": data.get("page"), "year": date or int(row["year"]), "kind": kind,
        "subjects": sorted(lists, key=lambda name: name != row["main_subject"]),
        "level": "foundations" if row["kind"].startswith("explainer") else "advanced",
        "link": link,
        "doi": doi, "licence": row["licence"], "ai_terms": "not-checked", "use": "adapt",
        "checked_on": datetime.date.today().isoformat()}
    if row["licence_check"].startswith("publisher deposit"):
        record.update(licence_page=f"https://api.crossref.org/works/{doi}", checked_how="publisher-deposit")
    elif row["licence_check"] == "full text at PMC" and row["pmc"]:
        record.update(licence_page=f"https://pmc.ncbi.nlm.nih.gov/articles/{row['pmc']}", checked_how="own-site")
    else:
        record.update(licence_page=record["link"], checked_how="own-site")
    if row["notice"]:
        record["notes"] = "A correction has been published. Read it on the article's page."
    if record["id"] in records:
        record["id"] += f"-{record['year']}"
    write_record(record)
    print(f"Wrote records/{record['id']}.yaml. Before you use it:")
    if not data:
        print("- api.crossref.org can't be reached from here, so add the other authors, the volume and the pages by hand")
    if is_springer and not row["pmc"]:
        print("- WARNING: Springer Nature is offline until Jan 3, 2027, and this paper has no PMC copy. "
              "Pick a non-Springer or PMC-backed source if you can.")
    print("- open the article, and check that its page shows the same licence and no retraction")
    if "not peer reviewed" in flags:
        print("- WARNING: not peer reviewed (preprint). Use for settled background only; "
              "never cite for new empirical claims.")
    other_flags = sorted(flags - {"not peer reviewed"})
    if other_flags:
        print(f"- mind what the audit of the lists says about it: {'; '.join(other_flags)}")
    print("- see what the page says about AI, and set ai_terms")
    print("- set the level, and add a note that says what the paper is good for")


# Retractions ----------------------------------------------------------------------------------------------------

def retractions(records, papers):
    """Checks our DOIs against Retraction Watch, Blacklight and PublicPaper. Ends with an error if any match."""
    ours = {}
    for record in records.values():
        if record.get("doi"):
            ours.setdefault(record["doi"].lower(), []).append(f"records/{record['id']}.yaml")
    for name, rows in papers.items():
        for row in rows:
            ours.setdefault(row["doi"].lower(), []).append(f"papers/{name}.csv")

    csv.field_size_limit(10 ** 7)
    request = urllib.request.Request(RETRACTION_LIST, headers={"User-Agent": "nemwer-sources"})
    total, found = 0, []
    with urllib.request.urlopen(request, timeout=60) as answer:
        for row in csv.DictReader(io.TextIOWrapper(answer, encoding="utf-8", errors="replace", newline="")):
            total += 1
            doi = (row["OriginalPaperDOI"] or "").strip().lower()
            if doi in ours:
                date = datetime.datetime.strptime(row["RetractionDate"].split(" ")[0], "%m/%d/%Y").date()
                found.append((doi, date, row["RetractionNature"], row["Title"]))
    if total < 50_000:
        raise SystemExit(f"The list held only {total:,} lines, so it did not arrive whole. Try again.")
    print(f"Compared {len(ours):,} DOIs with {total:,} notices.")
    for doi, date, nature, title in sorted(found):
        print(f"- {date} {nature}: {title} (https://doi.org/{doi}), in {', '.join(ours[doi])}")
    serious = {doi for doi, _, nature, _ in found if nature in ("Retraction", "Expression of concern")}

    bl_found, bl_error = [], None
    try:
        bl_request = urllib.request.Request(BLACKLIGHT_LIST, headers={"User-Agent": "nemwer-sources"})
        with urllib.request.urlopen(bl_request, timeout=60) as answer:
            bl_text = answer.read().decode("utf-8", errors="replace")
        # Stop at CSV delimiters and quotes because paper_link is followed directly by a comma.
        bl_dois = {match.rstrip(".,;)").lower() for match in re.findall(r"10\.\d{4,9}/[^\s,\"'<>]+", bl_text)}
        bl_found = sorted(doi for doi in bl_dois if doi in ours)
        print(f"Compared {len(ours):,} DOIs with {len(bl_dois):,} DOIs from Blacklight.")
        for doi in bl_found:
            print(f"- Blacklight (seeded RNG data): https://doi.org/{doi}, in {', '.join(ours[doi])}")
    except (urllib.error.URLError, OSError, ValueError) as problem:
        bl_error = problem
        print(f"WARNING: Could not check Blacklight ({problem}).")

    pp_dois, pp_pages, pp_error = set(), 0, None
    for page_num in range(1, 51):
        pp_url = f"{PUBLICPAPER_FLAGGED}&page={page_num}"
        pp_request = urllib.request.Request(pp_url, headers={"User-Agent": "nemwer-sources"})
        try:
            with urllib.request.urlopen(pp_request, timeout=60) as answer:
                html = answer.read().decode("utf-8", errors="replace")
        except (urllib.error.URLError, OSError, ValueError) as problem:
            pp_error = problem
            break
        pp_pages += 1
        for match in re.findall(r"doi\.org/(10\.\d{4,9}/[^\s\"'<>)]+)", html, re.IGNORECASE):
            pp_dois.add(match.rstrip(".,;)").lower())
        if f"page={page_num + 1}" not in html:
            break
    if pp_error is not None:
        print(f"WARNING: Could not check PublicPaper ({pp_error}).")
    pp_found = []
    if pp_pages:
        pp_found = sorted(doi for doi in pp_dois if doi in ours)
        print(f"Compared {len(ours):,} DOIs with {len(pp_dois):,} DOIs across {pp_pages} PublicPaper page(s).")
        for doi in pp_found:
            print(f"- PublicPaper (flagged): https://doi.org/{doi}, in {', '.join(ours[doi])}")

    problems = []
    if serious:
        problems.append(f"Papers to take out, because they are retracted or in doubt: {len(serious)}")
    if bl_found:
        problems.append(f"Papers flagged in Blacklight (seeded RNG data): {', '.join(bl_found)}")
    if pp_found:
        problems.append(f"Papers flagged in PublicPaper: {', '.join(pp_found)}")
    if problems:
        raise SystemExit("\n".join(problems))
    if bl_error is None and pp_error is None:
        print("None of our papers is retracted or in doubt.")
    else:
        print("No matches in the lists that could be reached (see warnings above).")


# Commands -----------------------------------------------------------------------------------------------------

def main(arguments):
    command = arguments[0] if arguments else "build"
    if command not in ("build", "check", "record", "retractions") or len(arguments) > (2 if command == "record" else 1):
        raise SystemExit(__doc__)
    errors = []
    records, subjects, papers, outside = read_all(errors)
    if command == "record":
        if len(arguments) != 2:
            raise SystemExit("Give the DOI of the paper: python3 sources/build.py record <doi>")
        return new_record(arguments[1], records, papers)
    if command == "retractions":
        return retractions(records, papers)
    errors += check(records, subjects, papers, outside)
    if errors:
        print("\n".join(errors))
        raise SystemExit(f"\n{len(errors)} problem{'s' if len(errors) > 1 else ''} to fix.")
    built = pages(records, subjects, papers, outside)
    old = [path for path, text in built.items() if not path.exists() or path.read_text(encoding="utf-8") != text]
    if command == "check":
        print(f"All good: {len(records)} records, {len(subjects)} subjects, "
              f"{sum(map(len, papers.values())):,} lines in the paper lists.")
        if old:
            print(f"Pages older than the data: {len(old)}. Run python3 sources/build.py after merging to rebuild them.")
        return
    for path in old:
        path.write_text(built[path], encoding="utf-8")
    print(f"{len(old)} pages rebuilt, {len(built) - len(old)} already up to date.")


if __name__ == "__main__":
    main(sys.argv[1:])
