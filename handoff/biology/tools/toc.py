"""List the subpages of LibreTexts pages from their links: python3 -I toc.py outdir name url [name url ...]"""
import re, sys, subprocess, urllib.parse, concurrent.futures as cf, pathlib
out = pathlib.Path(sys.argv[1]); pairs = list(zip(sys.argv[2::2], sys.argv[3::2]))
def get(p):
    name, url = p
    r = subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0", "--max-time", "60", url], capture_output=True).stdout.decode("utf8", "replace")
    last = [urllib.parse.unquote(u.rstrip("/").split("/")[-1]).replace("_", " ") for u in re.findall(r'href="(https://bio\.libretexts\.org/[^"#?]+)"', r) if u.startswith(url.split("%")[0][:60])]
    lines = sorted({l for l in last if re.match(r"\d", l)}); (out / f"{name}.txt").write_text("\n".join(lines)); return name, len(r), len(lines)
with cf.ThreadPoolExecutor(8) as ex:
    for x in ex.map(get, pairs): print(*x)
