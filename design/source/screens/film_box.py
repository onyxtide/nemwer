"""Only for the design canvas: the open box from 13 sides, and the lid coming down and up again, as sheets of small pictures.
python film_box.py turn|film [--quick]"""
import sys, math, time, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'3d')); sys.dont_write_bytecode=True
import bpy
from nemwer3d import studio, pictures
from nemwer3d.kit import Kit
from figures import cat, cat_in_box as B
OUT=Path(__file__).resolve().parents[2]/'screens/pages/img'; quick='--quick' in sys.argv; what=sys.argv[1]
def scene(asleep,lid_at,hide):
    studio.empty_scene(); kit=Kit(None,(),None)
    B.tray(kit); kit.group('box'); B.lid(kit); lid=kit.group('lid',**lid_at)
    B.machine(kit,asleep); (cat.sleep if asleep else cat.sit)(kit,B.FACETS); kit.group('cat',**(B.ASLEEP if asleep else B.AWAKE))
    if hide:
        for o in lid.children: o.visible_camera=False   # still there for the light and the reflections
    return lid
def film(size,samples): studio.stage(B.IN_FRONT,(size[0]//2,size[1]//2) if quick else size,samples//3 if quick else samples,lamps=B.LAMPS,**B.LOOK)
t0=time.time()
with tempfile.TemporaryDirectory() as t:
    t=Path(t); views=[]
    if what=='turn':
        scene(False,B.LID_ABOVE,True); film((780,624),44); s=bpy.context.scene; s.render.use_persistent_data=True
        centre=studio.group('walk'); bpy.context.view_layer.update()
        for o in list(bpy.data.objects):
            if o.type in('LIGHT','CAMERA'): here=o.matrix_world.copy(); o.parent=centre; o.matrix_world=here
        for i in range(13):
            centre.rotation_euler=(0,0,math.radians(-(i-6)*6)); p=t/f'{i:02d}.png'; studio.shoot(p); views.append(p)
        pictures.sheet(views,5,OUT/('turn-quick.webp' if quick else 'box-turn.webp'))
    else:
        N=16; up,shut=B.LID_ABOVE,dict(at=(0,0,0.02),turned=(0,0,0)); top=3.30
        ease=lambda u: u*u*(3-2*u)
        for asleep in(False,True):
            lid=scene(asleep,up,False); film((640,512),40); bpy.context.scene.render.use_persistent_data=True
            for i in range(N):
                u=(i+1)/N if not asleep else 1-(i+1)/N        # 1 = shut
                w=ease(u); a=up['at']; lid.location=(a[0]*(1-w),a[1]*(1-w),top*(1-w)+0.02*w); lid.rotation_euler=tuple(math.radians(d*(1-w)) for d in up['turned'])
                p=t/f'{int(asleep)}{i:02d}.png'; studio.shoot(p); views.append(p)
        pictures.sheet(views,8,OUT/('film-quick.webp' if quick else 'box-film.webp'))
print(what,'quick' if quick else '',round(time.time()-t0),'seconds')
