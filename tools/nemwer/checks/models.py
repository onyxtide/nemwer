"""The shared library of 3D models, and how lessons use it."""

from __future__ import annotations

import json
import re
import struct
from collections.abc import Iterator
from pathlib import Path

from .. import schema
from ..problems import Problem
from ..repo import File, Repo, closest
from .texts import check_texts

LARGEST_FILE = 2_000_000
MOST_TRIANGLES = 50_000
LARGEST_TEXTURE = 1024
POSTER = (1400, 1120)
LARGEST_POSTER = 300_000


def check_models(repo: Repo) -> list[Problem]:
    found: list[Problem] = []
    for name, file in repo.model_files.items():
        found += file.problems
        if file.model:
            found += _check_model(repo, name, file, file.model)
    for folder in sorted((repo.root / "assets" / "models").glob("*/")):
        if folder.name not in repo.model_files:
            shown = f"{folder.relative_to(repo.root).as_posix()}/model.yaml"
            found.append(Problem(shown, 1, "model/missing-file", "Describe the model in this file. docs/format.md shows how."))
    return found


def _check_model(repo: Repo, name: str, file: File, model: schema.ModelFile) -> Iterator[Problem]:
    folder = repo.root / "assets" / "models" / name
    if model.id != name:
        yield file.problem(("id",), "model/folder", f"The folder is called “{name}”, so the id must be too.")
    yield from check_texts(file, model, cites_allowed=False)
    if model.kind == "scientific" and not model.sources:
        message = "A scientific model shows a true structure, so name the `sources` it was built from."
        yield file.problem(("kind",), "model/no-sources", message)
    for n, source in enumerate(model.sources):
        if source not in repo.source_files:
            message = f"There is no record sources/records/{source}.yaml.{closest(source, repo.source_files)}"
            yield file.problem(("sources", n), "source/unknown", message)

    scene = folder / "model.glb"
    if scene.is_file():
        yield from _check_scene(file, model, scene)
    else:
        yield file.problem(("id",), "model/missing-file", "model.glb is missing next to this file.")
    poster = folder / "poster.webp"
    if not poster.is_file():
        yield file.problem(("id",), "model/missing-file", "poster.webp is missing. The app shows it until the model is loaded.")
    elif image_size(poster.read_bytes()) != POSTER:
        yield file.problem(("id",), "model/poster", f"poster.webp must be a WebP picture of {POSTER[0]} × {POSTER[1]} pixels.")
    elif poster.stat().st_size > LARGEST_POSTER:
        yield file.problem(("id",), "model/heavy", f"poster.webp must stay under {LARGEST_POSTER // 1000} kB.")


def _check_scene(file: File, model: schema.ModelFile, path: Path) -> Iterator[Problem]:
    here = ("id",)
    size = path.stat().st_size
    if size > LARGEST_FILE:
        yield file.problem(here, "model/heavy", f"model.glb has {size / 1e6:.1f} MB. The limit is {LARGEST_FILE / 1e6:g} MB.")
        return
    try:
        scene = Scene(path.read_bytes())
    except (ValueError, KeyError, IndexError, TypeError, struct.error) as error:
        yield file.problem(here, "model/broken", f"model.glb can't be read as glTF 2.0: {error}.")
        return
    if scene.outside:
        message = f"model.glb loads “{scene.outside[0][:60]}” from outside. Put every texture inside the file."
        yield file.problem(here, "model/outside-file", message)
    for name in scene.packed:
        message = f"model.glb is packed with “{name}”, and not every phone and browser can unpack that. Export it without compression."
        yield file.problem(here, "model/compressed", message)
    if scene.triangles > MOST_TRIANGLES:
        message = f"model.glb shows {scene.triangles:,} triangles. The limit is {MOST_TRIANGLES:,}, so that older phones can turn it."
        yield file.problem(here, "model/triangles", message)
    if scene.largest_texture > LARGEST_TEXTURE:
        message = f"A texture has {scene.largest_texture} pixels. The limit is {LARGEST_TEXTURE}."
        yield file.problem(here, "model/texture", message)
    for part in model.parts:
        if part not in scene.parts:
            message = f"model.glb has no part called “{part}”.{closest(part, scene.parts)}"
            yield file.problem(("parts", part), "model/no-such-part", message)
    for name in model.animations:
        if name not in scene.animations:
            message = f"model.glb has no animation called “{name}”.{closest(name, scene.animations)}"
            yield file.problem(("animations", name), "model/no-such-animation", message)


class Scene:
    """The table of contents of a GLB file."""

    def __init__(self, data: bytes):
        magic, version, length = struct.unpack_from("<4sII", data)
        if magic != b"glTF" or version != 2:
            raise ValueError("it is not a GLB file")
        if length > len(data):
            raise ValueError("the file is cut off")
        size, kind = struct.unpack_from("<I4s", data, 12)
        if kind != b"JSON":
            raise ValueError("it has no table of contents")
        self.content = json.loads(data[20 : 20 + size])
        self.binary = data[28 + size :] if len(data) > 28 + size else b""
        nodes = self.content.get("nodes", [])
        self.parts = [node["name"] for node in nodes if node.get("name")]
        self.animations = [item["name"] for item in self.content.get("animations", []) if item.get("name")]
        self.triangles = sum(self._triangles(node["mesh"]) for node in nodes if "mesh" in node)
        self.packed = [name for name in self.content.get("extensionsRequired", []) if re.search("compression|basisu", name)]
        files = [*self.content.get("images", []), *self.content.get("buffers", [])]
        self.outside = [item["uri"] for item in files if "uri" in item and not item["uri"].startswith("data:")]
        sizes = [image_size(self._view(image["bufferView"])) for image in self.content.get("images", []) if "bufferView" in image]
        self.largest_texture = max((max(size) for size in sizes if size), default=0)

    def _triangles(self, mesh: int) -> int:
        total = 0
        for part in self.content["meshes"][mesh]["primitives"]:
            corners = part.get("indices", part["attributes"].get("POSITION"))
            count = self.content["accessors"][corners]["count"]
            mode = part.get("mode", 4)
            total += count // 3 if mode == 4 else max(0, count - 2) if mode in (5, 6) else 0
        return total

    def _view(self, number: int) -> bytes:
        view = self.content["bufferViews"][number]
        start = view.get("byteOffset", 0)
        return self.binary[start : start + view["byteLength"]]


def image_size(data: bytes) -> tuple[int, int] | None:
    """Width and height of a PNG, JPEG or WebP picture."""
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        return struct.unpack(">II", data[16:24])
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP" and len(data) >= 30:
        kind = data[12:16]
        if kind == b"VP8X":
            return int.from_bytes(data[24:27], "little") + 1, int.from_bytes(data[27:30], "little") + 1
        if kind == b"VP8L":
            bits = int.from_bytes(data[21:25], "little")
            return (bits & 0x3FFF) + 1, (bits >> 14 & 0x3FFF) + 1
        if kind == b"VP8 ":
            return struct.unpack("<H", data[26:28])[0] & 0x3FFF, struct.unpack("<H", data[28:30])[0] & 0x3FFF
    if data[:2] == b"\xff\xd8":
        at = 2
        while at + 9 < len(data) and data[at] == 0xFF:
            marker, length = data[at + 1], struct.unpack(">H", data[at + 2 : at + 4])[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[at + 5 : at + 9])
                return width, height
            at += 2 + length
    return None


def check_model_use(repo: Repo, file: File, lesson: schema.Lesson) -> Iterator[Problem]:
    """A lesson shows models that are in the library, with parts and movements that they have."""
    for n, step in enumerate(lesson.steps):
        visual = step.visual
        if not isinstance(visual, schema.Model3D):
            continue
        where = ("steps", n, "visual")
        known = repo.model_files.get(visual.model)
        if known is None or known.model is None:
            message = f"The library has no model assets/models/{visual.model}/.{closest(visual.model, repo.model_files)}"
            yield file.problem((*where, "model"), "model/not-in-library", message)
            continue
        for i, part in enumerate(visual.highlight):
            if part not in known.model.parts:
                message = f"“{visual.model}” has no part “{part}”.{closest(part, known.model.parts)}"
                yield file.problem((*where, "highlight", i), "model/no-such-part", message)
        if visual.animation and visual.animation not in known.model.animations:
            message = f"“{visual.model}” has no animation “{visual.animation}”.{closest(visual.animation, known.model.animations)}"
            yield file.problem((*where, "animation"), "model/no-such-animation", message)
