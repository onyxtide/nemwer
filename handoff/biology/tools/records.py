"""Writes the source records of the biology animal stories from saved Crossref data and hand-checked details."""
import html, json, re, sys, unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SAVED = Path(sys.argv[1])
DAY = "2026-12-23"
FIELDS = ["id", "title", "edition", "authors", "et_al", "editors", "institution", "journal", "volume", "issue",
          "pages", "year", "kind", "subjects", "level", "link", "doi", "licence", "licence_note", "licence_page",
          "checked_on", "checked_how", "ai_terms", "use", "notes"]
STOP = {"a", "an", "and", "the", "of", "in", "on", "to", "for", "from", "with", "at", "by", "as", "is"}


def make_id(author, title):
    plain = unicodedata.normalize("NFKD", f"{author.split()[-1]} {title}").encode("ascii", "ignore").decode().lower()
    return "-".join([w for w in re.findall(r"[a-z0-9]+", plain) if w not in STOP][:5])


def clean(text):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).replace(" ,", ",").replace("( ", "(").replace(" )", ")").strip()


OPEN = {"licence": "CC-BY-4.0", "use": "adapt"}
NONE = {"licence": "LicenseRef-none-shown", "use": "cite-only"}
# doi: level, kind, licence details, notes
PAPERS = {
    "10.1016/j.cryobiol.2015.12.003": ("core", "paper", OPEN, "Tardigrades and an egg from moss that had been frozen for 30.5 years."),
    "10.1523/eneuro.0415-24.2024": ("core", "paper", {"licence": "CC-BY-NC-SA-4.0", "use": "adapt-nc", "licence_note": "the publisher registered CC BY-NC-SA 4.0, while the copy at PubMed Central says CC BY 4.0; the stricter one counts here"}, "On confirmation bias. Retells the test of 1964 in which students were told that their rats were bright or dull."),
    "10.1098/rsbl.2011.1136": ("core", "paper", OPEN, "Majerus's last test with 4,864 peppered moths."),
    "10.1080/00033790.2016.1230783": ("core", "paper", {"title": "The platypus in Edinburgh: Robert Jameson, Robert Knox and the place of the Ornithorhynchus in nature, 1821–24", **OPEN}, None),
    "10.3390/biom12040596": ("core", "review", OPEN, "Section 4 tells how Pasteur came to accept that a germ made silkworms ill."),
    "10.1093/conphys/cov057": ("core", "review", {**OPEN, "licence_page": "https://pmc.ncbi.nlm.nih.gov/articles/PMC4922248/", "checked_how": "own-site", "licence_note": "stated in the article itself; the publisher registered no licence"}, "DDT, thin eggshells and the return of birds of prey."),
    "10.1098/rspb.2013.3006": ("advanced", "paper", {**NONE, "licence_note": "the publisher registers only its rules for text mining, no open licence"}, "The idea that sloths eat the algae in their fur is the hypothesis of this one study."),
    "10.1038/4441021a": ("advanced", "paper", {**NONE, "licence_note": "the publisher registers only a text-mining licence, no open one"}, None),
    "10.14814/phy2.12151": ("advanced", "paper", {"licence": "CC-BY-3.0", "use": "adapt"}, None),
    "10.1038/ncomms14363": ("advanced", "paper", OPEN, None),
    "10.1073/pnas.96.18.10261": ("advanced", "paper", {**NONE, "licence_note": "no licence registered; free to read at PubMed Central, PMC17876"}, None),
    "10.3390/microorganisms10101946": ("advanced", "review", OPEN, None),
    "10.1038/s41598-017-16171-1": ("advanced", "paper", OPEN, None),
    "10.1093/molbev/msae197": ("advanced", "paper", {"licence": "CC-BY-NC-4.0", "use": "adapt-nc", "authors0": "Caio A Leal-Dutra"}, None),
    "10.1038/srep24053": ("advanced", "paper", OPEN, None),
    "10.7554/elife.19568": ("advanced", "paper", OPEN, "Footprints of early hominins, and of the animals around them, in volcanic ash."),
    "10.1098/rsos.241066": ("advanced", "paper", OPEN, "Section 4.2 uses 91 years of lynx and hare pelts of the Hudson Bay Company."),
    "10.7717/peerj.1180": ("advanced", "paper", {**OPEN, "licence_page": "https://pmc.ncbi.nlm.nih.gov/articles/PMC4558083/", "checked_how": "own-site", "licence_note": "stated in the article itself; the publisher registered no licence"}, "One view of why hares and other mammals have cycles. Others see it differently."),
    "10.3390/insects16050538": ("advanced", "paper", OPEN, "The introduction tells why Australia brought in dung beetles."),
    "10.1007/s10739-022-09681-w": ("advanced", "paper", OPEN, "History of the organiser experiment of Spemann and Mangold."),
    "10.1098/rspb.2012.2573": ("advanced", "paper", {**NONE, "licence_note": "the publisher registers only its rules for text mining, no open licence"}, None),
    "10.1242/jeb.199.12.2579": ("advanced", "paper", {"licence": "LicenseRef-own-terms", "use": "cite-only", "licence_note": "the publisher's user licence 1.1, not an open licence"}, None),
    "10.1007/s00285-025-02269-y": ("advanced", "paper", OPEN, "The introduction retells the spread of the muskrat in Europe after 1905."),
    "10.1371/journal.pone.0184052": ("advanced", "paper", OPEN, None),
    "10.1038/17746": ("advanced", "paper", {**NONE, "licence_note": "the publisher registers only a text-mining licence, no open one"}, None),
    "10.1016/j.cell.2016.09.028": ("advanced", "paper", {"licence": "LicenseRef-own-terms", "use": "cite-only", "licence_note": "Elsevier's user licence 1.0: free to read, not an open licence"}, None),
    "10.7554/elife.57468": ("advanced", "paper", OPEN, None),
    "10.1128/mbio.02243-19": ("advanced", "paper", OPEN, None),
    "10.1016/j.xgen.2021.100002": ("advanced", "paper", OPEN, None),
    "10.1038/nature04539": ("advanced", "paper", {**NONE, "licence_note": "the publisher registers only a text-mining licence, no open one"}, None),
    "10.1111/j.1469-7998.1993.tb02665.x": ("advanced", "paper", {"licence": "LicenseRef-all-rights-reserved", "use": "cite-only", "licence_note": "Wiley's general terms and conditions"}, None),
    "10.3390/ijms252312879": ("advanced", "paper", OPEN, None),
    "10.1126/science.25.649.912": ("advanced", "paper", {"licence": "LicenseRef-public-domain", "use": "adapt", "licence_note": "published in 1907 in the United States", "licence_page": "https://archive.org/details/jstor-1631997", "checked_how": "own-site"}, "Free to read at archive.org, item jstor-1631997."),
    "10.1038/s42003-020-01569-x": ("advanced", "paper", OPEN, None),
    "10.1038/s41586-023-05936-6": ("advanced", "paper", OPEN, "Speaks for comb jellies as the first branch. Other data favour sponges, so call it open."),
    "10.1073/pnas.1316721110": ("advanced", "paper", {**NONE, "licence_note": "no licence registered; free to read at PubMed Central, PMC3808621"}, None),
    "10.1073/pnas.1421386112": ("advanced", "paper", {"licence": "LicenseRef-own-terms", "use": "cite-only", "licence_note": "the journal's user licence, not an open licence"}, None),
}
OTHERS = [
    {"title": "Life and Letters of Charles Darwin, Volume 2", "authors": ["Charles Darwin"], "year": 1887, "kind": "monograph", "level": "core",
     "link": "https://www.gutenberg.org/ebooks/2088", "licence": "LicenseRef-public-domain", "use": "adapt",
     "notes": "Letters, edited by Darwin's son Francis. The letter of 3 April 1860 to Asa Gray is about the peacock's tail."},
    {"title": "Hallucigenia sparsa", "institution": "Royal Ontario Museum", "authors": ["Royal Ontario Museum"], "kind": "reference", "level": "core",
     "id": "rom-hallucigenia-sparsa", "link": "https://burgess-shale.rom.on.ca/fossils/hallucigenia-sparsa/", "licence": "LicenseRef-all-rights-reserved", "use": "cite-only",
     "notes": "Page of the Burgess Shale site, with a history of the research on this fossil."},
    {"title": "A History of Human Land Use on St. Matthew Island, Alaska", "authors": ["Dennis Griffin"], "journal": "Alaska Journal of Anthropology", "volume": "2",
     "issue": "1-2", "pages": "84-99", "year": 2004, "kind": "paper", "level": "core",
     "link": "https://www.alaskaanthropology.org/wp-content/uploads/2017/08/Vol_2_1-2-Article-6-Griffin.pdf", "licence": "LicenseRef-none-shown", "use": "cite-only",
     "notes": "The section on fauna tells what became of the 29 reindeer of 1944."},
    {"title": "One burrow at a time: saving the gopher tortoise", "institution": "US Forest Service", "authors": ["US Forest Service"], "kind": "reference", "level": "foundations",
     "id": "usfs-gopher-tortoise-burrow", "link": "https://www.fs.usda.gov/about-agency/features/one-burrow-time-saving-gopher-tortoise", "licence": "LicenseRef-none-shown", "use": "cite-only",
     "licence_note": "the page shows no licence; its photo comes from somebody else"},
    {"title": "The Life of Elie Metchnikoff, 1845-1916", "authors": ["Olga Metchnikoff"], "year": 1921, "kind": "monograph", "level": "core",
     "id": "metchnikoff-life-elie", "link": "https://www.gutenberg.org/ebooks/44194", "licence": "LicenseRef-public-domain", "use": "adapt",
     "notes": "Chapter XVIII has his own account of the rose thorns in starfish larvae."},
    {"title": "An Inquiry into the Causes and Effects of the Variolae Vaccinae", "authors": ["Edward Jenner"], "year": 1798, "kind": "monograph", "level": "core",
     "link": "https://www.gutenberg.org/ebooks/29414", "licence": "LicenseRef-public-domain", "use": "adapt",
     "notes": "Historic text on cowpox. Its methods are of its time; tell the history only."},
    {"title": "Bumpus on 'The Elimination of the Unfit'", "authors": ["J. A. Allen"], "journal": "The Auk", "volume": "17", "issue": "1", "pages": "87", "year": 1900, "kind": "review", "level": "core",
     "id": "allen-bumpus-elimination-unfit", "link": "https://archive.org/details/jstor-4069105", "licence": "LicenseRef-public-domain", "use": "adapt",
     "notes": "Short review, signed J. A. A., of the study of 136 sparrows after the storm of 1 February 1898."},
    {"title": "The Malay Archipelago, Volume 1", "authors": ["Alfred Russel Wallace"], "year": 1869, "kind": "monograph", "level": "core",
     "link": "https://www.gutenberg.org/ebooks/2530", "licence": "LicenseRef-public-domain", "use": "adapt",
     "notes": "Chapters I and X are about the animals of Bali and Lombok."},
    {"title": "Experiments on the Generation of Insects", "authors": ["Francesco Redi"], "year": 1909, "kind": "monograph", "level": "core",
     "link": "https://archive.org/details/experimentsongen00redi", "licence": "LicenseRef-public-domain", "use": "adapt",
     "notes": "English translation by Mab Bigelow of the Italian edition of 1688; first published in 1668."},
]


def write(record):
    record = {"subjects": ["biology"], "checked_on": DAY, "checked_how": "own-site", "ai_terms": "not-checked", **record}
    record.setdefault("licence_page", record["link"])
    record.setdefault("id", make_id(record["authors"][0], record["title"]))
    lines = [f"{key}: {json.dumps(record[key], ensure_ascii=False)}" for key in FIELDS if record.get(key) not in (None, "", [])]
    path = REPO / "sources/records" / f"{record['id']}.yaml"
    if path.exists() and '["biology"]' not in path.read_text():
        raise SystemExit(f"{path} belongs to somebody else")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return record["id"]


ids = {}
for doi, (level, kind, extra, notes) in PAPERS.items():
    saved = json.loads((SAVED / (doi.replace("/", "_") + ".json")).read_text())
    m = saved.get("message", saved)
    names = [clean(f"{a.get('given', '')} {a.get('family', a.get('name', ''))}") for a in m["author"]]
    extra = dict(extra)
    if "authors0" in extra:
        names[0] = extra.pop("authors0")
    date = m.get("published-print") or m.get("published-online") or m.get("issued")
    year = date["date-parts"][0][0]
    record = {"title": clean(m["title"][0]) + (": " + clean(m["subtitle"][0]) if m.get("subtitle") else ""), "authors": names[:10], "et_al": len(names) > 10 or None,
              "journal": clean(m["container-title"][0]), "volume": m.get("volume"), "issue": m.get("issue"),
              "pages": m.get("page") or m.get("article-number"), "year": year, "kind": kind, "level": level,
              "link": f"https://doi.org/{doi}", "doi": doi, "licence_page": f"https://api.crossref.org/works/{doi}",
              "checked_how": "publisher-deposit", "notes": notes, **extra}
    ids[doi] = write(record)
for record in OTHERS:
    ids[record["link"]] = write(record)
print(json.dumps(ids, indent=0))
