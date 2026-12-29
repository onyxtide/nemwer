"""Plays a lesson in a real browser. Needs Playwright, which cloud sessions have and a plain computer may not."""

import json
import struct
import subprocess

import pytest

from nemwer.preview import PLAYER, preview
from nemwer.repo import Repo

from test_docs import with_all_types
from test_models import MODEL, webp


@pytest.fixture(scope="module", autouse=True)
def browser():
    if subprocess.run(["node", "-e", "require('playwright')"], capture_output=True, check=False).returncode:
        pytest.skip("Playwright is not installed")


def look(small, tmp_path, head: str = "") -> dict:
    small.save()
    page = tmp_path / "page.html"
    page.write_text(preview(Repo(small.root), "physics/drop-a-stone").replace("<title>", f"{head}<title>"), encoding="utf-8")
    done = subprocess.run(
        ["node", str(PLAYER / "look.cjs"), str(page), str(tmp_path / "pictures")], capture_output=True, text=True, check=False
    )
    assert done.returncode == 0, done.stderr + done.stdout
    return json.loads(done.stdout)


def triangle() -> bytes:
    """A 3D model that a browser can open: one triangle that slides to the side."""
    corners = struct.pack("<9f", 0, 0, 0, 1, 0, 0, 0, 1, 0)
    binary = corners + struct.pack("<3H2x", 0, 1, 2) + struct.pack("<2f", 0, 1) + struct.pack("<6f", 0, 0, 0, 1, 0, 0)
    places = [(0, 36), (36, 6), (44, 8), (52, 24)]
    content = {
        "asset": {"version": "2.0"},
        "scene": 0,
        "scenes": [{"nodes": [0, 1]}],
        "nodes": [{"name": "bird", "mesh": 0}, {"name": "beak", "mesh": 0}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1}]}],
        "accessors": [
            {"bufferView": 0, "componentType": 5126, "count": 3, "type": "VEC3", "min": [0, 0, 0], "max": [1, 1, 0]},
            {"bufferView": 1, "componentType": 5123, "count": 3, "type": "SCALAR"},
            {"bufferView": 2, "componentType": 5126, "count": 2, "type": "SCALAR", "min": [0], "max": [1]},
            {"bufferView": 3, "componentType": 5126, "count": 2, "type": "VEC3"},
        ],
        "animations": [
            {
                "name": "nod",
                "samplers": [{"input": 2, "output": 3}],
                "channels": [{"sampler": 0, "target": {"node": 1, "path": "translation"}}],
            }
        ],
        "bufferViews": [{"buffer": 0, "byteOffset": start, "byteLength": length} for start, length in places],
        "buffers": [{"byteLength": len(binary)}],
    }
    text = json.dumps(content).encode()
    text += b" " * (-len(text) % 4)
    body = struct.pack("<I4s", len(text), b"JSON") + text + struct.pack("<I4s", len(binary), b"BIN\0") + binary
    return struct.pack("<4sII", b"glTF", 2, 12 + len(body)) + body


def with_a_model(small, file: bytes) -> None:
    folder = small.root / "assets" / "models" / "blue-ibis"
    folder.mkdir(parents=True)
    (folder / "model.yaml").write_text(json.dumps({**MODEL, "not_to_scale": "A real one is 60 cm tall."}))
    (folder / "model.glb").write_bytes(file)
    (folder / "poster.webp").write_bytes(webp(1400, 1120))
    small.lesson["steps"] = small.lesson["steps"][:1]
    small.step("look-down")["visual"] = {"type": "model", "model": "blue-ibis", "animation": "nod", "caption": "The ibis nods."}


def test_a_3d_model_opens_in_the_browser(small, tmp_path):
    with_a_model(small, triangle())
    seen = look(small, tmp_path)
    assert seen["steps"][0]["model"] == "opened"
    assert seen["steps"][0]["moved"] <= 1, "the model is as large as its picture, so the page stays where it is"
    # the poster of the tests is only the head of a picture, so the browser can't draw it
    assert all("poster" in problem or "image" in problem for problem in seen["problems"])


def ask_the_page(small, tmp_path, question: str) -> object:
    """Opens the lesson on a phone in light mode and returns what a piece of JavaScript finds there."""
    small.save()
    page = tmp_path / "page.html"
    page.write_text(preview(Repo(small.root), "physics/drop-a-stone"), encoding="utf-8")
    script = """
    const { chromium } = require("playwright");
    (async () => {
      const browser = await chromium.launch();
      const page = await browser.newPage({ viewport: { width: 390, height: 800 }, colorScheme: "light" });
      await page.goto(`file://${process.argv[1]}`);
      console.log(JSON.stringify(await page.evaluate(process.argv[2])));
      await browser.close();
    })();
    """
    done = subprocess.run(["node", "-e", script, str(page), question], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)


def test_the_page_opens_dark_and_light_is_one_tap_away(small, tmp_path):
    question = """(() => {
      const ground = () => getComputedStyle(document.body).backgroundColor;
      const seen = [ground()];
      for (let n = 0; n < 2; n++) {
        document.getElementById("look").click();
        seen.push(ground());
      }
      return seen;
    })()"""
    dark, light = "rgb(11, 23, 48)", "rgb(255, 255, 255)"
    assert ask_the_page(small, tmp_path, question) == [dark, light, dark]
    # a viewer around the page may write its own theme on it, and Nemwer still opens dark
    framed = question.replace("const seen", 'document.documentElement.dataset.theme = "light"; const seen')
    assert ask_the_page(small, tmp_path, framed) == [dark, light, dark]


def test_credit_lines_stay_word_for_word_on_every_screen(small, tmp_path):
    line = "Download for free at https://example.org/open-book"
    small.lesson["adapted_from"][0]["credit_line"] = line
    small.step("look-down")["visual"]["credit"] = {
        "source": "share-alike-course",
        "changes": "Redrawn in our colours.",
        "credit_line": "Sky Pictures / A. Watcher",
    }
    question = """[...document.querySelectorAll("#steps button")].map((button) => {
      button.click();
      return [...document.querySelectorAll("main .credit")].map((one) => one.textContent);
    })"""
    screens = ask_the_page(small, tmp_path, question)
    assert len(screens) == len(small.lesson["steps"]) + 1
    assert screens[0] == ["Share Alike Course. Redrawn in our colours. Sky Pictures / A. Watcher", line]
    assert all(screen == [line] for screen in screens[1:])


def test_the_words_in_a_drawing_keep_their_own_colour_and_size(small, tmp_path):
    drawing = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 280"><text x="9" y="99" font-size="20" fill="var(--nw-on-gold, #0B1730)">Dust</text></svg>'
    small.figure("dust.svg", drawing)
    small.step("look-down")["visual"] = {"type": "image", "file": "figures/dust.svg", "alt": "A grain of dust."}
    found = ask_the_page(small, tmp_path, "(({ fill, fontSize }) => [fill, fontSize])(getComputedStyle(document.querySelector('figure text')))")
    assert found == ["rgb(11, 23, 48)", "20px"]


def test_a_3d_model_comes_into_view_when_it_opens(small, tmp_path):
    with_a_model(small, triangle())
    groups = [{"name": name, "items": [{"text": f"{name} {n}", "say": "Yes."} for n in range(5)]} for name in ("Fast", "Slow")]
    small.step("look-down").update(about="speed", exercise={"type": "sort", "ask": "Sort these.", "hints": ["Read them."], "groups": groups})
    place = """(async () => {
      const button = [...document.querySelectorAll("button")].find((one) => one.textContent === "Turn it in 3D");
      button.scrollIntoView({ block: "start" });
      button.click();
      await new Promise(requestAnimationFrame);
      return document.querySelector("model-viewer").getBoundingClientRect().top;
    })()"""
    assert ask_the_page(small, tmp_path, place) >= 0, "a model above the edge of the screen would only load once somebody scrolls up"


def test_a_3d_model_opens_where_data_addresses_are_blocked(small, tmp_path):
    """Sandboxed iframe hosts that preview HTML pages often allow blob: addresses in CSP connect-src while blocking data: addresses."""
    with_a_model(small, triangle())
    rule = '<meta http-equiv="Content-Security-Policy" content="connect-src blob:">'
    seen = look(small, tmp_path, rule)
    assert seen["steps"][0]["model"] == "opened" and not seen["problems"]


def test_a_3d_model_that_no_browser_can_open(small, tmp_path):
    with_a_model(small, triangle()[:-40])
    assert look(small, tmp_path)["steps"][0]["model"] == "failed"


def test_every_type_can_be_solved_in_the_browser(small, tmp_path):
    with_all_types(small)
    seen = look(small, tmp_path)
    assert [step["right"] for step in seen["steps"] if step["type"]] == [True] * 10
    assert not seen["problems"]
    assert all(not step["sticks_out"] and not step["small"] for step in seen["steps"])
    assert [step["step"] for step in seen["steps"] if step["changing"]] == [], "a picture of a button that still changes shows the wrong colour"
    assert len(list((tmp_path / "pictures").glob("*.png"))) == len(seen["pictures"]) >= 3
