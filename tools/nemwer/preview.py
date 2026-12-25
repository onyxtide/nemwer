"""Packs a lesson into one HTML file that plays in any browser, for authors and reviewers."""

from __future__ import annotations

import base64
import html
import json
import re
from pathlib import Path

from .build import lesson_json
from .formulas import RUNTIME, install
from .repo import Repo

PLAYER = RUNTIME.parent / "player"
ROOM = RUNTIME.parent.parent / "design" / "3d" / "web" / "room.hdr"  # the light that a 3D model mirrors
_TYPES = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".glb": "model/gltf-binary", ".hdr": "image/vnd.radiance"}
_WRITERS = {"ai": "an AI and checked by others", "person": "a person", "both": "a person with the help of an AI"}


def preview(repo: Repo, ref: str) -> str:
    lesson = lesson_json(repo, ref)
    files = {name: _content(path) for name, path in _files(repo, ref, lesson).items() if path.is_file()}
    has_model = any(name.endswith(".glb") for name in files)
    if has_model:
        files["room.hdr"] = _content(ROOM)
    data = json.dumps({"lesson": lesson, "files": files}, ensure_ascii=False)
    parts = {
        "language": lesson["language"],
        "title": html.escape(lesson["title"]),
        "licence": lesson["licence"].replace("CC-", "CC ", 1).replace("-4.0", " 4.0"),
        "written_by": _WRITERS[lesson["written_by"]],
        "style": (PLAYER / "player.css").read_text(encoding="utf-8"),
        "data": data.replace("</", "<\\/"),
        "viewer": _viewer() if has_model else "",
        "script": _script("runtime/expr.js", "runtime/mark.js", "player/graph.js", "player/replies.js", "player/solid.js", "player/player.js"),
    }
    page = (PLAYER / "page.html").read_text(encoding="utf-8")
    return re.sub(r"\{\{(\w+)\}\}", lambda found: parts[found[1]], page)


def _files(repo: Repo, ref: str, part) -> dict[str, Path]:
    """Every file that a built lesson mentions, and where it is in the repository."""
    found: dict[str, Path] = {}
    if isinstance(part, dict):
        for key, value in part.items():
            if key in ("file", "poster") and isinstance(value, str):
                own = value.removeprefix(f"lessons/{ref}/")
                found[value] = repo.root / "assets" / value if own == value else repo.lesson_folder(ref) / "figures" / own
            else:
                found |= _files(repo, ref, value)
    elif isinstance(part, list):
        for value in part:
            found |= _files(repo, ref, value)
    return found


def _content(path: Path) -> str:
    if path.suffix == ".svg":
        text = path.read_text(encoding="utf-8")
        return text[text.index("<svg") :]
    return f"data:{_TYPES[path.suffix]};base64,{base64.b64encode(path.read_bytes()).decode()}"


def _script(*names: str) -> str:
    """The modules as one script, so that the page also works when it is opened as a file."""
    parts = []
    for name in names:
        text = (RUNTIME.parent / name).read_text(encoding="utf-8")
        text = re.sub(r"^import [^;]+;\n", "", text, flags=re.MULTILINE)
        parts.append(re.sub(r"^export ", "", text, flags=re.MULTILINE))
    joined = "\n".join(parts).replace("</script", "<\\/script")
    return f'(() => {{\n"use strict";\n{joined}\n}})();'


def _viewer() -> str:
    install()
    path = RUNTIME / "node_modules" / "@google" / "model-viewer" / "dist" / "model-viewer.min.js"
    text = path.read_text(encoding="utf-8").replace("</script", "<\\/script")
    return f'<script type="module">{text}</script>\n'
