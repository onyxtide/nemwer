import sys, time, math, bpy; import studio as S
which=sys.argv[1]; N=24; t0=time.time(); S.reset(); M=S.materials()
if which=='cat': import cat; cat.awake(S,M); T=dict(target=(.02,0,1.42),dist=9.8,az=-26,el=9,lens=85)
elif which=='rabbit': import rabbit; rabbit.build(S,M); T=dict(target=(0,0,1.36),dist=9.4,az=-24,el=9,lens=85)
e=bpy.data.objects.new('spin',None); bpy.context.scene.collection.objects.link(e); bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    if o is not e and o.parent is None: m=o.matrix_world.copy(); o.parent=e; o.matrix_world=m
S.stage(T['target'],T['dist'],az=T['az'],el=T['el'],lens=T['lens'],size=(480,600),spp=28)
for i in range(N):
    e.rotation_euler=(0,0,math.radians(360/N*i)); S.render(f'out/turn/{which}-{i:02d}.png')
print('OK turn',which,round(time.time()-t0),'s',flush=True)
