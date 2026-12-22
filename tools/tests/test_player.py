"""Plays a lesson in a real browser. Needs Playwright, which cloud sessions have and a plain computer may not."""

import json
import subprocess

import pytest

from nemwer.preview import PLAYER, preview
from nemwer.repo import Repo

from test_docs import with_all_types


@pytest.fixture(scope="module", autouse=True)
def browser():
    if subprocess.run(["node", "-e", "require('playwright')"], capture_output=True, check=False).returncode:
        pytest.skip("Playwright is not installed")


def test_every_type_can_be_solved_in_the_browser(small, tmp_path):
    with_all_types(small)
    small.save()
    page = tmp_path / "page.html"
    page.write_text(preview(Repo(small.root), "physics/drop-a-stone"), encoding="utf-8")
    done = subprocess.run(
        ["node", str(PLAYER / "look.cjs"), str(page), str(tmp_path / "pictures")], capture_output=True, text=True, check=False
    )
    assert done.returncode == 0, done.stderr + done.stdout
    seen = json.loads(done.stdout)
    assert [step["right"] for step in seen["steps"] if step["type"]] == [True] * 10
    assert not seen["problems"]
    assert all(not step["sticks_out"] and not step["small"] for step in seen["steps"])
    assert len(list((tmp_path / "pictures").glob("*.png"))) == len(seen["pictures"]) >= 3
