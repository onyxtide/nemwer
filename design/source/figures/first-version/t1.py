import sys, time; t0=time.time()
from cat import *; import studio as S
S.reset(); M=S.materials()
H=(0,-.06,2.06); Hf=head(H); Bf=sit()
whole=sunion(.10, Bf, Hf)
lo,hi=(-1.0,-.95,-.02),(1.0,1.0,3.15)
v,f=mesh(whole,lo,hi,.018); print('body',len(f),time.time()-t0)
S.add('cat',v,f,M['blue'],target=26000)
hh=V(*H)
for n,(r,m,l) in paint_marks(True).items():
    reg=lambda p,r=r: r(p-hh)
    # bounds from the region itself
    g=np.stack(np.meshgrid(np.linspace(-.7,.7,281),np.linspace(-.5,.6,221),indexing='ij'),-1).astype(np.float32)
    q=np.stack([g[...,0],np.zeros(g.shape[:2],np.float32),g[...,1]],-1); ins=r(q)<0
    x=g[...,0][ins]; z=g[...,1][ins]
    lo2=(H[0]+x.min()-.02,H[1]-.72,H[2]+z.min()-.02); hi2=(H[0]+x.max()+.02,H[1]-.02,H[2]+z.max()+.02)
    pv,pf=paint(whole,reg,lo2,hi2,.0065,l); S.add(n,pv,pf,M[m],target=1400)
print('paint',time.time()-t0,'tris',S.tris())
S.add('collar',*mesh(at(torus((0,0,0),.292,.042),(0,-.015,1.60),rot('x',-10)),(-.4,-.45,1.45),(.4,.4,1.75),.01),M['gold'],target=2500)
S.add('sun',*mesh(at(cyl((0,0,0),.105,.030,.022,1),(0,-.345,1.475),rot('x',-12)),(-.15,-.45,1.3),(.15,-.25,1.62),.006),M['gold'],target=900)
S.stage((0,0,1.48),9.6,az=float(sys.argv[2]) if len(sys.argv)>2 else -26,el=10,lens=85,size=(520,620),spp=24)
S.render(sys.argv[1]); print('done',time.time()-t0,'tris',S.tris())
