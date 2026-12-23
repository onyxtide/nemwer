"""Text of a PMC article (kept in build/biology/src): python3 -I pmc.py PMC123 [regex] [width] [max]"""
import re, sys, subprocess, html, os, time
here = os.path.dirname(os.path.abspath(__file__)); src = os.path.join(here, "..", "..", "..", "build", "biology", "src"); os.makedirs(src, exist_ok=True)
pid = sys.argv[1]; pat = sys.argv[2] if len(sys.argv) > 2 else None
w = int(sys.argv[3]) if len(sys.argv) > 3 else 300; mx = int(sys.argv[4]) if len(sys.argv) > 4 else 12
path = os.path.join(src, pid + ".txt")
def get(url):
    return subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36", "--max-time", "90", url], capture_output=True).stdout.decode("utf8", "replace")
def plain(x):
    x = re.sub(r"(?is)<(script|style|noscript|nav|header|footer).*?</\1>", " ", x)
    x = re.sub(r"(?i)</(p|div|li|h\d|tr|section|sec|title|caption|article-title|ref|abstract)>|<br\s*/?>", "\n", x)
    t = html.unescape(re.sub(r"<[^>]+>", " ", x)); t = re.sub(r"[ \t\xa0]+", " ", t); return re.sub(r"\n\s*\n+", "\n", t)
if not os.path.exists(path):
    t = ""
    for go in range(3):
        x = get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pid[3:]}&rettype=xml")
        if "<body" in x: t = plain(x); break
        x = get(f"https://pmc.ncbi.nlm.nih.gov/articles/{pid}/")
        if len(x) > 20000 and "Checking your browser" not in x[:6000]: t = plain(x); break
        time.sleep(4)
    if len(t) > 1500: open(path, "w").write(t)
    else: print(pid, "NOT READABLE"); sys.exit()
t = open(path).read()
lic = re.search(r"[^\n]*(creative ?commons|public domain|all rights reserved)[^\n]*", t, re.I)
print(pid, "| LICENCE:", lic.group(0).strip()[:200] if lic else "none found", "| length", len(t))
if pat:
    last = -1; n = 0
    for m in re.finditer(pat, t, re.I):
        if m.start() < last: continue
        s = max(0, m.start() - w); e = min(len(t), m.end() + w); last = e; n += 1
        print("...", t[s:e].replace("\n", " / "), "...\n")
        if n >= mx: break
else: print(t[:15000])
