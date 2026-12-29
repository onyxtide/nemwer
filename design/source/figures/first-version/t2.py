import sys, time; t0=time.time(); import cat, studio as S
S.reset(); M=S.materials(); which=sys.argv[1]
if which=='awake': cat.awake(S,M); S.stage((0,0,1.36),9.0,az=float(sys.argv[3]),el=10,lens=85,size=(480,560),spp=20)
else: cat.asleep(S,M); S.stage((0,-.05,.62),8.0,az=float(sys.argv[3]),el=16,lens=85,size=(560,400),spp=20)
S.render(sys.argv[2]); print(which,'done',round(time.time()-t0),'s tris',S.tris())
