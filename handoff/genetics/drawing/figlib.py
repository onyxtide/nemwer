"""Shapes for the drawings of the genetics lessons. Every colour is a role, so all of it works in light and dark mode."""
import pathlib
C = dict(ink="#0B1730", soft="#4A5872", line="#C3D0E0", ground="#FFFFFF", wash="#E3EEFA", blue="#2F7FD6", gold="#E0A02C",
         ongold="#0B1730", ember="#C2452D", leaf="#0F8A73", violet="#7656C9", white="#FFFFFF")
NAME = dict(soft="ink-soft", ongold="on-gold")
def c(role): return f"var(--nw-{NAME.get(role, role)}, {C[role]})"
INK, GROUND = c("ink"), c("ground")
import os
HAS_WHITE = os.environ.get("NW_WHITE") == "1"  # the role "white" comes to main after pull request 6
WHITE = c("white") if HAS_WHITE else GROUND
EDGE = c("ongold") if HAS_WHITE else INK  # the line around something white

def f(v): return f"{v:.1f}".rstrip("0").rstrip(".")

def mouse(x, y, s=1.0, coat="grey", id=None, flip=False, look=0):
    """A sitting mouse seen from the front. (x, y) is the ground below it, about 92 wide and 112 high at s=1."""
    grey = coat == "grey"
    fur = f'fill="{c("soft")}" fill-opacity="0.5"' if grey else 'fill="none"'
    eye = INK if grey else c("ember")
    INK_, GROUND_ = (INK, GROUND) if grey else (EDGE, WHITE)
    sx = -s if flip else s
    o = [f'<g{f" id={chr(34)}{id}{chr(34)}" if id else ""} transform="translate({f(x)} {f(y)}) scale({f(sx*100)}e-2 {f(s*100)}e-2)" '
         f'stroke="{INK_}" stroke-width="{f(2.4/ s**0.5)}" stroke-linejoin="round" stroke-linecap="round">']
    # tail
    o.append(f'<path d="M22 -8 q34 6 34 -16 q0 -16 -14 -14" fill="none" stroke-width="7"/><path d="M22 -8 q34 6 34 -16 q0 -16 -14 -14" fill="none" stroke="{GROUND_}" stroke-width="3"/>')
    # ears, behind the head
    for e in (-1, 1):
        o.append(f'<circle cx="{25*e}" cy="-88" r="18" fill="{GROUND_}"/><circle cx="{25*e}" cy="-88" r="18" {fur}/><circle cx="{25*e}" cy="-87" r="10" fill="{c("ember")}" fill-opacity="0.35" stroke="none"/>')
    body = "M-30 -3 q-10 -44 18 -58 h24 q28 14 18 58 z"
    o.append(f'<path d="{body}" fill="{GROUND_}"/><path d="{body}" {fur}/>')
    o.append(f'<ellipse cx="0" cy="-22" rx="17" ry="19" fill="{GROUND_}" stroke="none"/>')
    # feet and paws
    for e in (-1, 1):
        o.append(f'<ellipse cx="{17*e}" cy="-3" rx="12" ry="5" fill="{GROUND_}"/><path d="M{17*e} -38 q{-3*e} 9 {-10*e} 7" fill="none"/>')
    head = "M-31 -68 q0 -26 31 -26 q31 0 31 26 q0 14 -14 21 q-17 8 -34 0 q-14 -7 -14 -21 z"
    o.append(f'<path d="{head}" fill="{GROUND_}"/><path d="{head}" {fur}/>')
    if grey:  # strokes of fur, so that the coat doesn't depend on colour
        o.append(f'<path d="M-6 -88 l1 6 M1 -89 v6 M8 -88 l-1 6 M-27 -30 l5 2 M-28 -20 l5 1 M27 -30 l-5 2 M28 -20 l-5 1" stroke-width="{f(1.7/s**0.5)}" fill="none"/>')
    for e in (-1, 1):
        o.append(f'<circle cx="{12*e+look}" cy="-68" r="4.6" fill="{eye}" stroke="none"/><circle cx="{12*e+look+1.4}" cy="-69.600" r="1.500" fill="{GROUND_}" stroke="none"/>')
    o.append(f'<ellipse cx="{look}" cy="-56" rx="4" ry="3" fill="{c("ember")}" stroke="none"/><path d="M{look} -53 q-3 5 -7 2 M{look} -53 q3 5 7 2" fill="none" stroke-width="{f(1.7/s**0.5)}"/>')
    o.append(f'<path d="M-20 -57 l-17 -4 M-20 -53 l-17 2 M20 -57 l17 -4 M20 -53 l17 2" fill="none" stroke="{INK}" stroke-width="{f(1.3/s**0.5)}"/>')
    o.append("</g>")
    return "".join(o)

def text(x, y, t, size=15, role="ink", anchor="middle", weight=None):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{anchor}" fill="{c(role)}"{w}>{t}</text>'

def line(d, role="ink", w=2.4, dash=None, id=None, fill="none"):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    i = f' id="{id}"' if id else ""
    return f'<path{i} d="{d}" fill="{fill}" stroke="{c(role)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{da}/>'

def card(x, y, w=30, h=38, role="ground", id=None, edge="ink"):
    i = f' id="{id}"' if id else ""
    return f'<rect{i} x="{f(x-w/2)}" y="{f(y-h/2)}" width="{w}" height="{h}" rx="6" fill="{c(role)}" stroke="{c(edge)}" stroke-width="2.4"/>'

def arrow(x1, y1, x2, y2, role="soft", w=3):
    import math
    a = math.atan2(y2-y1, x2-x1); h = 9
    p = [(x2-h*math.cos(a+d), y2-h*math.sin(a+d)) for d in (0.5, -0.5)]
    return line(f"M{f(x1)} {f(y1)} L{f(x2)} {f(y2)} M{f(p[0][0])} {f(p[0][1])} L{f(x2)} {f(y2)} L{f(p[1][0])} {f(p[1][1])}", role, w)

def save(path, title, *parts):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 280" font-family="system-ui, sans-serif">\n  <title>{title}</title>\n  ' + "\n  ".join(parts) + "\n</svg>\n"
    p = pathlib.Path(path); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding="utf-8")
    return p
