"""Posters for the 3D library: 1400 x 1120, transparent. python poster.py schrodinger-cat …"""
import sys, time, math, bpy; import studio as S
D='out/glb/'
Q='quick' in sys.argv
def job(n):
    t0=time.time(); S.reset(); M=S.materials(); W=dict(spp=12,size=(560,448)) if Q else dict(spp=56,size=(1400,1120))
    if n=='schrodinger-cat':
        import catbox; r,N=catbox.build(S,M,'awake'); l=N['lid'].root; l.location=(.62,2.30,0); l.rotation_euler=(0,0,math.radians(-9))
        S.stage((.16,.55,1.24),12.4,az=-17,el=14,lens=80,scale=1.45,**W)
    elif n=='mnevis-bull': import bull; bull.build(S,M); S.stage((-.02,.25,1.56),12.2*1.22,az=-32,el=13,lens=85,**W)
    elif n=='fibonacci-rabbit': import rabbit; rabbit.build(S,M); S.stage((0,0,1.36),9.4*1.24,az=-24,el=9,lens=85,**W)
    elif n=='animal-cell': import cell; r,P=cell.build(S,M); r.location=(0,0,.90); S.stage((0,0,.74),10.4,az=-14,el=44,lens=85,scale=1.1,**W)
    S.render(D+n+('-quick' if Q else '')+'.png'); print('OK',n,round(time.time()-t0),'s',flush=True)
for n in sys.argv[1:]:
    if n!='quick': job(n)
