"""Download a LibreTexts book page by page and keep the text of each page."""
import re, sys, html, os, time, urllib.parse, subprocess
from concurrent.futures import ThreadPoolExecutor
root, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
def get(url):
    for n in range(4):
        r = subprocess.run(["curl","-sL","-m","60","--compressed",url],capture_output=True)
        t = r.stdout.decode("utf8","replace")
        if len(t) > 5000: return t
        time.sleep(2*(n+1))
    return t
def links(t, base):
    found = re.findall(r'href="(https://bio\.libretexts\.org/[^"#?]*)"', t)
    return [html.unescape(l) for l in dict.fromkeys(found) if urllib.parse.unquote(html.unescape(l)).startswith(urllib.parse.unquote(base)+"/")]
def text(t):
    m = re.search(r'<section class="mt-content-container">(.*?)</section>\s*(?:<footer|</article|<div class="mt-)', t, re.S) or re.search(r'<section class="mt-content-container">(.*)', t, re.S)
    b = m.group(1) if m else t
    b = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', b, flags=re.S)
    b = re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r' [IMG: \1] ', b)
    b = re.sub(r'</?(p|div|h\d|li|tr|br|table|figure|figcaption)[^>]*>', '\n', b)
    b = re.sub(r'<[^>]+>', '', b)
    b = html.unescape(b)
    b = re.sub(r'[ \t\xa0]+', ' ', b)
    b = re.sub(r'\n\s*\n+', '\n', b)
    return b.strip()
seen, todo = set(), [root]
pages = {}
while todo:
    with ThreadPoolExecutor(6) as pool:
        got = list(pool.map(get, todo))
    nxt = []
    for u, t in zip(todo, got):
        seen.add(u); pages[u] = t
        for l in links(t, root if u==root else u):
            if l not in seen and l not in nxt: nxt.append(l)
    todo = [l for l in nxt if 'Front_Matter' not in l and 'Back_Matter' not in l]
    print(len(pages), 'pages,', len(todo), 'to do', flush=True)
base = urllib.parse.unquote(root)
for u, t in sorted(pages.items()):
    name = urllib.parse.unquote(u)[len(base):].strip('/').replace('/', '__') or 'index'
    with open(os.path.join(out, name[:180]+'.txt'), 'w') as f:
        f.write(u + '\n\n' + text(t))
