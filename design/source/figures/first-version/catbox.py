"""The cat in the box: a low tray with a tall lid, a cat, and the chain atom > detector > hammer > flask."""
import numpy as np, math
from sdf import *
from creature import *
import cat
def rbox(c, h, r=.035): return box(c, h, r)
def tray():
    o = rbox((0,0,.15), (1.62,.96,.15), .045); i = rbox((0,0,.60), (1.52,.86,.51), .035); return ssub(.02, o, i)
def lid_solid(H=2.66):
    o = rbox((0,0,H/2), (1.70,1.04,H/2), .07); i = rbox((0,0,H/2-.14), (1.59,.93,H/2-.02), .05); return ssub(.02, o, i)
def build(S, M, state='awake', all_nodes=False):
    root = S.empty('scene'); N = {}
    def part(name): N[name] = Figure(S, M, name, root); return N[name]
    P = part('box'); P.solid(tray(), (-1.70,-1.04,-.02), (1.70,1.04,.52), .02, 'ivory', 2600)
    L = part('lid'); ls = lid_solid(); L.solid(ls, (-1.78,-1.12,-.02), (1.78,1.12,2.74), .036, 'ivory', 2600)
    ring = lambda p: np.maximum(np.abs(np.sqrt(p[...,0]**2+(p[...,2]-1.45)**2)-.42)-.035, p[...,1])
    L.mark(ls, ring, (-.5,-1.10,.94), (.5,-.98,1.96), .012, 'navy', .010, 1400, 'ring')
    L.solid(sunion(.04, cyl((0,0,2.72), .17, .06, .04), cyl((0,0,2.67), .09, .05, .02)), (-.2,-.2,2.60), (.2,.2,2.82), .012, 'navy', 800, 'knob')
    # --- the chain, on one stand
    X, Y = .86, .10
    D = part('detector')
    D.solid(union(cyl((X,Y+.22,.13), .30, .045, .03), capsule((X,Y+.22,.14), (X,Y+.22,1.98), .042)), (X-.34,Y-.12,.05), (X+.34,Y+.56,2.06), .014, 'navy', 2200, 'stand')
    D.solid(sunion(.03, cyl((X-.02,Y,1.72), .165, .30, .06, 0), cyl((X-.33,Y,1.72), .105, .05, .02, 0)), (X-.42,Y-.2,1.5), (X+.32,Y+.2,1.94), .012, 'ivory', 1800, 'tube')
    dial = cyl((X+.03,Y-.16,1.72), .155, .035, .02, 1); D.solid(dial, (X-.16,Y-.22,1.54), (X+.22,Y-.10,1.90), .008, 'navy', 900, 'dialrim')
    face = cyl((X+.03,Y-.185,1.72), .122, .030, .008, 1); D.solid(face, (X-.12,Y-.24,1.58), (X+.18,Y-.13,1.86), .007, 'white', 600, 'dial')
    a = math.radians(38 if state != 'asleep' else -40); nx, nz = math.sin(-a), math.cos(a)
    D.solid(capsule((X+.03,Y-.222,1.68), (X+.03+nx*.095,Y-.222,1.68+nz*.095), .011), (X-.1,Y-.25,1.62), (X+.16,Y-.2,1.82), .004, 'ember', 200, 'needle')
    A = part('atom'); ax = X-.62
    A.solid(sphere((ax,Y,1.74), .115), (ax-.13,Y-.13,1.6), (ax+.13,Y+.13,1.88), .010, 'gold', 900)
    A.solid(union(sunion(.03, cyl((ax,Y,1.585), .10, .022, .015), capsule((ax,Y,1.57), (ax,Y+.10,1.44), .026)), tube([(ax,Y+.10,1.44),(ax+.22,Y+.22,1.40),(X,Y+.22,1.40)], [.026,.026,.026])), (ax-.14,Y-.14,1.34), (X+.05,Y+.28,1.64), .010, 'navy', 900, 'holder')
    # hammer: turns about a pin on the stand
    Hm = part('hammer'); px, pz = X, 1.12
    for o in [Hm.root]: o.location = (px, Y, pz)
    up = 24 if state != 'asleep' else -17; Hm.root.rotation_euler = (0, -math.radians(up), 0)
    Hm.solid(union(capsule((-.12,0,0), (.56,0,0), .034), cyl((0,.09,0), .062, .17, .02, 1)), (-.2,-.12,-.1), (.63,.30,.1), .010, 'navy', 900, 'arm')
    Hm.solid(cyl((.56,0,-.02), .105, .165, .035, 2), (.42,-.13,-.22), (.70,.13,.18), .010, 'ember', 900, 'head')
    F = part('flask'); fx = X+.50
    def flask(gr=0): return sunion(.05, cone((0,0,.10), (0,0,.42), .235-gr, .085-gr), cyl((0,0,.50), .078-gr, .13, .01))
    F.root.location = (fx, Y-.05, .10)
    if state == 'asleep': F.root.location = (fx-.06, Y-.22, .27); F.root.rotation_euler = (math.radians(12), math.radians(-97), math.radians(-28))
    F.solid(sub(inter(flask(), lambda p: .0-p[...,2]), at(flask(.022), (0,0,.022))), (-.28,-.28,-.02), (.28,.28,.68), .010, 'glass', 3400, 'glass')
    if state != 'asleep': F.solid(inter(flask(.030), lambda p: p[...,2]-.235, lambda p: .028-p[...,2]), (-.28,-.28,.0), (.28,.28,.27), .010, 'violet', 900, 'liquid')
    F.solid(torus((0,0,.635), .078, .018), (-.11,-.11,.6), (.11,.11,.67), .007, 'glass', 500, 'rim')
    if state == 'asleep':   # the sleeping draught on the floor of the tray
        G = part('spill'); G.solid(ellipsoid((fx-.55,Y-.42,.085), (.30,.17,.018)), (fx-.9,Y-.62,.06), (fx-.2,Y-.2,.12), .010, 'violet', 500)
    if state == 'asleep' or all_nodes: c = cat.asleep(S, M, 'cat_asleep', root); c.scale = (.82,)*3; c.location = (-.56,.02,.09)
    if state != 'asleep' or all_nodes: c2 = cat.awake(S, M, 'cat', root); c2.scale = (.80,)*3; c2.location = (-.70,.02,.09); c2.rotation_euler = (0,0,math.radians(8))
    N['lid'].root.location = (0,0,.03)
    return root, N
