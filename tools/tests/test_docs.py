"""The examples in the documentation work, so an author can copy them."""

import json
import re
from pathlib import Path

import pytest
import yaml
from pydantic import TypeAdapter

from nemwer import schema
from nemwer.build import index_json, lesson_json
from nemwer.checks import check_lesson, figures, models
from nemwer.checks.figures import DARK, ROLES
from nemwer.cli import _parser
from nemwer.preview import PLAYER
from nemwer.problems import ERROR, FLAG
from nemwer.repo import Repo

from conftest import write_yaml
from test_models import ANIMAL, MODEL

REF = "physics/drop-a-stone"
ROOT = Path(__file__).parents[2]
DOCS = ROOT / "docs"
TYPES = {"choice", "predict", "number", "formula", "fill", "order", "sort", "label", "spot", "explore"}
COMMANDS = {"new", "check", "preview", "sheet", "record", "online", "find", "status", "build"}


def snippets(page: str, language: str) -> list[str]:
    return re.findall(rf"```{language}\n(.*?)```", (DOCS / page).read_text(encoding="utf-8"), re.DOTALL)


def exercises() -> dict[str, dict]:
    parts = [yaml.safe_load(text) for text in snippets("exercises.md", "yaml")]
    return {part["exercise"]["type"]: part["exercise"] for part in parts if "exercise" in part}


def with_all_types(small) -> None:
    """One lesson with every example from the page."""
    small.lesson["steps"] = [
        {
            "id": name,
            "title": f"Example {n}",
            "about": ["speed", "free-fall"][n % 2],
            "text": "A step for this example.[@fall]",
            "exercise": exercise,
        }
        for n, (name, exercise) in enumerate(exercises().items(), 1)
    ]
    small.lesson["terms"] = []
    small.lesson["steps"][0]["analogy"] = {
        "picture": "A slide that gets steeper",
        "stands_for": [{"here": "the slope", "means": "the speed"}],
        "stops_working": "A slide ends, and a stone in free fall keeps getting faster.",
    }
    (small.lesson_dir / "figures" / "bridge.svg").unlink()
    small.figure("plant.svg", snippets("exercises.md", "svg")[0])


def test_there_is_an_example_for_every_type():
    assert set(exercises()) == TYPES


def test_every_example_passes_the_checks(small):
    with_all_types(small)
    small.save()
    found = [p for p in check_lesson(Repo(small.root), REF, reviews=False) if p.level in (ERROR, FLAG)]
    assert not found


@pytest.mark.parametrize("name", sorted(TYPES))
def test_the_page_explains_every_field(name):
    """A field that nobody can look up is a field that nobody uses."""
    model = next(m for m in schema.Exercise.__subclasses__() if name in m.model_fields["type"].annotation.__args__)
    words = (DOCS / "exercises.md").read_text(encoding="utf-8")
    missing = [info.alias or field for field, info in model.model_fields.items() if not re.search(rf"\b{info.alias or field}\b", words)]
    assert not missing


# --- the format -----------------------------------------------------------------------------------


def words_of(*pages: str) -> str:
    return "\n".join((DOCS / page).read_text(encoding="utf-8") for page in pages)


def test_every_field_of_every_file_is_explained():
    known = re.findall(r"[a-z_]+", words_of("format.md", "exercises.md"))
    skipped = {schema.Review, schema.MapReview, schema.Cleared, schema.Reviewed, *schema.Reviewed.__subclasses__()}  # written by the tool
    missing = []
    for model in vars(schema).values():
        if isinstance(model, type) and issubclass(model, schema.Part) and model not in skipped:
            names = [info.alias or name for name, info in model.model_fields.items()]
            missing += [f"{model.__name__}.{name}" for name in names if name not in known]
    assert not missing


PARTS = {
    "analogy": schema.Analogy,
    "visual": schema.Visual,
    "evidence": list[schema.Evidence],
    "adapted_from": list[schema.Adapted],
    "exercise": schema.AnyExercise,
    "cards": list[schema.Card],
}
FILES = {"map/1": schema.SubjectMap, "unit/1": schema.Unit, "model/1": schema.ModelFile}


@pytest.mark.parametrize("page", ["format.md", "exercises.md"])
def test_every_example_has_the_right_shape(page):
    for text in snippets(page, "yaml"):
        part = yaml.safe_load(text)
        if "format" in part:
            FILES[part["format"]].model_validate(part)
        else:
            [(name, content)] = part.items()
            TypeAdapter(PARTS[name]).validate_python(content)


def test_the_lengths_are_the_ones_that_are_checked():
    page = words_of("format.md")
    for name, rule in {
        "`text` of a step": schema.BODY,
        "`ask` and `change`": schema.ASK,
        "`say`, `right`, `otherwise`, `stops_working`": schema.SAY,
        "a hint, a point of the recap": schema.HINT,
        "the answer on a card, the meaning of a term": schema.ANSWER,
        "an option or an item": schema.ITEM,
        "a label": schema.LABEL,
    }.items():
        assert f"| {name} | {rule.soft} |" in page
        assert rule.hard >= rule.soft * 1.4


def test_the_colours_are_the_ones_that_are_checked():
    page = words_of("format.md")
    for name, light in ROLES.items():
        assert f"| `{name}` | `{light}` | `{DARK[name]}` |" in page


def test_the_test_page_uses_these_colours_too():
    dark, light = re.findall(r":root[^{]*\{([^}]*)\}", (PLAYER / "player.css").read_text(encoding="utf-8"))
    colours = [dict(re.findall(r"--nw-([a-z-]+): (#[0-9a-f]{6});", block)) for block in (dark, light)]
    # a role that is the same in both modes is written only once
    assert colours[0] == {name: value.lower() for name, value in DARK.items()}
    assert {**colours[0], **colours[1]} == {name: value.lower() for name, value in ROLES.items()}


def test_the_limits_for_files_are_the_ones_that_are_checked():
    page = words_of("format.md")
    assert f"at most {figures.SVG_LIMIT // 1000} kB" in page
    assert f"up to {figures.PHOTO_LIMIT // 1000} kB" in page
    assert f"at most {models.LARGEST_POSTER // 1000} kB" in page
    assert f"at most {models.LARGEST_FILE // 1_000_000} MB, {models.MOST_TRIANGLES:,} triangles" in page
    assert f"textures of {models.LARGEST_TEXTURE} pixels" in page
    assert "{} × {}".format(*models.POSTER) in page
    assert figures.MOST_LABELS == 6 and "at most six labels" in page


def test_the_limits_for_the_animal_of_a_unit_are_the_ones_that_are_checked():
    page = words_of("format.md")
    part = page[page.index("### The animal of a unit") :]
    assert "{} × {}".format(*models.ANIMAL_POSTER) in part
    assert f"at least {models.FEWEST_PARTS} parts" in part
    assert models.VIEWS == (6, 4) and "six across and four down" in part
    assert f"at most {models.LARGEST_TURN // 1_000_000} MB" in part
    assert f"at most {schema.Animal.TEXTS['story'].soft} words" in page


def test_links_between_pages_lead_somewhere():
    for page in [*DOCS.glob("*.md"), *ROOT.glob("*.md")]:
        prose = re.sub(r"```.*?```|`[^`\n]*`", "", page.read_text(encoding="utf-8"), flags=re.DOTALL)
        for link in re.findall(r"\]\(([^)\s]+)\)", prose):
            if link.startswith(("http", "mailto")):
                continue
            path, _, anchor = link.partition("#")
            target = (page.parent / path).resolve() if path else page
            assert target.exists(), f"{page.name}: {link}"
            if anchor and target.suffix == ".md":
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.MULTILINE)
                anchors = {re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-") for heading in headings}
                assert anchor in anchors, f"{page.name}: {link}"


# --- the guide ------------------------------------------------------------------------------------


def test_every_command_on_a_page_exists():
    seen = set()
    for page in [*DOCS.glob("*.md"), *ROOT.glob("*.md"), ROOT / ".github" / "workflows" / "check.yml"]:
        words = page.read_text(encoding="utf-8")
        assert set(re.findall(r"`nemwer (\w+)", words)) <= COMMANDS
        for line in re.findall(r"uv run nemwer ([^`\n]+)", words):
            command = re.split(r"\s+[>#]|\s{2,}", line)[0].replace("<subject>/<lesson>", REF).replace("<subject>", "physics")
            _parser().parse_args(command.split())  # leaves the test when there is no such command
            seen.add(command.split()[0])
    assert seen == COMMANDS


def test_the_guide_names_every_subject():
    page = words_of("subject-guide.md")
    table = page[page.index("## Skills for each subject") :].casefold()
    subjects = yaml.safe_load((ROOT / "curriculum" / "subjects.yaml").read_text(encoding="utf-8"))["subjects"]
    missing = [subject["title"] for subject in subjects if subject["title"].casefold() not in table]
    assert not missing


# --- the data for the app -------------------------------------------------------------------------


def keys_of(value) -> set[str]:
    if isinstance(value, dict):
        return set(value) | {key for item in value.values() for key in keys_of(item)}
    return {key for item in value for key in keys_of(item)} if isinstance(value, list) else set()


def test_everything_in_the_data_is_explained(small):
    with_all_types(small)
    credit = {"source": "open-book", "changes": "Redrawn.", "credit_line": "A. Writer"}
    small.step("order")["visual"] = {"type": "image", "file": "figures/plant.svg", "alt": "A plant.", "credit": credit}
    small.save()
    animal = small.root / "assets" / "models" / "blue-ibis"
    write_yaml(animal / "model.yaml", {**MODEL, **ANIMAL, "not_to_scale": "A real one is 60 cm tall."})
    for name in ("alive-turn.webp", "stages.webp"):
        (animal / name).write_bytes(b"")
    repo = Repo(small.root)
    lesson, index = lesson_json(repo, REF), index_json(repo, {REF: "ready"})
    facts = keys_of([{key: value for key, value in source.items() if key != "evidence"} for source in lesson["sources"]])
    ids = {*lesson["terms"], *index["concepts"], *index["models"], *exercises()["formula"]["symbols"]}
    ids |= {control["id"] for control in exercises()["explore"]["controls"]}
    known = re.findall(r"[a-z_]+", words_of("app-data.md", "format.md", "exercises.md"))
    # the facts about a source are explained with the source catalogue
    assert not (keys_of(lesson) | keys_of(index)) - {*known, *ids, *facts}


def values_of(value, name: str) -> list:
    """Everything that is stored under this name, at any depth."""
    if isinstance(value, dict):
        return [value[name] for _ in range(name in value)] + [found for item in value.values() for found in values_of(item, name)]
    return [found for item in value for found in values_of(item, name)] if isinstance(value, list) else []


def test_which_words_are_strings_and_which_are_blocks(small):
    with_all_types(small)
    small.lesson["steps"][1]["visual"] = {"type": "table", "columns": ["A", "B"], "rows": [["1", "2"]], "caption": "Two numbers."}
    small.save()
    lesson = lesson_json(Repo(small.root), REF)
    for source in lesson["sources"]:
        del source["evidence"]
    page = words_of("app-data.md")
    said = re.search(r"Plain strings are (.+?)\. Lists of blocks are (.+?)\. ", page)
    strings, blocks = (re.findall(r"`(\w+)`", names) for names in said.groups())
    assert strings and blocks
    for name in strings:
        assert all(isinstance(value, str) for value in values_of(lesson, name)), name
    for name in blocks:
        found = values_of(lesson["steps"], name)
        assert found and all(isinstance(value, list) for value in found), name


def test_the_table_shows_an_answer_for_every_type():
    page = words_of("app-data.md")
    rows = dict(re.findall(r"^\| `(\w+)` \| `([^`]+)` \|", page[page.index("## Marking an answer") :], re.MULTILINE))
    assert set(rows) == TYPES
    for answer in rows.values():
        json.loads(answer)
