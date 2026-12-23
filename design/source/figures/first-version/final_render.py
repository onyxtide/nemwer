import sys, time, math, bpy; import studio as S
def job(n):
    t0=time.time(); S.reset(); M=S.materials(); W=dict(spp=64)
    if n.startswith('box-'):
        import catbox; st=n[4:]; r,N=catbox.build(S,M,st); l=N['lid'].root
        if st!='closed': l.location=(-.35,.40,2.86); l.rotation_euler=(math.radians(-5),math.radians(-8),math.radians(4))
        else:
            for o in bpy.data.objects:
                if o.name.split('_')[0] in('cat','detector','atom','hammer','flask'): o.hide_render=True
        S.stage((0,-.05,1.20),11.2,az=-16,el=15,lens=80,size=(1050,840),scale=1.35,**W)
    elif n=='cat': import cat; cat.awake(S,M); S.stage((.02,0,1.42),9.8,az=-26,el=9,lens=85,size=(900,1125),**W)
    elif n=='cat-asleep': import cat; cat.asleep(S,M); S.stage((-.02,-.05,.66),8.4,az=-20,el=15,lens=85,size=(1050,840),**W)
    elif n in('bull','bull-front','bull-sun'):
        import bull; bull.build(S,M)
        for o in bpy.data.objects:
            if n=='bull-front' and o.name=='bull_sun': o.hide_render=True
            if n=='bull-sun' and o.name!='bull_sun' and o.type=='MESH': o.hide_render=True
        if n=='bull': S.stage((-.02,.25,1.56),12.2,az=-32,el=13,lens=85,size=(900,1125),**W)
        else: S.stage((0,.1,1.62),12.0,az=0,el=9,lens=85,size=(900,1125),floor=n!='bull-sun',**W)
    elif n=='rabbit': import rabbit; rabbit.build(S,M); S.stage((0,0,1.36),9.4,az=-24,el=9,lens=85,size=(900,1125),**W)
    elif n=='cell': import cell; r,P=cell.build(S,M); r.location=(0,0,.90); S.stage((0,0,.74),10.4,az=-14,el=44,lens=85,size=(1400,1120),scale=1.1,**W)
    S.render(f'out/final/{n}.png'); print('OK',n,round(time.time()-t0),'s',S.tris(),flush=True)
for n in sys.argv[1:]: job(n)
