"""One stone animal: python s_one.py bull|bullfront|bullsun|rabbit|cat [lit=0..1] [q] [az=] [frame] out.png
frame: the upright picture for the library, 1000 x 1250, from the camera in cameras.py that the living animal shares"""
import sys, time; import studio as S; t0 = time.time(); S.reset(); from stonekit import *
W = sys.argv[1]; q = 'q' in sys.argv; opt = lambda k, d: float(next((a.split('=')[1] for a in sys.argv if a.startswith(k+'=')), d)); K_ = Kit(opt('lit', 1))
if W == 'bull': bull(K_); v = ((-.02,.25,1.56), 12.2, -30, 11)
elif W == 'bullfront': bull(K_, sun=False, yaw=0); v = ((0,.1,1.62), 12.0, 0, 9)
elif W == 'bullsun': bull(K_, only='sun', yaw=0); v = ((0,.1,1.62), 12.0, 0, 9)
elif W == 'rabbit': rabbit(K_); v = ((0,0,1.36), 9.4, -24, 7)
else: cat_sit(K_); v = ((.05,-.02,1.40), 9.8, -24, 7)
F = 'frame' in sys.argv
if F: from cameras import FRAME; *v, lens = FRAME[W]
K_.group(W); az = opt('az', v[2]); S.stage(v[0], v[1], az=az, el=v[3], lens=lens if F else 85, size=(500,625) if q and F else (450,560) if q else (1000,1250) if F else (1000,1240), spp=40 if q else 150, floor=False, exposure=-.1); k = v[1]/9.8
r = lambda p: tuple(rot('z', az-v[2])@V(*p)); S.light('AREA', r((-3.2*k,3.2*k,3.4*k)), (0,0,1.4), 380*k*k, 1.6, (.55,.75,1)); S.light('AREA', r((3.8*k,1.6*k,1.6*k)), (0,0,1.2), 420*k*k, 1.0, (1,.78,.42)); S.light('AREA', r((-.6,-6*k,4.6*k)), (0,0,1.6), 170*k*k, .8, (1,1,1))
print('tris', S.tris()); out = [a for a in sys.argv if a.endswith('.png')][0]; S.render(out); print('OK', out, round(time.time()-t0), 's')
