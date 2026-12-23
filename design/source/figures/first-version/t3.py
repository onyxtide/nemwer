import sys, time, math; t0=time.time(); import catbox, studio as S
S.reset(); M=S.materials(); st=sys.argv[1]; r,N=catbox.build(S,M,st)
if st!='closed':
    l=N['lid'].root; l.location=(-.35,.35,3.02); l.rotation_euler=(math.radians(-6),math.radians(-9),math.radians(4))
else:
    for o in list(__import__('bpy').data.objects):
        if o.name.startswith('cat') : o.hide_render=True
big = len(sys.argv)>3
S.stage((0,-.05,1.38),12.4,az=-16,el=15,lens=80,size=(1400,1120) if big else (560,448),spp=96 if big else 20,scale=1.35)
S.render(sys.argv[2]); print(st,'done',round(time.time()-t0),'s tris',S.tris())
