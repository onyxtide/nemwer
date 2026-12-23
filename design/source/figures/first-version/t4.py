import sys, time; t0=time.time(); import studio as S, importlib
S.reset(); M=S.materials(); w=sys.argv[1]; mod=importlib.import_module(w); mod.build(S,M)
T={'bull':((0,.25,1.55),11.6,14),'rabbit':((0,0,1.32),8.6,10)}[w]
S.stage(T[0],T[1],az=float(sys.argv[3]),el=T[2],lens=85,size=(500,560),spp=20); S.render(sys.argv[2]); print(w,'done',round(time.time()-t0),'s tris',S.tris())
