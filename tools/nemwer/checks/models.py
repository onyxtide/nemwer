"""The shared library of 3D models, and how lessons use it."""

from __future__ import annotations

import itertools
import json
import math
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
# the animal of a unit
ANIMAL_POSTER = (1000, 1250)
FEWEST_PARTS = 9  # with the eyes, so that each concept of a unit polishes at least one
VIEWS = (6, 4)  # across and down, on the sheet that lets the living animal turn
LARGEST_TURN = 1_000_000
STAGE = (400, 500)  # one small picture on the sheet that shows how far the stone is polished
STAGES_ACROSS = 6
LARGEST_STAGES = 500_000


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
    folder = repo.model_folder(name)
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
    animal = model.kind == "animal"
    size = ANIMAL_POSTER if animal else POSTER
    yield from _check_picture(file, folder / "poster.webp", size, "The app shows it until the model is loaded.")
    if animal:
        yield from _check_picture(file, folder / "alive.webp", size, "It shows the living animal, which steps out at the end.")
        if (folder / "alive-turn.webp").is_file():
            yield from _check_turn(file, folder / "alive-turn.webp")
        if (folder / "stages.webp").is_file():
            yield from _check_stages(file, len(model.polish), folder / "stages.webp")
    yield from _check_list_to_polish(file, model)


def _check_picture(file: File, path: Path, size: tuple[int, int], why: str) -> Iterator[Problem]:
    here = ("id",)
    if not path.is_file():
        yield file.problem(here, "model/missing-file", f"{path.name} is missing. {why}")
        return
    data = path.read_bytes()
    if image_size(data) != size or not is_transparent(data):
        message = f"{path.name} must be a WebP picture of {size[0]} × {size[1]} pixels with a transparent background."
        yield file.problem(here, "model/poster", message)
    elif len(data) > LARGEST_POSTER:
        yield file.problem(here, "model/heavy", f"{path.name} must stay under {LARGEST_POSTER // 1000} kB.")


def _check_turn(file: File, path: Path) -> Iterator[Problem]:
    """All views of the living animal on one sheet, each in the shape of its poster."""
    data = path.read_bytes()
    (across, down), (wide, high) = VIEWS, image_size(data) or (0, 0)
    fits = wide and wide % across == 0 and high % down == 0 and wide * down * ANIMAL_POSTER[1] == high * across * ANIMAL_POSTER[0]
    if not fits or not is_transparent(data):
        message = f"alive-turn.webp must be a transparent WebP picture with {across * down} views, {across} across and {down} down, each in the shape of the poster."
        yield file.problem(("id",), "model/poster", message)
    elif len(data) > LARGEST_TURN:
        yield file.problem(("id",), "model/heavy", f"alive-turn.webp must stay under {LARGEST_TURN / 1e6:g} MB.")


def _check_stages(file: File, parts: int, path: Path) -> Iterator[Problem]:
    """Raw stone first, then one part more in each picture."""
    data = path.read_bytes()
    pictures = parts + 1
    size = (STAGE[0] * STAGES_ACROSS, STAGE[1] * -(-pictures // STAGES_ACROSS))
    if image_size(data) != size or not is_transparent(data):
        message = (
            f"stages.webp must be a transparent WebP picture of {size[0]} × {size[1]} pixels: {pictures} pictures of "
            f"{STAGE[0]} × {STAGE[1]}, {STAGES_ACROSS} in a row, one more than there are parts in `polish`."
        )
        yield file.problem(("id",), "model/poster", message)
    elif len(data) > LARGEST_STAGES:
        yield file.problem(("id",), "model/heavy", f"stages.webp must stay under {LARGEST_STAGES // 1000} kB.")


def _check_list_to_polish(file: File, model: schema.ModelFile) -> Iterator[Problem]:
    if model.kind != "animal":
        if model.polish:
            yield file.problem(("polish",), "model/polish", "Only a model of the kind “animal” is polished. Leave out `polish`.")
        return
    if len(model.polish) < FEWEST_PARTS:
        message = f"`polish` needs at least {FEWEST_PARTS} parts, the eyes last, because each concept of a unit polishes at least one."
        yield file.problem(("polish",) if model.polish else ("kind",), "model/polish", message)
    for n, part in enumerate(model.polish):
        if part in model.polish[:n]:
            yield file.problem(("polish", n), "model/polish", f"“{part}” is in the list twice.")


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
    yield from _check_parts_to_polish(file, model, scene)


def _check_parts_to_polish(file: File, model: schema.ModelFile, scene: Scene) -> Iterator[Problem]:
    """Each of them is a part of its own, so that the app can paint it without touching the others."""
    painted: dict[int, str] = {}
    for part in dict.fromkeys(model.polish):
        where = ("polish", model.polish.index(part))
        count = scene.parts.count(part)
        if count == 0:
            message = f"model.glb has no part called “{part}”.{closest(part, scene.parts)}"
            yield file.problem(where, "model/no-such-part", message)
            continue
        if count > 1:
            yield file.problem(where, "model/polish", f"model.glb has {count} parts called “{part}”. Give each a name of its own.")
            continue
        pieces = scene.pieces(part)
        if not pieces:
            yield file.problem(where, "model/polish", f"“{part}” is empty in model.glb, so there is nothing to polish.")
        shared = {painted[piece] for piece in pieces if piece in painted}
        if shared:
            message = f"“{part}” and “{min(shared)}” lie inside each other in model.glb, so both would shine at once. Put them side by side."
            yield file.problem(where, "model/polish", message)
        painted.update(dict.fromkeys(pieces, part))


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
        nodes = self.nodes = self.content.get("nodes", [])
        self.parts = [node["name"] for node in nodes if node.get("name")]
        self.animations = [item["name"] for item in self.content.get("animations", []) if item.get("name")]
        self.triangles = sum(self._triangles(node["mesh"]) for node in nodes if "mesh" in node)
        self.packed = [name for name in self.content.get("extensionsRequired", []) if re.search("compression|basisu", name)]
        files = [*self.content.get("images", []), *self.content.get("buffers", [])]
        self.outside = [item["uri"] for item in files if "uri" in item and not item["uri"].startswith("data:")]
        sizes = [image_size(self._view(image["bufferView"])) for image in self.content.get("images", []) if "bufferView" in image]
        self.largest_texture = max((max(size) for size in sizes if size), default=0)

    def pieces(self, name: str) -> set[int]:
        """The nodes with a shape that belong to the part with this name."""
        waiting = [n for n, node in enumerate(self.nodes) if node.get("name") == name]
        found: set[int] = set()
        seen: set[int] = set()
        while waiting:
            n = waiting.pop()
            if n not in seen:
                seen.add(n)
                waiting += self.nodes[n].get("children", [])
                if "mesh" in self.nodes[n]:
                    found.add(n)
        return found

    def view(self) -> dict | None:
        """Where the poster was taken from, so that the model can take its place without a jump.

        `orbit` is how far round and how far down from the top the camera stands, in degrees, and its distance.
        `target` is the point it looks at, the one that is closest to the middle of the model.
        """
        cameras = self.content.get("cameras", [])
        places = self._places()
        found = [(n, cameras[node["camera"]]) for n, node in enumerate(self.nodes) if node.get("name") == "poster" and "camera" in node]
        if not found or found[0][0] not in places or "perspective" not in found[0][1]:
            return None
        here = places[found[0][0]]
        eye = [row[3] for row in here[:3]]
        ahead = [-row[2] for row in here[:3]]
        length = math.hypot(*ahead)
        ahead = [part / length for part in ahead]
        middle = self._middle(places)
        far = sum(way * (there - own) for way, there, own in zip(ahead, middle, eye, strict=True))
        if far <= 0:
            return None
        orbit = [math.degrees(math.atan2(-ahead[0], -ahead[2])), math.degrees(math.acos(max(-1, min(1, -ahead[1])))), far]
        return {
            "orbit": [_short(orbit[0], 2), _short(orbit[1], 2), _short(orbit[2], 3)],
            "target": [_short(own + way * far, 3) for own, way in zip(eye, ahead, strict=True)],
            "field": _short(math.degrees(found[0][1]["perspective"]["yfov"]), 2),
        }

    def _places(self) -> dict[int, list[list[float]]]:
        """Where each node of the scene stands, as a matrix of four rows."""
        children = {child for node in self.nodes for child in node.get("children", [])}
        still = [[float(row == column) for column in range(4)] for row in range(4)]
        waiting = [(n, still) for n in range(len(self.nodes)) if n not in children]
        found: dict[int, list[list[float]]] = {}
        while waiting:
            n, above = waiting.pop()
            if n not in found:
                found[n] = _times(above, _matrix(self.nodes[n]))
                waiting += [(child, found[n]) for child in self.nodes[n].get("children", [])]
        return found

    def _middle(self, places: dict[int, list[list[float]]]) -> list[float]:
        """The middle of the box that the model fits in, before anything in it moves."""
        corners = []
        for n, place in places.items():
            for part in self.content["meshes"][self.nodes[n]["mesh"]]["primitives"] if "mesh" in self.nodes[n] else []:
                shape = self.content["accessors"][part["attributes"]["POSITION"]]
                for corner in itertools.product(*zip(shape["min"], shape["max"], strict=True)):
                    corners.append([sum(a * b for a, b in zip(row, (*corner, 1), strict=True)) for row in place[:3]])
        return [(min(side) + max(side)) / 2 for side in zip(*corners, strict=True)] if corners else [0, 0, 0]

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


def _short(value: float, digits: int) -> float:
    return round(value, digits) + 0.0  # never -0.0


def _times(one: list[list[float]], other: list[list[float]]) -> list[list[float]]:
    return [[sum(row[k] * other[k][column] for k in range(4)) for column in range(4)] for row in one]


def _matrix(node: dict) -> list[list[float]]:
    """How a node of a GLB file is moved, turned and stretched, as a matrix of four rows."""
    if "matrix" in node:
        return [node["matrix"][row::4] for row in range(4)]
    (x, y, z, w), scale = node.get("rotation", (0, 0, 0, 1)), node.get("scale", (1, 1, 1))
    turn = [
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
    ]
    rows = [[part * size for part, size in zip(row, scale, strict=True)] for row in turn]
    return [[*row, move] for row, move in zip(rows, node.get("translation", (0, 0, 0)), strict=True)] + [[0, 0, 0, 1]]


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


def is_transparent(data: bytes) -> bool:
    """Whether a WebP picture can be seen through."""
    if data[12:16] == b"VP8X":
        return bool(data[20] & 0x10)
    return data[12:16] == b"VP8L" and bool(int.from_bytes(data[21:25], "little") >> 28 & 1)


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
