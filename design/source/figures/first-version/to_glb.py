"""The light 3D files: python to_glb.py schrodinger-cat|cat|fibonacci-rabbit|mnevis-bull|animal-cell folder"""
import sys, time, math; import studio as S; t0 = time.time(); S.reset()
from glb import *; import parts as P_
what, out = sys.argv[1], sys.argv[2]; END = 5.6
ease = lambda u: u*u*(3-2*u); fall = lambda u: u*u; step = lambda a, b, u: ease(min(max((u-a)/(b-a), 0), 1))
import s_box as B; OPEN = (B.BEHIND, (0,0,0))  # the lid's sun stands behind the cat's head
def lid_way(u):
    """u = 0: the lid stands behind the box; it rises, passes over the cat and comes down; u = 1: shut"""
    k = step(.30, .66, u); z = 2.72*step(0, .40, u)-(2.72-.02)*step(.60, 1, u); return [OPEN[0][0]*(1-k), OPEN[0][1]*(1-k), z], [0, 0, OPEN[1][2]*(1-k)]
def fall_asleep(track):
    def move(node, what, keys, curve=ease, n=14):
        T, W = [], []
        for (a, p), (b, q) in zip(keys, keys[1:]):
            m = 1 if p == q else n
            for i in range(m): w = curve(i/m); T.append(a+(b-a)*i/m); W.append([x+(y-x)*w for x, y in zip(p, q)])
        track(node, what, T+[keys[-1][0]], W+[list(keys[-1][1])])
    T = [0]+[.4+1.7*i/26 for i in range(27)]+[3.5+1.7*i/26 for i in range(27)]+[END]; U = [0]+[i/26 for i in range(27)]+[1-i/26 for i in range(27)]+[0]
    track('lid', 'translation', T, [lid_way(u)[0] for u in U]); track('lid', 'rotation', T, [lid_way(u)[1] for u in U])
    move('needle', 'rotation', [(0,(0,B.NEEDLE[0],0)),(2.2,(0,B.NEEDLE[0],0)),(2.4,(0,B.NEEDLE[1],0)),(END,(0,B.NEEDLE[1],0))]); move('hammer', 'rotation', [(0,(0,B.HAMMER[0],0)),(2.4,(0,B.HAMMER[0],0)),(2.65,(0,B.HAMMER[1],0)),(END,(0,B.HAMMER[1],0))], fall)
    (a, ra), (b, rb) = B.FLASK; move('flask', 'translation', [(0,a),(2.65,a),(2.9,b),(END,b)], fall); move('flask', 'rotation', [(0,ra),(2.65,ra),(2.9,rb),(END,rb)], fall)
    on, off = [1]*3, [1e-4]*3; c = [B.CAT['awake'][1]]*3; track('liquid', 'scale', [0,2.8], [on,off], 'STEP'); move('spill', 'scale', [(0,off),(2.8,off),(3.2,on),(END,on)]); track('cat-awake', 'scale', [0,3.0], [c,off], 'STEP'); track('cat-asleep', 'scale', [0,3.0], [off,c], 'STEP')
moves, clip = None, 'move'
if what == 'schrodinger-cat':
    K_ = LightKit(); B.tray(K_); K_.group('box'); B.lid(K_); K_.group('lid', OPEN[0], 1, OPEN[1]); N = {}; B.chain(K_, 'awake', N, both=True); N['spill'].scale = (1e-4,)*3
    both = K_.group('cat'); K_.part, K_.order = P_.cat, P_.CAT; cat_sit(K_, .8); a, k, r = B.CAT['awake']; K_.group('cat-awake', a, k, r, both); K_.part = None; cat_sleep(K_, .8); a, k, r = B.CAT['asleep']; K_.group('cat-asleep', a, 1e-4, r, both); moves, clip = fall_asleep, 'fall-asleep'
elif what == 'cat': K_ = LightKit(P_.cat, P_.CAT); cat_sit(K_); K_.group('cat-figure')
elif what == 'fibonacci-rabbit': K_ = LightKit(P_.rabbit, P_.RABBIT); rabbit(K_); K_.group('rabbit-figure')
elif what == 'mnevis-bull': K_ = LightKit(P_.bull, P_.BULL); bull(K_); K_.group('bull-figure')
elif what == 'animal-cell': import s_cell as X; K_ = LightKit(); N = {}; [f(K_, N) for f in (X.membrane, X.cytoplasm, X.nucleus, X.er, X.golgi, X.mito, X.small)]
below = lambda top: [n for n in K_.nodes if n is top or n.parent is top]
if what == 'schrodinger-cat': [shade(below(n)) for n in K_.nodes if n.parent is None or n.name.startswith('cat-') and n.parent.name == 'cat']   # things that move get only their own shadows
else: shade(K_.nodes, .75 if what == 'animal-cell' else .6)
write(f'{out}/{what}.glb', what, K_.nodes, moves, clip); print('OK', what, round(time.time()-t0, 1), 's')
