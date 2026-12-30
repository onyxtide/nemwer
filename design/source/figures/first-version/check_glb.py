"""Open a finished GLB in an empty Blender scene, as a stranger would, and take small pictures at some moments of its animation."""
import bpy, sys, math, json, struct
import studio as S
f=sys.argv[1]; out=sys.argv[2]; times=[float(x) for x in sys.argv[3].split(',')]
az,el,dist,tx,ty,tz=[float(x) for x in (sys.argv[4] if len(sys.argv)>4 else '-17,14,12.4,.16,.55,1.24').split(',')]
S.reset(); bpy.context.scene.render.fps=50
bpy.ops.import_scene.gltf(filepath=f)
O=[o for o in bpy.context.scene.objects if o.type=='MESH']
dg=bpy.context.evaluated_depsgraph_get()
tot=0
for o in O: o.data.calc_loop_triangles(); tot+=len(o.data.loop_triangles)
print('CHECK triangles',tot,'objects',[o.name for o in bpy.context.scene.objects],'actions',[a.name for a in bpy.data.actions],'images',[(i.name,tuple(i.size)) for i in bpy.data.images])
print('CHECK materials',[m.name for m in bpy.data.materials])
S.stage((tx,ty,tz),dist,az=az,el=el,lens=80,scale=1.45,spp=8,size=tuple(int(v) for v in (sys.argv[5] if len(sys.argv)>5 else '420,336').split(',')))
for t in times:
    bpy.context.scene.frame_set(int(round(t*50)))
    S.render(f'{out}-{t:.1f}.png'); print('CHECK',t)
