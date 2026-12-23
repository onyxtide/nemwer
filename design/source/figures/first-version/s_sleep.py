"""The sleeping cat in cut stone, on its own: python s_sleep.py [q] out.png"""
import sys, time; import studio as S; t0 = time.time(); S.reset(); from stonekit import *
q = 'q' in sys.argv; K_ = Kit(); cat_sleep(K_); K_.group('cat')
S.stage((.02,-.10,.62), 8.6, az=-20, el=14, lens=85, size=(620,500) if q else (1400,1120), spp=40 if q else 150, floor=False, exposure=-.1)
S.light('AREA', (-3.2,3.2,3.4), (0,0,.8), 380, 1.6, (.55,.75,1)); S.light('AREA', (3.8,1.6,1.6), (0,0,.6), 420, 1.0, (1,.78,.42)); S.light('AREA', (-.6,-6,4.6), (0,0,.8), 170, .8, (1,1,1))
print('tris', S.tris()); out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
