"""Plain text of a web page: python3 -I web.py URL [regex] [width] [outfile]"""
import re, sys, subprocess, html
url = sys.argv[1]; pat = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else None; w = int(sys.argv[3]) if len(sys.argv) > 3 else 300
r = subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36", "--max-time", "90", "-w", "\n%{http_code} %{url_effective}", url], capture_output=True).stdout.decode("utf8", "replace")
x, _, code = r.rpartition("\n"); print("HTTP", code, "| length", len(x))
x = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", x)
x = re.sub(r"(?i)</(p|div|li|h\d|tr|br|section)>|<br\s*/?>", "\n", x)
t = html.unescape(re.sub(r"<[^>]+>", " ", x)); t = re.sub(r"[ \t\xa0]+", " ", t); t = re.sub(r"\n\s*\n+", "\n", t)
if len(sys.argv) > 4: open(sys.argv[4], "w").write(t)
if pat:
    last = -1
    for m in re.finditer(pat, t, re.I):
        if m.start() < last: continue
        s = max(0, m.start() - w); e = min(len(t), m.end() + w); last = e
        print("...", t[s:e].replace("\n", " / "), "...\n")
else: print(t[:12000])
