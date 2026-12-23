"""Any animal cut in stone: python s_stone.py bull|rabbit [lit=0..1] [q] out.png"""
import sys
src = open('s_gem.py').read(); A = src.index("toW = lambda p"); B = src.index("def stone("); C_ = src.index("citr = "); D_ = src.index("from anatomy import grad\ndef onface"); 
W = next(a for a in sys.argv[1:] if a in ('bull','rabbit')); exec(src[:A]); exec(src[B:C_]); citr = H.plain('citrine', '#F2B233', .06, 1.0, .25, emit=.35); nav = H.plain('navy', '#070F22', .08, 1.0)
full = LIT >= 1; MET = GO if full else RAW; eyem = citr if full else H.plain('shut', '#142341', .6)
import creature as K
def eyes(cx, cy, cz, k, toW, tilt=0, yaw=.46):
    for s in (1,-1):
        out = np.array([(-.150,-.030),(-.105,.080),(-.010,.136),(.095,.128),(.190,.062),(.128,-.062),(.028,-.118),(-.080,-.100)])*k*[s,1]; out = out if s > 0 else out[::-1]; c = np.array([cx*s, cy, cz]); n = np.array([yaw*s,-1,.04]); n = n/np.linalg.norm(n)
        stone(f'bez{s}', out*1.17, toW(c), HR@V(*n), HR@V(0,0,1), .022, nav, .0095 if full else None, .93); stone(f'eye{s}', out*.93, toW(c+n*.020), HR@V(*n), HR@V(0,0,1), .040*k, eyem, None, .66)
        if full: stone(f'pu{s}', [(math.cos(a)*.060*k, math.sin(a)*.080*k) for a in np.linspace(0,2*np.pi,9)[:-1]], toW(c+n*(.022+.040*k)), HR@V(*n), HR@V(0,0,1), .008, nav, None, .85); stone(f'gl{s}', [(math.cos(a)*.021*k, math.sin(a)*.021*k) for a in np.linspace(0,2*np.pi,6)[:-1]], toW(c+n*(.031+.040*k)+np.array([-.026*k,0,.036*k])), HR@V(*n), HR@V(0,0,1), .004, H.plain('gl', '#FFFFFF', .2, emit=.6), None, .9)
if W == 'bull':
    import bull as X; HC = X.HC; HS = 1.0; HR = rot('z',-10); toW = lambda p: (np.asarray(p, float)*HS)@HR.T.astype(float)+np.array(HC); top = ellipsoid((0,.02,.10), (.40,.36,.34)); muz = ellipsoid((0,-.30,-.40), (.275,.235,.215)); mid = cone((0,-.02,.02), (0,-.25,-.32), .33, .245); brow = mirror_x(sphere((.20,-.20,.10), .17)); poll = ellipsoid((0,.05,.38), (.30,.22,.16))
    hd = sunion(.08, sunion(.10, top, mid, brow), muz, poll); facet('head', hd, (-.55,-.72,-.72), (.55,.50,.66), .020, 150, lambda v: 1+.9*(v[:,1] < -.2), M=toW); e, _ = K.leaf_ear((.72,.06,.17), .37, .165, 97, -10, 0, cup=1.0, t0=.075, t1=.035)
    t = X.horn_curve(); n = len(t); r = np.maximum(.185*(1-np.linspace(0,1,n)**2.2)**.85, .020)
    for s in (1,-1): m_ = lambda f, s=s: (f if s > 0 else flip_x(f)); facet(f'ear{s}', m_(e), (min(.2*s,1.2*s),-.30,-.15), (max(.2*s,1.2*s),.40,.45), .018, 20, sym=False, M=toW); facet(f'horn{s}', m_(tube(t, r)), (min(-.2*s,1.2*s),-.30,.15), (max(-.2*s,1.2*s),.40,1.75), .022, 40, sym=False, M=toW)
    trunk = cone((0,-.02,1.02), (0,1.02,.96), .52, .50); belly = ellipsoid((0,.52,.86), (.53,.78,.46)); hump = ellipsoid((0,.02,1.32), (.33,.40,.30)); neck = cone((0,.02,1.20), (0,-.48,1.60), .42, .32); dew = ellipsoid((0,-.36,1.10), (.15,.24,.40)); facet('trunk', sunion(.10, sunion(.16, trunk, belly, hump, neck), dew), (-.75,-1.0,.25), (.75,1.75,2.15), .028, 190)
    for s in (1,-1):
        for y0,y1,r0,k in ((-.06,-.12,.235,'f'),(1.05,1.09,.27,'b')): facet(f'leg{k}{s}', inter(union(cone((.27*s,y0,.86), (.268*s,y1,.20), r0, .150), cone((.268*s,y1,.13), (.268*s,y1,.02), .160, .175)), lambda p: -p[...,2]), (min(0,.6*s),y0-.36,-.02), (max(0,.6*s),y0+.36,1.18), .022, 34, sym=False)
    tt = spline(X.TAIL, 24); facet('tail', union(tube(tt, np.linspace(.080,.050,len(tt))), ellipsoid((.225,1.60,.36), (.10,.10,.19))), (-.2,1.3,.1), (.45,1.9,1.3), .018, 34, sym=False)
    eyes(.222, -.350, .075, .80, toW)
    for s in (1,-1): stone(f'nos{s}', [(-.050,.0),(-.01,.034),(.045,.018),(.03,-.030),(-.02,-.034)], toW((.115*s,-.545,-.365)), HR@V(.2*s,-1,.1), HR@V(0,0,1), .012, nav, .006 if full else None)
    ang = np.linspace(0, 2*np.pi, 17)[:-1]; stone('sun', [(math.cos(a)*.350, math.sin(a)*.350) for a in ang], toW((0,-.02,1.02)), HR@V(0,-1,0), HR@V(0,0,1), .085, citr if full else eyem, .016 if full else None, .66); view = ((-.02,.25,1.56), 12.2, -30, 11)
else:
    import rabbit as X; HC = X.H; HS = 1.06; HR = rot('z',-14)@rot('x',2); toW = lambda p: (np.asarray(p, float)*HS)@HR.T.astype(float)+np.array(HC); skull = ellipsoid((0,0,0), (.43,.42,.385)); ch = mirror_x(sphere((.17,-.20,-.11), .225)); muz = mirror_x(ellipsoid((.072,-.385,-.120), (.105,.095,.088))); hd = sunion(.08, sunion(.14, skull, ch), muz)
    facet('head', hd, (-.55,-.60,-.50), (.55,.52,.50), .018, 120, lambda v: 1+1.6*np.exp(-((v-np.array([0,-.42,-.12]))**2).sum(1)/.04), M=toW); e, _ = K.leaf_ear(**{**X.EAR, 't0':.085, 't1':.040})
    for s in (1,-1): facet(f'ear{s}', e if s > 0 else flip_x(e), (min(-.1*s,.6*s),-.35,.1), (max(-.1*s,.6*s),.45,1.5), .018, 34, sym=False, M=toW)
    b = cone((0,-.02,.92), (0,.17,.50), .335, .50); hau = mirror_x(ellipsoid((.315,.10,.40), (.265,.44,.39))); facet('torso', sunion(.09, b, hau), (-.72,-.72,-.02), (.72,.90,1.35), .022, 150)
    for s in (1,-1): facet(f'arm{s}', union(cone((.170*s,-.26,.82), (.140*s,-.38,.12), .125, .095), ellipsoid((.140*s,-.44,.080), (.105,.155,.080))), (min(0,.36*s),-.66,-.02), (max(0,.36*s),0,1.0), .015, 38, sym=False); facet(f'foot{s}', ellipsoid((.375*s,-.32,.080), (.130,.330,.082)), (min(.2*s,.55*s),-.70,-.02), (max(.2*s,.55*s),.06,.2), .014, 24, sym=False)
    facet('tail', sphere((0,.68,.34), .175), (-.2,.45,.12), (.2,.9,.55), .016, 24, sym=False); eyes(.222, -.330, .045, .84, toW, yaw=.62); stone('nose', [(-.050,.022),(.050,.022),(.014,-.032),(-.014,-.032)], toW((0,-.505,-.075)), HR@V(0,-1,.25), HR@V(0,0,1), .018, citr if full else nav, .006 if full else None)
    bpy.ops.mesh.primitive_torus_add(major_segments=22, minor_segments=5, major_radius=.350, minor_radius=.034, location=(0,-.075,1.02), rotation=(math.radians(-8),0,0)); bpy.context.object.data.materials.append(MET); stone('sun', [(math.cos(a)*.105, math.sin(a)*.105) for a in np.linspace(0, 2*np.pi, 13)[:-1]], (0,-.46,.86), (0,-1,.14), (0,0,1), .034, citr if full else eyem, .010 if full else None, .62); view = ((0,0,1.36), 9.4, -24, 7)
S.stage(view[0], view[1], az=view[2], el=view[3], lens=85, size=(450,560) if q else (1000,1240), spp=48 if q else 160, floor=False, exposure=-.1); k = view[1]/9.8
S.light('AREA', (-3.2*k,3.2*k,3.4*k), (0,0,1.4), 380*k*k, 1.6, (.55,.75,1)); S.light('AREA', (3.8*k,1.6*k,1.6*k), (0,0,1.2), 420*k*k, 1.0, (1,.78,.42)); S.light('AREA', (-.6,-6*k,4.6*k), (0,0,1.6), 170*k*k, .8, (1,1,1))
print('tris', S.tris()); out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
