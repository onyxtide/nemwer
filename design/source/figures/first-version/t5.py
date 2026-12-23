import sys, time; t0=time.time(); import studio as S, cell
S.reset(); M=S.materials(); r,P=cell.build(S,M); r.location=(0,0,.90)
big=len(sys.argv)>2
S.stage((0,0,.72),10.2,az=-14,el=44,lens=85,size=(1400,1120) if big else (700,560),spp=96 if big else 24,scale=1.1); S.render(sys.argv[1]); print('cell done',round(time.time()-t0),'s tris',S.tris(), {k:S.tris([c for c in p.root.children]) for k,p in P.items()})
