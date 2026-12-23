"""A 3D model from the library is small, complete, credited and described in words."""

import json
import struct
import zlib

import pytest

from nemwer.checks import check_models
from nemwer.repo import Repo

from conftest import write_yaml

MODEL = {
    "format": "model/1",
    "id": "blue-ibis",
    "title": "The ibis",
    "kind": "character",
    "alt": "A blue glazed ibis with a gold beak, standing on one leg.",
    "parts": {"bird": "The ibis", "beak": "Its gold beak"},
    "animations": {"nod": "The ibis nods"},
    "licence": "CC-BY-SA-4.0",
    "made_by": "Nemwer",
    "made_with": "Blender",
}


def png(width: int, height: int) -> bytes:
    def chunk(name: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))

    head = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head) + chunk(b"IEND", b"")


def webp(width: int, height: int) -> bytes:
    size = (width - 1).to_bytes(3, "little") + (height - 1).to_bytes(3, "little")
    body = b"WEBPVP8X" + struct.pack("<I", 10) + b"\x10\0\0\0" + size
    return b"RIFF" + struct.pack("<I", len(body)) + body


def glb(nodes=("bird", "beak"), animations=("nod",), triangles=100, texture=512, uri=None, padding=0, needs=()) -> bytes:
    """The smallest file that has the right shape: the checks read its table of contents."""
    image = png(texture, texture)
    content = {
        "asset": {"version": "2.0"},
        "nodes": [{"name": name, "mesh": 0} for name in nodes],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1}]}],
        "accessors": [{"count": 3 * triangles, "type": "VEC3"}, {"count": 3 * triangles, "type": "SCALAR"}],
        "animations": [{"name": name} for name in animations],
        "images": [{"uri": uri} if uri else {"mimeType": "image/png", "bufferView": 0}],
        "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": len(image)}],
        "buffers": [{"byteLength": len(image) + padding}],
        "extensionsRequired": list(needs),
    }
    text = json.dumps(content).encode()
    text += b" " * (-len(text) % 4)
    binary = image + b"\0" * padding
    binary += b"\0" * (-len(binary) % 4)
    body = struct.pack("<I4s", len(text), b"JSON") + text + struct.pack("<I4s", len(binary), b"BIN\0") + binary
    return struct.pack("<4sII", b"glTF", 2, 12 + len(body)) + body


@pytest.fixture
def library(small):
    folder = small.root / "assets" / "models" / "blue-ibis"

    def save(model=None, file=None, poster=None):
        write_yaml(folder / "model.yaml", {**MODEL, **(model or {})})
        (folder / "model.glb").write_bytes(file or glb())
        (folder / "poster.webp").write_bytes(poster or webp(1400, 1120))

    def rules(level="error"):
        small.save()
        return [p.rule for p in check_models(Repo(small.root)) if p.level == level]

    save.rules = rules
    save.folder = folder
    save()
    return save


def test_a_model_without_problems(library):
    assert library.rules() == []


def test_the_folder_and_the_id_must_match(library):
    library(model={"id": "red-ibis"})
    assert library.rules() == ["model/folder"]


@pytest.mark.parametrize("name", ["model.glb", "poster.webp"])
def test_a_missing_file(library, name):
    (library.folder / name).unlink()
    assert library.rules() == ["model/missing-file"]


@pytest.mark.parametrize(
    ("file", "rule"),
    [
        (b"not a model", "model/broken"),
        (glb(triangles=30_000), "model/triangles"),
        (glb(texture=2048), "model/texture"),
        (glb(uri="https://example.org/skin.png"), "model/outside-file"),
        (glb(padding=2_100_000), "model/heavy"),
        (glb(needs=["KHR_draco_mesh_compression"]), "model/compressed"),
        (glb(needs=["KHR_materials_unlit", "KHR_texture_basisu"]), "model/compressed"),
        (glb(nodes=("bird",)), "model/no-such-part"),
        (glb(animations=()), "model/no-such-animation"),
    ],
)
def test_slips_in_the_file(library, file, rule):
    library(file=file)
    assert library.rules() == [rule]


def test_triangles_count_for_every_copy_of_a_mesh(library):
    # one mesh of 20,000 triangles that is shown three times
    library(file=glb(nodes=("bird", "beak", "tail"), triangles=20_000))
    assert library.rules() == ["model/triangles"]


@pytest.mark.parametrize("poster", [webp(700, 560), b"not a picture"])
def test_the_poster(library, poster):
    library(poster=poster)
    assert library.rules() == ["model/poster"]


def test_a_scientific_model_names_the_sources_of_its_shape(library):
    library(model={"kind": "scientific"})
    assert library.rules() == ["model/no-sources"]
    library(model={"kind": "scientific", "sources": ["no-such-book"]})
    assert library.rules() == ["source/unknown"]
    library(model={"kind": "scientific", "sources": ["open-book"]})
    assert library.rules() == []


def test_the_note_about_its_scale_is_plain_words(library):
    library(model={"not_to_scale": "A real one is 60 cm tall."})
    assert library.rules() == []
    library(model={"not_to_scale": "A real one is $6 \\times 10^{-1}$ m tall."})
    assert library.rules() == ["text/plain"]


def test_a_lesson_shows_a_model(library, small):
    visual = {"type": "model", "model": "blue-ibis", "highlight": ["beak"], "animation": "nod"}
    small.step("in-order")["visual"] = visual
    assert small.rules() == []


@pytest.mark.parametrize(
    ("change", "rule"),
    [
        ({"model": "blue-ibex"}, "model/not-in-library"),
        ({"highlight": ["wing"]}, "model/no-such-part"),
        ({"animation": "fly"}, "model/no-such-animation"),
    ],
)
def test_slips_when_a_lesson_shows_a_model(library, small, change, rule):
    small.step("in-order")["visual"] = {"type": "model", "model": "blue-ibis", **change}
    assert small.rules() == [rule]
