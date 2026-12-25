from nw import *
L = "two-values-are-enough"
# 1 the valley at night
b = [f'<rect x="4" y="4" width="342" height="272" rx="18" fill="{c("night")}"/>',
     f'<path d="M66 40 a20 20 0 1 0 20 27 a16 16 0 0 1 -20 -27 z" fill="{c("line")}"/>',
     f'<g fill="{c("line")}"><circle cx="132" cy="34" r="2"/><circle cx="196" cy="58" r="2.500"/><circle cx="252" cy="30" r="2"/><circle cx="312" cy="52" r="2"/><circle cx="120" cy="84" r="2"/><circle cx="286" cy="78" r="1.500"/><circle cx="34" cy="98" r="1.500"/></g>',
     # far hills
     f'<path d="M4 176 Q70 112 140 150 Q214 96 346 146 V258 a18 18 0 0 1 -18 18 H22 a18 18 0 0 1 -18 -18 z" fill="{c("soft")}"/>',
     # house on the far hill
     '<g id="house">',
     f'<path d="M192 146 v-34 l27 -22 l27 22 v34 z" fill="{c("blue")}" stroke="{c("line")}" stroke-width="3" stroke-linejoin="round"/>',
     f'<path d="M184 116 l35 -29 l35 29" fill="none" stroke="{c("line")}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
     f'<rect x="209" y="112" width="20" height="20" rx="2" fill="{c("gold")}" stroke="{c("line")}" stroke-width="2"/>',
     f'<path d="M202 108 l-10 -7 M200 122 h-14 M202 136 l-10 7 M236 108 l10 -7 M238 122 h14 M236 136 l10 7" stroke="{c("gold")}" stroke-width="3" stroke-linecap="round"/>',
     '</g>',
     # near hill and a watcher
     f'<path d="M4 236 Q110 182 210 224 Q290 254 346 226 V258 a18 18 0 0 1 -18 18 H22 a18 18 0 0 1 -18 -18 z" fill="{c("leaf")}"/>',
     '<g id="watcher">',
     f'<path d="M72 226 q-2 -36 19 -38 q21 2 19 38 z" fill="{c("violet")}" stroke="{c("line")}" stroke-width="3" stroke-linejoin="round"/>',
     f'<circle cx="91" cy="174" r="15" fill="{c("line")}"/>',
     f'<path d="M76 172 q2 -18 17 -17 q14 1 13 13 q-14 -6 -30 4 z" fill="{c("ember")}"/>',
     f'<path d="M106 200 q14 -4 18 -18" fill="none" stroke="{c("violet")}" stroke-width="8" stroke-linecap="round"/>',
     f'<circle cx="124" cy="180" r="4.500" fill="{c("line")}"/>',
     '</g>']
save(L, "valley", "A lamp on the far side of the valley", b)

# 2 doubling: two lamps have four patterns, a third lamp doubles them
b = []
def row(x, y, bits, r=9):
    s = ""
    for i, bit in enumerate(bits):
        X = x + i * 24
        s += f'<circle cx="{X}" cy="{y}" r="{r}" fill="{c("gold") if bit == "1" else c("ground")}" stroke="{c("ink")}" stroke-width="2.500"/>'
        if bit == "1":
            s += f'<path d="M{X} {y-4} v8" stroke="{c("night")}" stroke-width="2.500" stroke-linecap="round"/>'
    return s
b.append(text(58, 24, "2 lamps"))
b.append(text(262, 24, "3 lamps"))
for i, two in enumerate(["00", "01", "10", "11"]):
    y = 66 + i * 62
    b.append(row(46, y, two))
    for j, new in enumerate("01"):
        y2 = y - 15 + 30 * j
        b.append(f'<path d="M92 {y} C140 {y} 160 {y2} 208 {y2}" fill="none" stroke="{c("soft")}" stroke-width="2.500"/>')
        b.append(row(238, y2, two + new))
save(L, "doubling", "A third lamp doubles the patterns", b)

# 3 four lamps with their places
b = [f'<rect x="20" y="34" width="310" height="14" rx="7" fill="{c("soft")}" stroke="{c("ink")}" stroke-width="3"/>']
for i, (v, bit) in enumerate(zip([8, 4, 2, 1], "0110")):
    x = 62 + i * 76
    b.append(f'<g id="place-{v}">')
    b.append(lamp(x, 98, bit == "1", 1.25))
    b.append(text(x, 176, bit, 26, "ink", weight=700))
    b.append(f'<rect x="{x-25}" y="196" width="50" height="50" rx="12" fill="{c("wash")}" stroke="{c("ink")}" stroke-width="2.500"/>')
    b.append(text(x, 230, v, 24, "ink", weight=700))
    b.append('</g>')
b.append(text(175, 270, "What each place is worth", 14, "soft"))
save(L, "places", "Four lamps and what each place is worth", b)

# 4 a cat of 42 bits
rows = ["1000001", "1111111", "1011101", "1111111", "1110111", "0111110"]
b = []
s, x0, y0 = 36, 49, 32
for r, line in enumerate(rows):
    for k, bit in enumerate(line):
        fill = c("blue") if bit == "1" else c("ground")
        b.append(f'<rect x="{x0+k*s}" y="{y0+r*s}" width="{s}" height="{s}" fill="{fill}" stroke="{c("line")}" stroke-width="1.500"/>')
b.append(f'<rect x="{x0}" y="{y0}" width="{7*s}" height="{6*s}" rx="2" fill="none" stroke="{c("ink")}" stroke-width="3"/>')
save(L, "cat", "A cat made of squares", b)
