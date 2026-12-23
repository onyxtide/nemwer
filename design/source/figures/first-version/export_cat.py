"""The cat in the box as one GLB: parts by name, first pose lid open and cat awake, one animation "fall-asleep"."""
import bpy, math, json, struct, sys, numpy as np
from mathutils import Euler, Vector
import studio as S
OUT=sys.argv[1]
S.reset(); M=S.materials()
# lighter meshes: every part gets its own budget of triangles
BUD={'cat_body':11500,'cat_asleep_body':9000,'cat_collar':620,'cat_sun':260,'cat_asleep_sun':260,'box_1':2600,'lid_1':800,'lid_ring':420,'lid_knob':300,'detector_stand':760,'detector_tube':620,'detector_dialrim':300,'detector_dial':180,'atom_1':420,'atom_holder':520,'hammer_arm':420,'hammer_head':360,'flask_glass':3400,'flask_liquid':340,'flask_rim':420}
_add=S.add
def add(name,v,f,mat,ratio=None,parent=None,smooth=True,target=None):
    t=BUD.get(name)
    if t is None: t=min(target or 900,300 if 'ear_' in name else 230 if ('eye' in name or 'line' in name or 'white' in name) else 190)
    return _add(name,v,f,mat,None,parent,smooth,t)
S.add=add
import catbox, cat
from creature import Figure
from sdf import *
root,N=catbox.build(S,M,'awake',all_nodes=True)
O=bpy.data.objects
# the needle becomes a part of its own, so that it can swing
X,Y=.86,.10
bpy.data.objects.remove(O['detector_needle'],do_unlink=True)
Nd=Figure(S,M,'needle',N['detector'].root); Nd.root.location=(X+.03,Y-.222,1.68)
BUD['needle_1']=90; Nd.solid(capsule((0,0,0),(0,0,.095),.011),(-.02,-.02,-.02),(.02,.02,.12),.004,'ember',200)
G=Figure(S,M,'spill',root); BUD['spill_1']=180; fx=X+.50
G.root.location=(fx-.55,Y-.42,.094); G.solid(ellipsoid((0,0,0),(.30,.17,.018)),(-.35,-.2,-.03),(.35,.2,.03),.010,'violet',500)
O['cat_asleep'].name='cat-asleep'; O['cat'].name='cat-awake'
top=S.empty('cat',root)
for n in('cat-awake','cat-asleep'): O[n].parent=top
liq=S.empty('liquid',N['flask'].root); O['flask_liquid'].parent=liq
def join(emp,name):
    ms=[o for o in emp.children if o.type=='MESH']
    for o in O: o.select_set(False)
    for o in ms: o.select_set(True)
    bpy.context.view_layer.objects.active=ms[0]
    if len(ms)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; m=o.data; m.name=name; loc,rot,sca=emp.location.copy(),emp.rotation_euler.copy(),emp.scale.copy(); par=emp.parent; kids=[c for c in emp.children if c is not o]
    # the mesh takes the place of the empty, so the name sits on the mesh node itself
    o.parent=par; o.location,o.rotation_euler,o.scale=loc,rot,sca
    for c in kids: c.parent=o
    bpy.data.objects.remove(emp,do_unlink=True); o.name=name; return o
P={}
for e in ('cat-awake','cat-asleep','box','lid','detector','needle','atom','hammer','flask','liquid','spill'): P[e]=join(O[e],e)
root.name='schrodinger-cat'; bpy.context.view_layer.update()
OPEN=((.62,2.30,0),(0,0,-9)); SHUT=((0,0,.03),(0,0,0))
P['lid'].location=OPEN[0]; P['lid'].rotation_euler=tuple(math.radians(a) for a in OPEN[1])
P['needle'].rotation_euler=(0,math.radians(-38),0)
tri={k:S.tris([o]) for k,o in P.items()}; print(tri,'total',sum(tri.values()))
S.export(OUT,[o for o in O if o.type in('MESH','EMPTY')])
# ------------------------------------------------ the animation, written straight into the file
b=open(OUT,'rb').read(); jl=struct.unpack('<I',b[12:16])[0]; js=json.loads(b[20:20+jl]); bl=struct.unpack('<I',b[20+jl:24+jl])[0]; blob=bytearray(b[28+jl:28+jl+bl])
idx={n['name']:i for i,n in enumerate(js['nodes'])}
def acc(a,typ,mm=False):
    a=np.asarray(a,'<f4'); 
    while len(blob)%4: blob.append(0)
    js['bufferViews'].append(dict(buffer=0,byteOffset=len(blob),byteLength=a.nbytes)); blob.extend(a.tobytes())
    d=dict(bufferView=len(js['bufferViews'])-1,componentType=5126,count=len(a),type=typ)
    if mm: d['min'],d['max']=[float(a.min())],[float(a.max())]
    js['accessors'].append(d); return len(js['accessors'])-1
ch,sm=[],[]
def track(node,path,t,v,mode='LINEAR'):
    sm.append(dict(input=acc(t,'SCALAR',True),output=acc(v,{'translation':'VEC3','scale':'VEC3','rotation':'VEC4'}[path]),interpolation=mode)); ch.append(dict(sampler=len(sm)-1,target=dict(node=idx[node],path=path)))
loc=lambda v:[v[0],v[2],-v[1]]
def quat(d): q=Euler([math.radians(a) for a in d],'XYZ').to_quaternion(); return [q.x,q.z,-q.y,q.w]
ease=lambda u:u*u*(3-2*u); fall=lambda u:u*u
def move(node,keys,what,curve=ease,n=14):
    """keys: (time, value) ...; every stretch between two different values is drawn out smoothly"""
    T,V=[],[]
    for (t0,a),(t1,z) in zip(keys,keys[1:]):
        m=1 if a==z else n
        for i in range(m): u=i/m; T.append(t0+(t1-t0)*u); w=curve(u); V.append([p+(q-p)*w for p,q in zip(a,z)])
    T.append(keys[-1][0]); V.append(list(keys[-1][1])); track(node,what,T,[loc(v) if what=='translation' else quat(v) for v in V])
END=5.6
sm3=lambda a,b,u: ease(min(max((u-a)/(b-a),0),1))
def lid(u):
    """u = 0: the lid stands behind the box. It rises, passes over the cat and comes down. u = 1: shut"""
    k=sm3(.30,.66,u); z=2.72*sm3(0,.40,u)-(2.72-.03)*sm3(.60,1,u); return [OPEN[0][0]*(1-k),OPEN[0][1]*(1-k),z],[0,0,OPEN[1][2]*(1-k)]
LT=[0]+[.4+1.7*i/26 for i in range(27)]+[3.5+1.7*i/26 for i in range(27)]+[END]; LU=[0]+[i/26 for i in range(27)]+[1-i/26 for i in range(27)]+[0]
track('lid','translation',LT,[loc(lid(u)[0]) for u in LU]); track('lid','rotation',LT,[quat(lid(u)[1]) for u in LU])
move('needle',[(0,(0,-38,0)),(2.2,(0,-38,0)),(2.4,(0,40,0)),(END,(0,40,0))],'rotation')
move('hammer',[(0,(0,-24,0)),(2.4,(0,-24,0)),(2.65,(0,17,0)),(END,(0,17,0))],'rotation',fall)
F0=((fx,Y-.05,.10),(0,0,0)); F1=((fx-.06,Y-.22,.27),(12,-97,-28))
move('flask',[(0,F0[0]),(2.65,F0[0]),(2.9,F1[0]),(END,F1[0])],'translation',fall); move('flask',[(0,F0[1]),(2.65,F0[1]),(2.9,F1[1]),(END,F1[1])],'rotation',fall)
on,off=[1,1,1],[1e-4]*3; a1=[.80]*3; s1=[.82]*3
track('liquid','scale',[0,2.8],[on,off],'STEP'); track('spill','scale',[0,2.8],[off,on],'STEP')
track('cat-awake','scale',[0,3.0],[a1,off],'STEP'); track('cat-asleep','scale',[0,3.0],[off,s1],'STEP')
# the first pose without the animation is the awake one as well
for n in('cat-asleep','spill'): js['nodes'][idx[n]]['scale']=off
js['animations']=[dict(name='fall-asleep',channels=ch,samplers=sm)]
js['asset']['copyright']='Nemwer, CC BY-SA 4.0'; js['asset']['generator']='Nemwer figures: signed distance modelling in Python (numpy, scikit-image), Blender '+bpy.app.version_string
while len(blob)%4: blob.append(0)
js['buffers'][0]['byteLength']=len(blob); jb=json.dumps(js,separators=(',',':')).encode(); jb+=b' '*(-len(jb)%4)
open(OUT,'wb').write(struct.pack('<4sII',b'glTF',2,12+8+len(jb)+8+len(blob))+struct.pack('<I4s',len(jb),b'JSON')+jb+struct.pack('<I4s',len(blob),b'BIN\0')+bytes(blob))
print('nodes',[n['name'] for n in js['nodes']],'size',round((28+len(jb)+len(blob))/1e6,3),'MB', 'extensions',js.get('extensionsUsed'))
