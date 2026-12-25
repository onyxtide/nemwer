"""A 3D model from the library is small, complete, credited and described in words."""

import json
import struct
import zlib

import pytest

from nemwer.checks import check_models
from nemwer.checks.models import Scene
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


# what the animal of a unit has besides: its parts, in the order in which they are polished
POLISH = ["feet", "legs", "tail", "back", "wings", "belly", "neck", "beak", "eyes"]
ANIMAL = {"kind": "animal", "polish": POLISH, "parts": {}, "animations": {}}


def png(width: int, height: int) -> bytes:
    def chunk(name: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))

    head = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head) + chunk(b"IEND", b"")


def webp(width: int, height: int, transparent: bool = True, padding: int = 0) -> bytes:
    size = (width - 1).to_bytes(3, "little") + (height - 1).to_bytes(3, "little")
    body = b"WEBPVP8X" + struct.pack("<I", 10) + (b"\x10\0\0\0" if transparent else b"\0\0\0\0") + size + b"\0" * padding
    return b"RIFF" + struct.pack("<I", len(body)) + body


def glb(nodes=("bird", "beak"), animations=("nod",), triangles=100, texture=512, uri=None, padding=0, needs=()) -> bytes:
    """The smallest file that has the right shape: the checks read its table of contents."""
    image = png(texture, texture)
    content = {
        "asset": {"version": "2.0"},
        "nodes": [{"name": node, "mesh": 0} if isinstance(node, str) else node for node in nodes],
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


@pytest.mark.parametrize("poster", [webp(700, 560), webp(1400, 1120, transparent=False), b"not a picture"])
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


# --- the animal of a unit ---


@pytest.fixture
def animal(library):
    """The ibis as the animal of a unit: it is polished part by part, and comes alive at the end."""

    def save(model=None, file=None, poster=None, **pictures):
        library(model={**ANIMAL, **(model or {})}, file=file or glb(nodes=POLISH, animations=()), poster=poster or webp(1000, 1250))
        for name, content in {"alive.webp": webp(1000, 1250), **{f"{name}.webp": content for name, content in pictures.items()}}.items():
            (library.folder / name).write_bytes(content)

    save.rules = library.rules
    save.folder = library.folder
    save()
    return save


def test_an_animal_without_problems(animal):
    assert animal.rules() == []


def test_an_animal_needs_its_living_picture(animal):
    (animal.folder / "alive.webp").unlink()
    assert animal.rules() == ["model/missing-file"]


@pytest.mark.parametrize(
    ("poster", "alive"),
    [
        (webp(1400, 1120), webp(1000, 1250)),
        (webp(1000, 1250), webp(1400, 1120)),
        (webp(1000, 1250), webp(1000, 1250, transparent=False)),
        (webp(1000, 1250), b"not a picture"),
    ],
)
def test_stone_and_animal_stand_in_the_same_picture(animal, poster, alive):
    """The living animal appears exactly where the stone was, in front of any background."""
    animal(poster=poster, alive=alive)
    assert animal.rules() == ["model/poster"]


def test_the_living_animal_can_turn(animal):
    turn = {"alive-turn": webp(2400, 2000)}
    animal(**turn)
    assert animal.rules() == []
    for wrong, rule in [
        (webp(2000, 2400), "model/poster"),
        (webp(2400, 2000, transparent=False), "model/poster"),
        (webp(2400, 2000, padding=1_000_000), "model/heavy"),
    ]:
        animal(**{"alive-turn": wrong})
        assert animal.rules() == [rule]


def test_small_pictures_show_how_far_the_stone_is_polished(animal):
    """From raw stone to fully polished: one picture more than the nine parts, six in a row."""
    animal(stages=webp(2400, 1000))
    assert animal.rules() == []
    for wrong, rule in [
        (webp(2400, 500), "model/poster"),
        (webp(4000, 500), "model/poster"),
        (webp(2400, 1000, transparent=False), "model/poster"),
        (webp(2400, 1000, padding=500_000), "model/heavy"),
    ]:
        animal(stages=wrong)
        assert animal.rules() == [rule]


def test_the_message_says_how_large_the_sheet_of_stages_must_be(animal, small):
    animal(stages=webp(2400, 500))
    small.save()
    found = [p.message for p in check_models(Repo(small.root)) if p.level == "error"]
    assert len(found) == 1 and "2400 × 1000" in found[0] and "10 pictures" in found[0]


@pytest.mark.parametrize(
    ("polish", "words"),
    [
        (POLISH[1:], "at least 9"),
        ([*POLISH, "legs"], "“legs” is in the list twice"),
        ([], "at least 9"),
    ],
)
def test_the_list_of_parts_to_polish(animal, small, polish, words):
    animal(model={"polish": polish})
    small.save()
    found = [p for p in check_models(Repo(small.root)) if p.level == "error"]
    assert [p.rule for p in found] == ["model/polish"] and words in found[0].message


def test_only_an_animal_is_polished(library):
    library(model={"polish": ["bird"]})
    assert library.rules() == ["model/polish"]


@pytest.mark.parametrize(
    ("nodes", "rule"),
    [
        # there is no such part
        (POLISH[:-1], "model/no-such-part"),
        # two parts have this name
        ([*POLISH, "eyes"], "model/polish"),
        # the part is an empty place, where nothing can shine
        ([*POLISH[:-1], {"name": "eyes"}], "model/polish"),
        # one part lies inside another, so both would shine at once
        ([*POLISH[:-1], {"name": "eyes", "mesh": 0, "children": [0]}], "model/polish"),
    ],
)
def test_each_part_to_polish_is_a_part_of_its_own(animal, nodes, rule):
    animal(file=glb(nodes=nodes, animations=()))
    assert animal.rules() == [rule]


def test_a_part_can_be_made_of_several_pieces(animal):
    pieces = [*POLISH[:-1], {"name": "eyes", "children": [9, 10]}, {"name": "left", "mesh": 0}, {"name": "right", "mesh": 0}]
    animal(file=glb(nodes=pieces, animations=()))
    assert animal.rules() == []


def seen_from(place, turn, angle=0.6, name="poster") -> bytes:
    """Two pieces between 0 and 2, and the camera that took the poster."""
    data = glb(nodes=("bird", {"name": "far", "children": [2], "translation": [1, 0, 0]}, {"name": "beak", "mesh": 0, "translation": [0, 1, 1]}, {"name": name, "camera": 0, "translation": place, "rotation": turn}))
    size = struct.unpack_from("<I", data, 12)[0]
    content = json.loads(data[20 : 20 + size])
    content["cameras"] = [{"type": "perspective", "name": name, "perspective": {"yfov": angle, "aspectRatio": 1.25}}]
    content["accessors"][0] |= {"min": [0, 0, 0], "max": [1, 1, 1]}
    text = json.dumps(content).encode()
    text += b" " * (-len(text) % 4)
    body = struct.pack("<I4s", len(text), b"JSON") + text + data[20 + size :]
    return struct.pack("<4sII", b"glTF", 2, 12 + len(body)) + body


def test_the_view_of_the_poster_comes_from_the_file():
    # straight in front of the middle, 10 away, a little to the side of it
    assert Scene(seen_from([1.2, 1, 11], [0, 0, 0, 1])).view() == {"orbit": [0, 90, 10], "target": [1.2, 1, 1], "field": 34.38}
    # from the right, with the camera turned towards it by 90 degrees
    assert Scene(seen_from([9, 1, 1], [0, 0.5**0.5, 0, 0.5**0.5])).view() == {"orbit": [90, 90, 8], "target": [1, 1, 1], "field": 34.38}
    # from above at 45 degrees: the camera looks down
    from_above = Scene(seen_from([1, 6, 6], [-0.3826834, 0, 0, 0.9238795])).view()
    assert from_above == {"orbit": [0, 45, 7.071], "target": [1, 1, 1], "field": 34.38}


def test_a_file_without_that_camera_has_no_view():
    assert Scene(glb()).view() is None
    assert Scene(seen_from([0, 0, 9], [0, 0, 0, 1], name="other")).view() is None
