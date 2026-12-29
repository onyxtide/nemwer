"""One file that plays a lesson in any browser, without a server and without the network."""

import json
import re
import subprocess

from nemwer.preview import preview
from nemwer.repo import Repo

from test_models import MODEL, glb, webp


def made(small) -> str:
    small.save()
    return preview(Repo(small.root), "physics/drop-a-stone")


def test_everything_is_inside(small):
    page = made(small)
    assert "<title>Drop a stone" in page
    data = json.loads(re.search(r'<script type="application/json" id="lesson">(.*?)</script>', page, re.DOTALL)[1])
    assert data["lesson"]["id"] == "physics/drop-a-stone"
    picture = data["lesson"]["steps"][0]["visual"]["file"]
    assert data["files"][picture].startswith("<svg")
    # nothing is loaded from elsewhere: links to sources are the only addresses
    assert not re.search(r'<(script|link|img|iframe)[^>]+(src|href)="https?:', page)
    assert "import " not in re.search(r"<script>(.*?)</script>", page, re.DOTALL)[1].split("//", 1)[0]


def test_the_script_is_whole(small, tmp_path):
    script = re.search(r"<script>(.*?)</script>", made(small), re.DOTALL)[1]
    path = tmp_path / "script.js"
    path.write_text(script)
    done = subprocess.run(["node", "--check", str(path)], capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stderr


def test_a_text_cannot_end_the_data_early(small):
    small.step("how-far")["title"] = "A </script> title"
    page = made(small)
    assert "A </script> title" not in page
    assert "A <\\/script> title" in page


def test_a_model_and_its_viewer_come_along_only_when_needed(small):
    assert "customElements.define" not in made(small)
    folder = small.root / "assets" / "models" / "blue-ibis"
    folder.mkdir(parents=True)
    (folder / "model.yaml").write_text(json.dumps(MODEL))
    (folder / "model.glb").write_bytes(glb())
    (folder / "poster.webp").write_bytes(webp(1400, 1120))
    small.step("in-order")["visual"] = {"type": "model", "model": "blue-ibis"}
    page = made(small)
    assert "customElements.define" in page
    assert "data:image/vnd.radiance;base64," in page
    assert "data:model/gltf-binary;base64," in page and "data:image/webp;base64," in page
