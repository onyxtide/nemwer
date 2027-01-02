"""The tools of other scientists lead from an idea on a map to a place where somebody can try it."""

from __future__ import annotations

from collections.abc import Iterator

from .. import schema
from ..problems import Problem
from ..repo import File, Repo, closest
from .maps import aliases, concepts
from .texts import check_texts


def check_tools(repo: Repo) -> list[Problem]:
    file = repo.tools_file
    if not file:
        return []
    found = list(file.problems)
    if file.model:
        found += check_texts(file, file.model, cites_allowed=False)
        found += _check_ids(file, file.model)
        found += _check_concepts(repo, file, file.model)
    return sorted(found, key=lambda p: (p.path, p.line, p.rule))


def _check_ids(file: File, tools: schema.Tools) -> Iterator[Problem]:
    seen = set()
    for n, tool in enumerate(tools.tools):
        if tool.id in seen:
            yield file.problem(("tools", n, "id"), "format/same-id", f"“{tool.id}” is already in the list. Add your view to it.")
        seen.add(tool.id)


def _check_concepts(repo: Repo, file: File, tools: schema.Tools) -> Iterator[Problem]:
    places = concepts(repo)
    known = {*places, *aliases(places)}
    for n, tool in enumerate(tools.tools):
        for m, view in enumerate(tool.views):
            for k, ref in enumerate(view.shows):
                if ref not in known:
                    message = f"No map has “{ref}”. Write subject/concept.{closest(ref, places)}"
                    yield file.problem(("tools", n, "views", m, "shows", k), "tool/unknown-concept", message)
