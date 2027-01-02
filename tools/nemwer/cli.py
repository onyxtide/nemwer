"""The `nemwer` command. `docs/subject-guide.md` shows how a lesson is made with it."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from collections.abc import Iterable
from concurrent.futures import ProcessPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

import yaml

from . import map_reviews, online, reviews
from .build import BuildError, build
from .checks import check_lesson, check_maps, check_models, check_records, check_tools, state
from .checks.maps import concepts
from .checks.style import level_of
from .formulas import ToolMissing
from .problems import ERROR, FLAG, TODO, WARNING, Problem
from .published import check_published, is_commit, shared
from .repo import Repo, closest
from .yamlfile import write_text

STATES = ("planned", "draft", "checked", "reviewed", "ready")
_FEW = 8  # lessons: with more than this, several are checked at the same time


class Stop(Exception):
    """The command can't go on. The message says why."""


def main(argv: list[str] | None = None) -> int:
    """0: all is well. 1: something has to be fixed. 2: the command could not do its work."""
    args = _parser().parse_args(argv)
    try:
        return args.run(_repo(), args)
    except (Stop, BuildError, ToolMissing, reviews.RecordError) as error:
        print(error, file=sys.stderr)
        return 2


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="nemwer", description="Checks, reviews and previews Nemwer lessons.")
    commands = parser.add_subparsers(required=True, metavar="command")

    def command(name: str, run, about: str) -> argparse.ArgumentParser:
        made = commands.add_parser(name, help=about, description=about)
        made.set_defaults(run=run)
        return made

    new = command("new", _new, "Start a lesson that is on the map.")
    new.add_argument("lesson", help="such as quantum-mechanics/the-cat-in-the-box")
    check = command("check", _check, "Check lessons, whole subjects, or everything.")
    check.add_argument("names", nargs="*", metavar="lesson, subject or file")
    check.add_argument("--require", choices=("reviewed", "ready"), help="also fail when a lesson has not come this far")
    check.add_argument("--base", metavar="commit", help="compare the names with this commit, and not with the one where this branch left main")
    preview = command("preview", _preview, "Make a page where a lesson can be played.")
    preview.add_argument("lesson")
    preview.add_argument("--pictures", action="store_true", help="also play it in a browser and take pictures of every step")
    sheet = command("sheet", _sheet, "Print a review sheet for an independent reader.")
    sheet.add_argument("lesson", metavar="lesson or subject")
    sheet.add_argument("kind", choices=(*reviews.KINDS, "expert", "map"))
    sheet.add_argument("--everything", action="store_true", help="also what has been reviewed already")
    record = command("record", _record, "Record a filled review sheet.")
    record.add_argument("lesson", metavar="lesson or subject")
    record.add_argument("file", type=Path)
    record.add_argument("--by", choices=("ai", "person"), required=True)
    online = command("online", _online, "Ask the DOI registries about retractions, and open the links.")
    online.add_argument("lessons", nargs="*", metavar="lesson")
    online.add_argument("--all", action="store_true", help="the whole catalogue, also sources that no lesson uses")
    online.add_argument("--since", metavar="commit", help="only what has changed since then, such as origin/main")
    find = command("find", _find, "Search concepts, lessons, animals, sources and 3D models.")
    find.add_argument("words", nargs="+")
    status = command("status", _status, "Show how far the lessons are.")
    status.add_argument("subject", nargs="?")
    made = command("build", _build, "Write the finished lessons for the app and the website.")
    made.add_argument("--out", type=Path, default=Path("build/app"))
    made.add_argument("--drafts", action="store_true", help="also lessons that still wait for a review")
    return parser


def _repo() -> Repo:
    here = Path.cwd().resolve()
    for folder in (here, *here.parents):
        if (folder / "curriculum" / "subjects.yaml").is_file():
            return Repo(folder)
    raise Stop("Run this inside the Nemwer repository. There is no curriculum/subjects.yaml here or above.")


def _lesson(repo: Repo, name: str) -> str:
    """The lesson that is meant by subject/lesson, by its id alone or by a path."""
    path = Path(name).resolve()
    if path.exists() and path.is_relative_to(repo.root / "lessons"):
        name = "/".join(path.relative_to(repo.root / "lessons").parts[:2])
    alone = [ref for ref in repo.lesson_refs if ref.split("/")[1] == name]
    if len(alone) == 1:
        return alone[0]
    if name not in repo.lesson_refs:
        raise Stop(f"There is no lesson “{name}”.{closest(name, repo.lesson_refs)}")
    return name


# --- check ----------------------------------------------------------------------------------------


def _check(repo: Repo, args: argparse.Namespace) -> int:
    if args.base and not is_commit(repo.root, args.base):
        raise Stop(f"There is no commit “{args.base}” here.")
    shared_files = [*_check_shared(repo), *check_published(repo, args.base or shared(repo.root))]
    found: list[Problem] = []
    refs: list[str] = []
    empty: list[str] = []
    if args.names:
        places: list[str] = []
        for name in args.names:
            subject = name.strip("/")
            place = _shared_place(repo, name)
            if subject in repo.subjects:
                places += [f"curriculum/{subject}/", f"lessons/{subject}/"]
                refs += [ref for ref in repo.lesson_refs if ref.startswith(f"{subject}/")]
                empty += [subject] if _nothing_yet(repo, subject) else []
            elif place:
                places.append(place)
            else:
                refs.append(_lesson(repo, name))
                places.append(f"lessons/{refs[-1]}/")
        found += [problem for problem in shared_files if problem.path.startswith(tuple(places))]
    else:
        found += shared_files
        refs = repo.lesson_refs
    states = {}
    for ref, problems in _check_many(repo, refs).items():
        found += problems
        states[ref] = state(repo, ref, problems)
    _show(found)
    for ref, how_far in states.items():
        print(f"{ref}: {how_far}")
    counts = Counter(problem.level for problem in found)
    words = {ERROR: "to fix", FLAG: "to judge", WARNING: "to think about", TODO: "reviews to do"}
    for subject in empty:
        print(_first_step(repo, subject))
    if counts or not empty:
        print(", ".join(f"{counts[level]} {what}" for level, what in words.items() if counts[level]) or "Everything is fine.")
    late = args.require and (
        any(STATES.index(how_far) < STATES.index(args.require) for how_far in states.values())
        or any(problem.rule == "review/map" for problem in found)
    )
    return 1 if counts[ERROR] or counts[FLAG] or late else 0


def _check_shared(repo: Repo) -> list[Problem]:
    """What isn't a lesson: the maps, the 3D models and the records of sources."""
    return [*check_maps(repo), *map_reviews.check_map_reviews(repo), *check_models(repo), *check_records(repo), *check_tools(repo)]


def _nothing_yet(repo: Repo, subject: str) -> bool:
    started = subject in repo.maps or repo.units.get(subject)
    return not started and not any(ref.startswith(f"{subject}/") for ref in repo.lesson_refs)


def _first_step(repo: Repo, subject: str) -> str:
    title = repo.subjects[subject].title
    return f"{title} has no map yet. It starts with curriculum/{subject}/map.yaml, as docs/subject-guide.md explains."


def _shared_place(repo: Repo, name: str) -> str | None:
    """A file or folder that isn't in lessons/, as a path from the root."""
    path = Path(name).resolve()
    if path.exists() and path.is_relative_to(repo.root):
        place = path.relative_to(repo.root).as_posix()
        if place.startswith(("curriculum", "sources", "assets")):
            return place
    return None


def _check_many(repo: Repo, refs: Iterable[str]) -> dict[str, list[Problem]]:
    refs = list(dict.fromkeys(refs))
    if len(refs) <= _FEW:
        return {ref: check_lesson(repo, ref) for ref in refs}
    with ProcessPoolExecutor(initializer=_open, initargs=(repo.root,)) as pool:
        return dict(zip(refs, pool.map(_check_one, refs, chunksize=4), strict=True))


def _open(root: Path) -> None:
    global _shared  # each process reads the repository once
    _shared = Repo(root)


def _check_one(ref: str) -> list[Problem]:
    return check_lesson(_shared, ref)


def _show(problems: list[Problem]) -> None:
    path = None
    for problem in sorted(set(problems), key=lambda p: (p.path, p.line, p.rule)):
        if problem.path != path:
            path = problem.path
            print(path)
        print(f"{problem.line:>6}  {problem.level}  {problem.rule}  {problem.message}")
        if os.environ.get("GITHUB_ACTIONS"):
            kind = {ERROR: "error", FLAG: "error", WARNING: "warning"}.get(problem.level, "notice")
            message = problem.message.replace("%", "%25").replace("\n", "%0A")
            print(f"::{kind} file={problem.path},line={problem.line},title={problem.rule}::{message}")
    if path:
        print()


# --- new ------------------------------------------------------------------------------------------

_NEW = """\
# {goal}
# Teaches: {teaches}. Level: {level}.
# The shape of this file is explained in docs/format.md, and the exercises in docs/exercises.md.
format: lesson/1
id: {id}
{kind}title: {title}
language: en
licence: CC-BY-SA-4.0
written_by: ai

# what the learner can do afterwards, two to four things
outcomes:
  -

# words that need an explanation, linked in a text as [word](#id)
terms: []

# one idea for each step, and an exercise at least every third step
steps:
  - id:
    title:
    text: >-

# three to five sentences to take home, and the cards for later reviews
recap: []
cards: []

# what each source says, cited in a text as [@id]
evidence: []
"""


def _new(repo: Repo, args: argparse.Namespace) -> int:
    ref = args.lesson.strip("/")
    path = repo.lesson_folder(ref) / "lesson.yaml"
    if path.exists():
        raise Stop(f"{path.relative_to(repo.root).as_posix()} is there already.")
    unit, entry = repo.lesson_on_map(ref) or (None, None)
    if entry is None:
        subject = ref.split("/")[0]
        raise Stop(f"No unit lists “{ref}” yet. Add it to `lessons` in one of the files in curriculum/{subject}/ first.")
    checkpoint = entry is unit.checkpoint
    teaches = [concept.id for concept in unit.concepts] if checkpoint else entry.teaches
    facts = {"id": entry.id, "goal": entry.goal, "teaches": ", ".join(teaches), "level": level_of(unit, entry)}
    title = write_text(entry.title).splitlines()[0]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(_NEW.format(**facts, title=title, kind="kind: checkpoint\n" if checkpoint else ""), encoding="utf-8")
    print(f"Started {path.relative_to(repo.root).as_posix()}")
    return 0


# --- preview and reviews --------------------------------------------------------------------------


def _preview(repo: Repo, args: argparse.Namespace) -> int:
    from .preview import PLAYER, preview

    ref = _lesson(repo, args.lesson)
    if repo.lesson(ref).model is None:
        raise Stop(f"This lesson can't be read yet. `nemwer check {ref}` says what is wrong.")
    page = repo.root / "build" / "preview" / f"{ref}.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(preview(repo, ref), encoding="utf-8")
    print(page.relative_to(repo.root).as_posix())
    if not args.pictures:
        return 0
    code = 0
    command = ["node", str(PLAYER / "look.cjs"), str(page), str(page.with_suffix(""))]
    looks = (["--width", "390"], ["--width", "320", "--light"])
    running = [subprocess.Popen([*command, *look], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for look in looks]
    for done, (out, error) in [(browser, browser.communicate()) for browser in running]:
        if done.returncode:
            raise Stop(f"The lesson could not be played in a browser:\n{error.strip()}")
        seen = json.loads(out)
        notes = [f"The page reports: {words}" for words in seen["problems"]]
        for step in seen["steps"]:
            if step["type"] and not step["right"]:
                notes.append(f"{step['step']}: the right answer was not accepted")
            if step["model"] not in (None, "opened"):
                notes.append(f"{step['step']}: the 3D model does not open: {step['model']}")
            notes += [f"{step['step']}: sticks out of the page: {what}" for what in step["sticks_out"][:3]]
            notes += [f"{step['step']}: too small to tap: {what}" for what in step["small"][:3]]
        print("\n".join([*(Path(name).relative_to(repo.root).as_posix() for name in seen["pictures"]), *notes]))
        code = code or bool(notes)
    return int(code)


def _sheet(repo: Repo, args: argparse.Namespace) -> int:
    if args.kind == "map":
        page = map_reviews.map_sheet(repo, _subject(repo, args.lesson), args.everything)
    else:
        page = reviews.sheet(repo, _lesson(repo, args.lesson), args.kind, args.everything)
    print(page, end="")
    return 0


def _subject(repo: Repo, name: str) -> str:
    subject = name.strip("/")
    if subject not in repo.subjects:
        raise Stop(f"The sheet of a map is for a whole subject, not for “{name}”.{closest(subject, repo.subjects)}")
    return subject


def _record(repo: Repo, args: argparse.Namespace) -> int:
    try:
        form = yaml.safe_load(args.file.read_text(encoding="utf-8"))
    except OSError:
        raise Stop(f"There is no file {args.file}.") from None
    except yaml.YAMLError as error:
        raise Stop(f"{args.file} is not valid YAML: {error}") from None
    if not isinstance(form, dict):
        raise Stop(f"{args.file} holds no form. Copy the one at the end of the sheet and fill it in.")
    today = datetime.now(UTC).date().isoformat()
    if form.get("sheet") == "map":
        results = map_reviews.record_map(repo, _subject(repo, args.lesson), form, by=args.by, on=today)
    else:
        results = reviews.record(repo, _lesson(repo, args.lesson), form, by=args.by, on=today)
    good, bad = ("right", "wrong") if form.get("sheet") == "questions" else ("passed", "not passed")
    for part, passed in results.items():
        print(f"{part}: {good if passed else bad}")
    return 0 if all(results.values()) else 1


def _online(repo: Repo, args: argparse.Namespace) -> int:
    refs = [_lesson(repo, name) for name in args.lessons] or None
    records: list[str] = []
    tools = False
    if args.since:
        parts = [Path(name).parts for name in _changed(repo, args.since)]
        refs = [ref for ref in repo.lesson_refs if ("lessons", *ref.split("/"), "lesson.yaml") in parts]
        records = [name for name in repo.source_files if ("sources", "records", f"{name}.yaml") in parts]
        tools = ("curriculum", "tools.yaml") in parts
        if not refs and not records and not tools:
            print("No lesson or source has changed.")
            return 0
    found = online.check_sources(repo, refs, everything=args.all, records=records, tools=tools)
    _show(found)
    if found.dois_total > 0 and found.dois_checked == 0:
        raise Stop(
            f"None of the {found.dois_total} DOIs could be checked, because no registry answered them. "
            "GitHub runs this check on every pull request."
        )
    if found.dois_total == 0 and found and not found.answered:
        raise Stop("Nothing could be checked, because no registry can be reached from here. GitHub runs this check on every pull request.")
    unchecked = (
        f" ({found.dois_unchecked} of {found.dois_total} DOIs were not checked.)"
        if found.dois_unchecked > 0
        else ""
    )
    if not found:
        print(f"Every source is there and none has been retracted.{unchecked}")
    else:
        print(f"{len(found)} to look at{unchecked}")
    if any(problem.level == ERROR for problem in found):
        return 1
    if found.dois_checked < online.ENOUGH * found.dois_total:
        raise Stop(
            f"Only {found.dois_checked} of {found.dois_total} DOIs could be checked, which is too few to call the sources checked. "
            "Try again later, or run the check on GitHub again."
        )
    return 0


def _changed(repo: Repo, since: str) -> list[str]:
    """The files that are new or different since a commit, also those that are not committed yet."""
    found = []
    for words in (["diff", "--name-only", "--merge-base", since, "--"], ["ls-files", "--others", "--exclude-standard"]):
        done = subprocess.run(["git", *words], cwd=repo.root, capture_output=True, text=True, check=False)
        if done.returncode:
            raise Stop(f"git can't compare with “{since}”: {done.stderr.strip()}")
        found += done.stdout.splitlines()
    return found


# --- finding your way -----------------------------------------------------------------------------


def _find(repo: Repo, args: argparse.Namespace) -> int:
    rows = []
    for ref, place in concepts(repo).items():
        concept = place.concept
        rows.append(("concept", ref, f"{concept.title}. {concept.summary}", " ".join(concept.aliases)))
    for subject in repo.subjects:
        for _, unit in repo.unit_models(subject):
            rows.append(("animal", f"{subject}/{unit.id}", f"{unit.animal.name}. {unit.animal.story}", unit.animal.model))
            for entry in [*unit.lessons, *([unit.checkpoint] if unit.checkpoint else [])]:
                rows.append(("lesson", f"{subject}/{entry.id}", f"{entry.title}. {entry.goal}", ""))
    for name, file in repo.source_files.items():
        if file.model:
            source = file.model
            rows.append(("source", name, f"{source.title}. {', '.join(source.authors[:3])}. {source.use}, {source.licence}", ""))
    for name, file in repo.model_files.items():
        if file.model:
            rows.append(("3D model", name, f"{file.model.title}. {file.model.alt}", ""))
    words = [word.casefold() for word in args.words]
    found = [row for row in rows if all(word in " ".join(row).casefold() for word in words)]
    for kind, name, about, _ in found:
        print(f"{kind}  {name}  {about}")
    if not found:
        print(f"Nothing here mentions “{' '.join(args.words)}”.")
    return 0 if found else 1


def _status(repo: Repo, args: argparse.Namespace) -> int:
    if args.subject and args.subject not in repo.subjects:
        raise Stop(f"There is no subject “{args.subject}”.{closest(args.subject, repo.subjects)}")
    wanted = [args.subject] if args.subject else list(repo.subjects)
    refs = [ref for ref in repo.lesson_refs if ref.split("/")[0] in wanted]
    states = {ref: state(repo, ref, problems) for ref, problems in _check_many(repo, refs).items()}
    if args.subject:
        if _nothing_yet(repo, args.subject):
            print(_first_step(repo, args.subject))
        for _, unit in repo.unit_models(args.subject):
            waiting = "" if unit.animal.model in repo.model_files else ", 3D model still to make"
            print(f"{unit.title} ({unit.animal.name}{waiting})")
            for entry in [*unit.lessons, *([unit.checkpoint] if unit.checkpoint else [])]:
                print(f"  {states.get(f'{args.subject}/{entry.id}', 'planned'):<9} {entry.id}")
        return 0
    width = max(len(subject.title) for subject in repo.subjects.values())
    print(f"{'':<{width}}  {'  '.join(STATES)}")
    for name in wanted:
        entries = [entry for _, unit in repo.unit_models(name) for entry in [*unit.lessons, *([unit.checkpoint] if unit.checkpoint else [])]]
        counts = Counter(states.get(f"{name}/{entry.id}", "planned") for entry in entries)
        print(f"{repo.subjects[name].title:<{width}}  {'  '.join(f'{counts[how_far]:>{len(how_far)}}' for how_far in STATES)}")
    return 0


# --- for the app ----------------------------------------------------------------------------------


def _build(repo: Repo, args: argparse.Namespace) -> int:
    out = args.out if args.out.is_absolute() else repo.root / args.out
    made = build(repo, out, drafts=args.drafts)
    print(f"{len(made)} lesson{'' if len(made) == 1 else 's'} in {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
