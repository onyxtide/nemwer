"""python3 -I find.py <regex> [books] [per-book] [width]: places in the downloaded textbooks, with their page."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent / "src"
BOOKS = {"oog": "oog", "kimball": "kimball", "bergtrom": "bergtrom_lt", "nhgri": "nhgri", "paro": "paro", "coop": "coop/tex/popgen-notes-1.2/Chapters"}
pattern = re.compile(sys.argv[1], re.I)
books = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] != "all" else list(BOOKS)
most = int(sys.argv[3]) if len(sys.argv) > 3 else 4
width = int(sys.argv[4]) if len(sys.argv) > 4 else 220
for book in books:
    shown = 0
    for path in sorted((ROOT / BOOKS[book]).rglob("*")):
        if not path.is_file() or path.suffix not in (".txt", ".tex", ".md", ".html"): continue
        flat = re.sub(r"\s+", " ", path.read_text(encoding="utf-8", errors="replace"))
        last = -1
        for m in pattern.finditer(flat):
            if m.start() < last: continue
            s, e = max(0, m.start() - width), min(len(flat), m.end() + width); last = e
            print(f"[{book}/{path.name}] …{flat[s:e]}…\n"); shown += 1
            if shown >= most: break
        if shown >= most: break
