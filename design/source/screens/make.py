"""Writes every page in design/screens/pages again, and the list in index.html.

    pip install numpy pillow
    python make.py
"""

import html
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
PAGES = HERE / "../../screens/pages"
SCRIPTS = ("p_app", "p_lesson", "p_more", "p_profile", "p_ex", "p_web", "p_blocks", "progress_patch")
STYLE = """body{margin:0;padding:40px 24px 80px;max-width:1080px;margin-inline:auto;background:#0B1730;color:#F3EBDD;font:17px/26px Commissioner,system-ui,sans-serif}
h1{font-size:32px;line-height:38px}h2{margin:44px 0 4px;font-size:22px}h3{margin:20px 0 4px;font-size:16px;color:#AAB9D2}
ul{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px}a{color:#6DB3F7}
li a{display:block;padding:11px 16px;border-radius:16px;background:#14264A;text-decoration:none}"""


def index():
    sys.path.insert(0, str(HERE))
    import build

    out = []
    for page, name, rows in build.PAGES:
        rows = [("The first visit", ["WebHome" + ("Day" if page == "webday" else "")])] + rows if page.startswith("web") else rows
        out.append(f"<h2>{html.escape(name)}</h2>")
        for head, names in rows:
            links = "".join(f'<li><a href="{n}.dc.html">{html.escape(build.title(n))}</a></li>' for n in names if (PAGES / f"{n}.dc.html").exists())
            out.append((f"<h3>{html.escape(head)}</h3>" if head else "") + f"<ul>{links}</ul>")
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>The screens of Nemwer</title>
<style>{STYLE}</style>
<h1>The screens of Nemwer</h1>
<p>Every screen of the app and the website, ready to try out. Phone screens are 390 by 844 pixels, pages of the website start at 1280 pixels and fit any width. The links between the screens work.</p>
{chr(10).join(out)}
</html>
"""


if __name__ == "__main__":
    os.chdir(HERE)
    for script in SCRIPTS:
        subprocess.run([sys.executable, f"{script}.py"], check=True)
    (PAGES / "index.html").write_text(index())
    print(len(list(PAGES.glob("*.dc.html"))), "pages")
