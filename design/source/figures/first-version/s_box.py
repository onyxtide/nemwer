"""The cat in the box, in cut stone and gold: python s_box.py awake|asleep|closed [behind] [q] out.png
behind: the lid stands behind the box, as in the first moment of the 3D file; without it the lid hovers above"""
import sys, time, math; import studio as S
from stonekit import *
NIGHT = ('#0B1E47','#123066','#1C458A'); RUBY = ('#7E1F14','#C2452D','#EE7A5C'); VIO = ('#3E2A86','#7656C9','#B49CF2'); IVO = ('#CFC4AE','#F3EBDD','#FFFFFF')
def gem(name, rough=.10, metal=.12, trans=0.0, alpha=1.0, emit=0.0):
    m, nt, b = H.new(name); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'tone'; H.L(nt, a.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = .9; b.inputs['Coat Roughness'].default_value = .03
    if trans: b.inputs['Transmission Weight'].default_value = trans; b.inputs['IOR'].default_value = 1.25
    if emit: H.L(nt, a.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    b.inputs['Alpha'].default_value = alpha; return m
def lathe(K_, name, prof, n, tones, mat=None, M=None, r=.008, wire=None, turn=0.0):
    """a turned shape with n flat sides; M places it"""
    C, T = [], []; rows = []
    for R, z in prof:
        if R < 1e-6: rows.append([len(C)]*n); C.append((0,0,z)); continue
        rows.append([len(C)+i for i in range(n)]); C += [(R*math.cos(2*math.pi*(i+turn)/n), R*math.sin(2*math.pi*(i+turn)/n), z) for i in range(n)]
    for a, b in zip(rows, rows[1:]):
        for i in range(n):
            j = (i+1)%n
            if a[i] != a[j]: T.append((a[i], a[j], b[j]))
            if b[i] != b[j]: T.append((a[i], b[j], b[i]))
    return K_.lay(name, np.array(C, float), np.array(T), r, 9, M, tones, mat, wire, 1, .10)
def panel(K_, name, o, x, y, w, h, n, tones, lift=.05, ring=None, r=.012):
    """a wall cut like a stone: o is the lower left corner, x and y run along it, n points out"""
    o, x, y, n = [np.array(v, float) for v in (o, x, y, n)]; P = lambda u, v, d=0: o+x*u+y*v+n*d
    if ring:
        cu, cv, R, m = ring; a = [math.radians(-90+360*i/m) for i in range(m)]; inn = [P(cu+R*math.cos(q), cv+R*math.sin(q), lift) for q in a]
        def edge(q):
            c, s_ = math.cos(q), math.sin(q); t = min([(w-cu)/c if c > 1e-6 else 1e9, -cu/c if c < -1e-6 else 1e9, (h-cv)/s_ if s_ > 1e-6 else 1e9, -cv/s_ if s_ < -1e-6 else 1e9]); return cu+c*t, cv+s_*t
        out = [edge(q) for q in a]; cor = [(0,0),(w,0),(w,h),(0,h)]
        for c in cor: j = min(range(m), key=lambda i: (out[i][0]-c[0])**2+(out[i][1]-c[1])**2); out[j] = c
        C = inn+[P(*q) for q in out]; T = [t for i in range(m) for t in ((i, m+i, m+(i+1)%m), (i, m+(i+1)%m, (i+1)%m))]; K_.lay(name, np.array(C), np.array(T), r*.62, .8, None, tones, None, None, 1, .16)
        K_.line([*[P(*q) for q in ((0,0),(w,0),(w,h),(0,h),(0,0))]], r, K_.go, name+'rim'); K_.stone(name+'bed', [(R*.985*math.cos(q), R*.985*math.sin(q)) for q in a], P(cu, cv, lift*.2), n, y, lift*.18, K_.nav, None, .98)
        c0 = P(cu, cv, lift*.4); C2 = [P(cu+R*.80*math.cos(q), cv+R*.80*math.sin(q), lift*.5) for q in a]+[P(cu, cv, lift*1.6)]; K_.lay(name+'sun', np.array(C2), np.array([(i, (i+1)%m, m) for i in range(m)]), .006, 4, None, ('#D8901E','#F2B233','#FFD873'), gem('sungem', .10, .30, emit=.16), None, 1, .10)
        K_.line([*inn, inn[0]], r*1.9, K_.go, name+'ring')
    else:
        C = [P(0,0), P(w,0), P(w,h), P(0,h), P(w*.32,h*.5,lift), P(w*.68,h*.5,lift)]; K_.lay(name, np.array(C), np.array([(0,1,5),(0,5,4),(1,2,5),(2,3,4),(2,4,5),(3,0,4)]), r, 6, None, tones, None, None, 1, .16)
def tray(K_):
    W, Dp, Hh, t = 1.62, .98, .30, .05; K_.box('floor', (0,0,.05), (W,Dp,.05), r=.013, tones=('#081634','#0B1E47','#102A5E'))
    for nm, c, h in (('back',(0,Dp-t,Hh/2+.10),(W,t,Hh/2)),('left',(-W+t,0,Hh/2+.10),(t,Dp-2*t,Hh/2)),('right',(W-t,0,Hh/2+.10),(t,Dp-2*t,Hh/2)),('front',(0,-Dp+t,.155),(W,t,.055))): K_.box(nm, c, h, r=.012, tones=NIGHT)
def lid(K_, Hh=2.70):
    W, D = 1.70, 1.05; T_ = ('#0D2350','#16397A','#2359A8')
    panel(K_, 'lfront', (-W,-D,0), (1,0,0), (0,0,1), 2*W, Hh, (0,-1,0), T_, .07, (W, 1.42, .46, 12)); panel(K_, 'lback', (W,D,0), (-1,0,0), (0,0,1), 2*W, Hh, (0,1,0), T_, .05)
    panel(K_, 'lright', (W,-D,0), (0,1,0), (0,0,1), 2*D, Hh, (1,0,0), T_, .06); panel(K_, 'lleft', (-W,D,0), (0,-1,0), (0,0,1), 2*D, Hh, (-1,0,0), T_, .06); panel(K_, 'ltop', (-W,-D,Hh), (1,0,0), (0,1,0), 2*W, 2*D, (0,0,1), T_, .08)
    lathe(K_, 'knob', [(0,Hh+.04),(.09,Hh+.05),(.19,Hh+.17),(.15,Hh+.26),(0,Hh+.28)], 10, ('#D8901E','#F2B233','#FFD873'), gem('knobgem', .10, .30, emit=.10), r=.009)
def chain(K_, state, N, both=False):
    """what sits beside the cat: detector, needle, atom, hammer, flask, liquid; both=True also makes the spill (for the 3D file)"""
    X, Y = .86, .14; go = K_.go; at_ = lambda R_, c: (lambda C: np.asarray(C)@R_.T+np.array(c, float)); down = state == 'asleep'
    lathe(K_, 'foot', [(0,.10),(.31,.10),(.31,.145),(.20,.20),(0,.20)], 12, NIGHT, M=at_(np.eye(3), (X,Y+.22,0)), r=.010); K_.line([(X,Y+.22,.18),(X,Y+.22,2.02)], .036, go, 'rod', 8); lathe(K_, 'tip', [(0,-.07),(.055,0),(0,.07)], 6, RUBY, gem('ruby', .10), M=at_(np.eye(3), (X,Y+.22,2.08)), r=.006)
    Rx = rot('y', 90); lathe(K_, 'tube', [(0,-.34),(.10,-.34),(.10,-.27),(.175,-.25),(.175,.27),(.12,.32),(0,.32)], 10, NIGHT, M=at_(Rx, (X-.02,Y,1.72)), r=.011)
    K_.stone('dialrim', [(math.cos(a)*.150, math.sin(a)*.150) for a in np.linspace(0,2*np.pi,17)[:-1]], (X+.03,Y-.185,1.72), (0,-1,0), (0,0,1), .020, H.plain('dial', '#F3EBDD', .35, .4), .016, .94); N['detector'] = K_.group('detector')
    K_.line([(0,0,0),(0,0,.125)], .013, H.plain('needle', '#C2452D', .3, .5), 'needle', 6, .4); N['needle'] = K_.group('needle', (X+.03,Y-.222,1.665), 1, (0,NEEDLE[down],0), N['detector'])
    ax = X-.64; v = np.array([(0,0,1),(.894,0,.447),(.276,.851,.447),(-.724,.526,.447),(-.724,-.526,.447),(.276,-.851,.447),(.724,.526,-.447),(-.276,.851,-.447),(-.894,0,-.447),(-.276,-.851,-.447),(.724,-.526,-.447),(0,0,-1)]); IF = np.array([(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(6,7,2),(7,8,3),(8,9,4),(9,10,5),(10,6,1),(11,7,6),(11,8,7),(11,9,8),(11,10,9),(11,6,10)])
    K_.lay('atom', v@rot('x',20).T*.135+np.array([ax,Y,1.75]), IF, .0085, 9, None, ('#E79A1E','#F9BE45','#FFE08A'), gem('atomgem', .08, .10, emit=.55), None, 1, .2); K_.line(spline([(ax,Y,1.60),(ax,Y+.08,1.47),(ax+.24,Y+.20,1.41),(X,Y+.22,1.41)], 18), .022, go, 'holder', 6); K_.ring((ax,Y,1.605), .075, .016, go, name='cup'); N['atom'] = K_.group('atom')
    K_.line([(-.14,0,0),(.58,0,0)], .030, go, 'arm', 8); lathe(K_, 'pin', [(0,-.10),(.06,-.10),(.06,.26),(0,.26)], 8, NIGHT, M=at_(rot('x',-90), (0,0,0)), r=.007); lathe(K_, 'hhead', [(0,-.19),(.085,-.19),(.125,-.12),(.125,.12),(.085,.19),(0,.19)], 8, RUBY, gem('ruby2', .10), M=lambda C: np.asarray(C)+np.array([.60,0,-.02]), r=.010, turn=.5); N['hammer'] = K_.group('hammer', (X,Y,1.12), 1, (0,HAMMER[down],0))
    lathe(K_, 'flask', [(0,.0),(.24,.02),(.25,.09),(.085,.44),(.085,.62),(.105,.64)], 9, ('#CFE4FA','#E6F2FF','#FFFFFF'), gem('glass', .04, 0, .95), r=.0085); N['flask'] = K_.group('flask', FLASK[down][0], 1, FLASK[down][1])
    if not down or both: lathe(K_, 'liquid', [(0,.025),(.215,.035),(.222,.09),(.155,.255),(0,.255)], 9, VIO, gem('liq', .10, .05, emit=.25), wire=False); N['liquid'] = K_.group('liquid', parent=N['flask'])
    if down or both: a = np.linspace(0,2*np.pi,10)[:-1]; C = [(math.cos(q)*.36*(1+.16*math.sin(3*q)), math.sin(q)*.20*(1+.12*math.cos(2*q)), 0) for q in a]+[(0,0,.023)]; K_.lay('spill', np.array(C), np.array([(i,(i+1)%9,9) for i in range(9)]), .008, 3, None, VIO, gem('liq2', .06, .05, emit=.25), None, 1, .2); N['spill'] = K_.group('spill', SPILL)
# where things stand before (0) and after (1) the atom has decayed
NEEDLE = (-38, 40); HAMMER = (-24, 17); FLASK = (((1.36,.08,.105), (0,0,0)), ((1.34,-.10,.33), (10,-97,-26))); SPILL = (.76,-.36,.112); BEHIND = (-.37,2.30,0)
CAT = dict(awake=((-.70,.04,.10), .80, (0,0,8)), asleep=((-.56,.10,.10), .80, (0,0,0)))
def build(K_, state='awake'):
    N = {}; tray(K_); N['box'] = K_.group('box'); lid(K_); N['lid'] = K_.group('lid', (0,0,.02))
    if state == 'closed': return N
    chain(K_, state, N); (cat_sleep if state == 'asleep' else cat_sit)(K_, .8); N['cat'] = K_.group('cat', *CAT[state])
    if 'behind' in sys.argv: N['lid'].location = BEHIND; return N
    N['lid'].location = (-.30,.42,2.90); N['lid'].rotation_euler = (math.radians(-5), math.radians(-8), math.radians(4)); return N
if __name__ == '__main__':
    st = next(a for a in sys.argv[1:] if a in ('awake','asleep','closed')); q = 'q' in sys.argv; t0 = time.time(); S.reset(); K_ = Kit(); build(K_, st)
    v = ((.10,.55,1.24), 12.4, -17, 14) if 'behind' in sys.argv else ((0,-.05,1.20), 11.2, -16, 15)
    S.stage(v[0], v[1], az=v[2], el=v[3], lens=80, size=(620,500) if q else (1400,1120), scale=1.2, spp=40 if q else 140, floor=False, exposure=-.05)
    S.light('AREA', (-4.2,3.8,3.6), (0,0,1.2), 560, 1.8, (.55,.75,1)); S.light('AREA', (4.6,1.8,2.2), (0,0,1.0), 520, 1.2, (1,.78,.42)); S.light('AREA', (-1,-7,3.2), (0,0,1.2), 190, 1.0, (1,1,1))
    print('tris', S.tris()); out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
