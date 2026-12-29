"""Small helpers for the drawings of the quantum computing lessons."""
from pathlib import Path

C = dict(ink="#0B1730", soft="#4A5872", line="#C3D0E0", ground="#FFFFFF", wash="#E3EEFA", blue="#2F7FD6",
         gold="#E0A02C", night="#0B1730", ember="#C2452D", leaf="#0F8A73", violet="#7656C9")
NAME = dict(soft="ink-soft", night="on-gold")
ROOT = Path("/home/user/nemwer/lessons/quantum-computing")

def c(name):
    return f"var(--nw-{NAME.get(name, name)}, {C[name]})"

def text(x, y, words, size=14, colour="ink", anchor="middle", weight=None):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"{w} fill="{c(colour)}">{words}</text>'

def save(lesson, name, title, body):
    folder = ROOT / lesson / "figures"
    folder.mkdir(parents=True, exist_ok=True)
    out = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 280" font-family="system-ui, sans-serif" font-size="14">\n'
           f"  <title>{title}</title>\n" + "\n".join("  " + line for line in body if line) + "\n</svg>\n")
    (folder / f"{name}.svg").write_text(out)

def lamp(x, y, on, s=1.0):
    """A hanging lamp, x and y are the middle of the bulb. Lit lamps have rays, so colour is not the only sign."""
    g = [f'<g transform="translate({x} {y}) scale({s})">']
    g.append(f'<path d="M0 -40 V-24" stroke="{c("ink")}" stroke-width="3" stroke-linecap="round"/>')
    if on:
        g.append(f'<path d="M-27 2 h-7 M27 2 h7 M-20 21 l-5 5 M20 21 l5 5 M0 28 v7" stroke="{c("gold")}" stroke-width="3.500" stroke-linecap="round"/>')
    g.append(f'<circle cx="0" cy="3" r="16" fill="{c("gold") if on else c("ground")}" stroke="{c("ink")}" stroke-width="3"/>')
    if on:
        g.append(f'<path d="M-6 5 q3 -8 6 0 t6 0" fill="none" stroke="{c("night")}" stroke-width="2" stroke-linecap="round"/>')
    g.append(f'<path d="M-15 -10 q15 -20 30 0 z" fill="{c("blue")}" stroke="{c("ink")}" stroke-width="3" stroke-linejoin="round"/>')
    g.append("</g>")
    return "".join(g)
