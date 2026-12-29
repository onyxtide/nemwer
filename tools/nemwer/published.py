"""Compares the names of things with those in main.

Learners make progress, save things and write notes, and all of it is kept under these names. So a name
that is in main stays, whatever happens to the words behind it.
"""

from __future__ import annotations

import subprocess
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from .problems import WARNING, Problem
from .repo import NO_UNIT, Repo
from .yamlfile import read_text

_PLACES = ("curriculum", "lessons", "assets/models")
_IN_A_LESSON = {"steps": "step", "terms": "term", "cards": "card"}


def shared(root: Path) -> str | None:
    """The last commit that this branch has in common with main, if git knows one."""
    found = _git(root, "merge-base", "origin/main", "HEAD")
    return found.strip() if found else None


def is_commit(root: Path, name: str) -> bool:
    return _git(root, "rev-parse", "--verify", "--quiet", f"{name}^{{commit}}") is not None


def check_published(repo: Repo, commit: str | None) -> list[Problem]:
    """What had a name in that commit and has lost it since."""
    if commit is None:
        return []
    wanted = ("diff", "--name-only", "--no-renames", "--diff-filter=MD", "--relative", "-z", commit, "--", *_PLACES)
    found: list[Problem] = []
    units: dict[str, list[str]] = {}
    for path in (_git(repo.root, *wanted) or "").split("\0"):
        match path.split("/"):
            case ["curriculum", subject, name] if name not in NO_UNIT:
                units.setdefault(subject, []).append(path)
            case ["lessons", subject, lesson, "lesson.yaml"]:
                found += _check_lesson(repo, commit, path, f"{subject}/{lesson}")
            case ["assets", "models", model, "model.yaml"] if model not in repo.model_files:
                message = f"The 3D model “{model}” was in main, so lessons and learners may use it. Keep its folder, and change what is inside."
                found.append(Problem(path, 1, "id/gone", message))
    for subject, paths in units.items():
        found += _check_concepts(repo, commit, subject, paths)
    return found


def _check_lesson(repo: Repo, commit: str, path: str, ref: str) -> Iterator[Problem]:
    if ref not in repo.lesson_refs:
        name = ref.split("/")[1]
        message = f"The lesson “{name}” was in main, so learners may have finished it. Keep its folder, and change what is inside."
        yield Problem(path, 1, "id/gone", message)
        return
    file = repo.lesson(ref)
    if file.model is None:
        return
    before = _before(repo, commit, path)
    for part, word in _IN_A_LESSON.items():
        now = {item.id for item in getattr(file.model, part)}
        for name in _ids(before, part):
            if name not in now:
                message = f"The {word} “{name}” is gone. Learners may have saved it, so a {word} keeps its id when you rewrite it."
                yield file.problem((part,), "id/gone", message, WARNING)


def _check_concepts(repo: Repo, commit: str, subject: str, paths: list[str]) -> Iterator[Problem]:
    files = repo.units.get(subject, {})
    if any(file.model is None for file in files.values()):
        return  # the concepts may be in the file that can't be read
    known = {
        name if "/" in name else f"{home}/{name}"
        for home in repo.units
        for _, unit in repo.unit_models(home)
        for concept in unit.concepts
        for name in (concept.id, *concept.aliases)
    }
    for path in paths:
        file = files.get(Path(path).stem)
        for name in _ids(_before(repo, commit, path), "concepts"):
            if f"{subject}/{name}" in known:
                continue
            message = (
                f"“{name}” was a concept in main, so learners may have progress under that id. Keep it, or add it to the "
                f"`aliases` of the concept that takes its place, as “{subject}/{name}” if that one is in another subject."
            )
            yield file.problem(("concepts",), "id/gone", message) if file else Problem(f"curriculum/{subject}/map.yaml", 1, "id/gone", message)


def _before(repo: Repo, commit: str, path: str) -> Any:
    return read_text(_git(repo.root, "show", f"{commit}:./{path}") or "", path).data


def _ids(data: Any, part: str) -> list[str]:
    """The ids in one list of an old file, which may have another shape than files have today."""
    items = data.get(part) if isinstance(data, dict) else None
    return [item["id"] for item in items if isinstance(item, dict) and isinstance(item.get("id"), str)] if isinstance(items, list) else []


def _git(root: Path, *words: str) -> str | None:
    """What git answers, or nothing when it can't."""
    try:
        done = subprocess.run(["git", "-C", str(root), *words], capture_output=True, encoding="utf-8", check=False)
    except FileNotFoundError:
        return None
    return done.stdout if done.returncode == 0 else None
