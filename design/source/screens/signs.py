"""One sign per subject, cut from the shapes of the logo: tapering strokes, leaves, and exactly one disc.
64 x 64 grid. The disc is the learner's sun in that subject: hollow before they start, gold once they have."""
import numpy as np, math
from geom import fit, segs_d, fmt
def spline(pts, n=80):
    P=np.array(pts,float); P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]; m=len(P)-3; k=max(8,n//m)
    for i in range(m):
        a,b,c,d=P[i:i+4]
        for t in np.linspace(0,1,k,endpoint=(i==m-1)): out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(out)
def T(pts, *w, smooth=True, n=80):
    """tapering stroke through points; w = full widths along the stroke; an end wider than 1.2 is rounded, a thinner one is a point"""
    P=spline(pts,n) if smooth and len(pts)>2 else np.array([np.array(pts[0])+(np.array(pts[1])-np.array(pts[0]))*t for t in np.linspace(0,1,12)]) if len(pts)==2 else np.array(pts,float)
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s=d/d[-1]; W=np.interp(s,np.linspace(0,1,len(w)),w)/2
    t=np.gradient(P,axis=0); t/=np.hypot(*t.T)[:,None]; N=np.c_[-t[:,1],t[:,0]]; L=P+N*W[:,None]; R=P-N*W[:,None]
    a=fit(L,.09); b=fit(R[::-1],.09); D=segs_d(a)
    r=W[-1]; D+=(f'A{fmt(r)} {fmt(r)} 0 0 0 ' if r>.6 else 'L')+f'{fmt(R[-1][0])} {fmt(R[-1][1])}'
    D+=segs_d(b,move=False); r=W[0]
    if r>.6: D+=f'A{fmt(r)} {fmt(r)} 0 0 0 {fmt(L[0][0])} {fmt(L[0][1])}'
    return D+'Z'
def leaf(p0, p1, w, bend=0):
    """leaf between two points, w = widest, bend pushes the middle sideways"""
    p0,p1=np.array(p0,float),np.array(p1,float); v=p1-p0; n=np.array([-v[1],v[0]])/np.hypot(*v); k=.5
    q=lambda p:f'{fmt(p[0])} {fmt(p[1])}'; a=n*(w*.667+bend); b=n*(-w*.667+bend)
    return f'M{q(p0)}C{q(p0+v*.25+a)} {q(p0+v*.75+a)} {q(p1)}C{q(p1-v*.25+b)} {q(p1-v*.75+b)} {q(p0)}Z'
def ring(cx,cy,r,w): return ('ring',cx,cy,r,w)
def arc(cx,cy,rx,ry,a0,a1,*w,rot=0,n=60):
    t=np.radians(np.linspace(a0,a1,n)); x=rx*np.cos(t); y=ry*np.sin(t); c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    return T(np.c_[cx+x*c-y*s, cy+x*s+y*c],*w,smooth=False)
S={}
S['mathematics']=((39,28,7),[T([(12,7),(12,53.5)],1.6,5),T([(9.6,52),(57,52)],5,1.6),T([(18.5,44.5),(24.5,42.8),(30,38.4)],1,4.6),T([(46,17.8),(50,11.5),(52.5,6)],4.6,3.4)])
S['physics']=((47,43,8.5),[T([(17,8.5),(47,8.5)],5,5),T([(32,10),(41.8,32.2)],3.4,3.4),T([(11,39),(15.5,49),(24,56),(36,58.5)],.8,4.4,5)])
amp=lambda x:40*math.exp(-((x-32)/14.6)**2)
wl=[(x,33-amp(x)*math.sin((x-32)*.262)) for x in np.linspace(1.5,20.3,40)]; wr=[(64-x,66-y) for x,y in wl]
S['quantum-mechanics']=((32,33,8.6),[T(wl,1,3.4,4.8,4.8,smooth=False),T(wr,1,3.4,4.8,4.8,smooth=False)])
S['quantum-computing']=((48.6,15.4,7),[arc(31,35,23.5,23.5,-24,280,4.8,4.8),arc(31,35,18.6,6.8,4,176,.8,4.4,.8),arc(31,35,18.6,6.8,192,254,.8,2.6,2.2),T([(31,35),(42.6,22)],6,3.4)])
def spiral(sg,r0=11.5,r1=29,turn=205,off=0,n=60):
    out=[]
    for k in np.linspace(0,1,n):
        a=math.radians(off+turn*k); r=r0+(r1-r0)*k**1.15; out.append((32+sg*r*math.cos(a),32+sg*r*.92*math.sin(a)))
    return out
S['astrophysics']=((32,32,7.6),[T(spiral(1,off=-60),5.4,6.4,4.2,.8,smooth=False),T(spiral(-1,off=-60),5.4,6.4,4.2,.8,smooth=False)])
S['space-science']=((32,32,13.5),[arc(32,32,30,9.5,28,152,1.2,5.4,1.2,rot=-22),arc(32,32,30,9.5,-30,24,.8,3.4,1.2,rot=-22),arc(32,32,30,9.5,156,210,1.2,3.4,.8,rot=-22)])
hx=[(32+25*math.sin(math.radians(60*k)),32-25*math.cos(math.radians(60*k))) for k in range(6)]
S['chemistry']=((32,32,8.4),[('hex',hx,5)])
S['biochemistry']=((46.5,17.5,8.2),[('bite',(27,36.5,23.5),(46.5,17.5,12.6))])
S['biophysics']=((32,14,7.4),[leaf((20,14),(20,58),13.5,2.4),leaf((44,58),(44,14),13.5,2.4),T([(2.5,29),(10.6,29)],4.4,4.4),T([(2.5,43),(10.6,43)],4.4,4.4),T([(53.4,29),(61.5,29)],4.4,4.4),T([(53.4,43),(61.5,43)],4.4,4.4)])
S['biology']=((50,14,7.2),[T([(32,60),(31.5,50),(27,40),(16.5,29),(12,8)],6.4,5.4,4.6,3.6,1.4),T([(32.4,46),(38,38),(45.5,32.5),(49,25.4)],5,4.6,4.2,3.6),T([(20.6,34.2),(28,26),(30.5,9)],4.2,3.6,1.4)])
cell=[(32+(26+1.7*math.sin(3*t+.4)+1.0*math.cos(2*t))*math.cos(t),32.5+(24+1.6*math.sin(3*t+.4))*math.sin(t)) for t in np.linspace(0,2*math.pi,73)]
S['cell-biology']=((26,29,8.6),[('blob',cell,4.8),leaf((38,46),(50,36),6.4),leaf((22,49),(31,46.2),4.8),('dot',44,24.5,2.7)])
hxl=lambda sg,a,b,n=50:[(32+sg*14.5*math.sin((y-32)/26*math.pi),y) for y in np.linspace(a,b,n)]
S['genetics']=((32,19,6.6),[T(hxl(1,4,60),2,5,5,5,2,smooth=False),T(hxl(-1,4,29.2),2,5,4.8,smooth=False),T(hxl(-1,34.8,60),4.8,5,2,smooth=False),T([(24,41),(40,41)],3.4,3.4),T([(23,49.5),(41,49.5)],3.4,3.4)])
S['neuroscience']=((25,24,8.2),[T([(18.4,15.6),(13.4,12.6),(10.6,5)],4.4,3.4,1),T([(14.6,24),(9,25),(3.4,21.5)],4.4,3.4,1),T([(18.2,32.2),(13,36),(10.4,43)],4.4,3.4,1),T([(28.2,14),(29.5,9.5),(35.5,4.8)],4.4,3.4,1),
   T([(32.4,31),(40,38),(44,45),(50.4,50.6)],5.2,4.4,4,4),T([(49.4,49.8),(54.6,49.2),(60.4,45)],3.8,3,1),T([(49.8,50.2),(52,55),(51.6,61)],3.8,3,1)])
S['bioinformatics']=((35.5,41.5,6.6),[T(a,5,5) for a in ([(8.5,12),(30,12)],[(40,12),(55.5,12)],[(8.5,26.5),(16,26.5)],[(26,26.5),(55.5,26.5)],[(8.5,41.5),(22.5,41.5)],[(48.5,41.5),(55.5,41.5)],[(8.5,56),(38,56)],[(48,56),(55.5,56)])])
S['marine-biology']=((53.4,12.6,7.2),[leaf((26,34.5),(2.5,17.5),13,-4.2),leaf((49.5,24),(28,34.5),12,-3.6),T([(27,31.5),(27.6,48)],6.6,12.5),T([(3,55),(12,52.4),(21,57.4),(32,53.6),(43,57.4),(52,52.4),(61,55)],1,4.6,4.8,4.6,1)])
S['botany']=((32,12.5,7.2),[T([(32,60),(32,24.4)],6,3.6),leaf((30.4,49),(6,24),14.5,2.6),leaf((58,24),(33.6,49),14.5,2.6)])
S['zoology']=((32,9.5,7),[('half',-1),('half',1),arc(32,31.8,10.5,9.5,198,342,1.2,6,1.2),T([(17.4,33.4),(9.4,29),(8.4,20.4)],3.8,3.2,1),T([(46.6,33.4),(54.6,29),(55.6,20.4)],3.8,3.2,1),T([(15.4,42),(5.4,42.4)],3.8,1.2),T([(48.6,42),(58.6,42.4)],3.8,1.2),T([(17,50.4),(10,54.4),(8.4,61.4)],3.8,3.2,1),T([(47,50.4),(54,54.4),(55.6,61.4)],3.8,3.2,1)])
S['medicine']=((49.5,25,8),[T([(9.5,6.5),(8,18),(12.5,28.5),(22,32),(31.5,28.5),(36,18),(34.5,6.5)],4.4,4.8,4.8,4.8,4.4),T([(22,33),(22.6,46),(29,55.6),(39.5,56.4),(47.4,49),(49.4,35.8)],5,4.6,4.4,4.4,4.2)])
S['pharmacology']=((50,48,8.4),[('capsule',)])
g=[]
for k in range(8):
    a=math.radians(45*k+22.5); u=np.array([math.sin(a),-math.cos(a)]); g.append(T([tuple(32+20.5*u),tuple(32+28*u)],9.4,7.4) if False else ('tooth',k))
S['engineering']=((32,32,7.4),[('gear',)])
S['agriculture']=((32,14,8),[T([(4,34.4),(18,29.6),(32,28.2),(46,29.6),(60,34.4)],1,4.4,4.8,4.4,1),T([(32,35.4),(32,60)],2.6,6.6),T([(24.4,36),(20.4,47),(14.6,59)],2.4,4.4,6.4),T([(39.6,36),(43.6,47),(49.4,59)],2.4,4.4,6.4),T([(16.6,38),(9.6,45.4),(2.6,51)],2.2,3.8,5),T([(47.4,38),(54.4,45.4),(61.4,51)],2.2,3.8,5)])
def poly_round(P,r):
    n=len(P); o=''
    for i in range(n):
        p=np.array(P[i]); a=np.array(P[i-1]); b=np.array(P[(i+1)%n]); u=(a-p)/np.hypot(*(a-p)); v=(b-p)/np.hypot(*(b-p)); s=p+u*r; e=p+v*r
        o+=('M' if i==0 else 'L')+f'{fmt(s[0])} {fmt(s[1])}Q{fmt(p[0])} {fmt(p[1])} {fmt(e[0])} {fmt(e[1])}'
    return o+'Z'
def draw(x):
    if isinstance(x,str): return f'<path d="{x}"/>'
    k=x[0]
    if k=='ring': return f'<circle cx="{x[1]}" cy="{x[2]}" r="{x[3]}" fill="none" stroke="currentColor" stroke-width="{x[4]}"/>'
    if k=='dot': return f'<circle cx="{x[1]}" cy="{x[2]}" r="{x[3]}"/>'
    if k=='hex': return f'<path d="{poly_round(x[1],5)}" fill="none" stroke="currentColor" stroke-width="{x[2]}" stroke-linejoin="round"/>'
    if k=='blob':
        P=np.array(x[1]); return f'<path d="{segs_d(fit(P,.12))}Z" fill="none" stroke="currentColor" stroke-width="{x[2]}" stroke-linejoin="round"/>'
    if k=='bite':
        (cx,cy,r),(bx,by,br)=x[1],x[2]; d=math.hypot(bx-cx,by-cy); a=(r*r-br*br+d*d)/(2*d); h=math.sqrt(r*r-a*a); ux,uy=(bx-cx)/d,(by-cy)/d; mx,my=cx+a*ux,cy+a*uy
        p1=(mx-h*uy,my+h*ux); p2=(mx+h*uy,my-h*ux); return f'<path d="M{fmt(p1[0])} {fmt(p1[1])}A{r} {r} 0 1 1 {fmt(p2[0])} {fmt(p2[1])}A{br} {br} 0 0 0 {fmt(p1[0])} {fmt(p1[1])}Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
    if k=='half':
        s=x[1]; f=lambda a:fmt(32+s*a); return f'<path d="M{f(1.7)} 33.4C{f(9)} 32.6 {f(16.6)} 36.4 {f(16.6)} 45C{f(16.6)} 54 {f(9.6)} 60 {f(1.7)} 61.4Z"/>'
    if k=='capsule':
        return '<g transform="rotate(-45 26 30)"><path d="M24.4 20.6H9.6a9.4 9.4 0 0 0 0 18.8H24.4Z"/><path d="M29.8 23H42.4a7 7 0 0 1 0 14H29.8Z" fill="none" stroke="currentColor" stroke-width="4.8" stroke-linejoin="round"/></g>'
    if k=='gear':
        n=8; ro,ri,o=28.6,22,''
        for i in range(n):
            c=360/n*i
            for a,r in ((-13.5,ri),(-8.2,ro),(8.2,ro),(13.5,ri)):
                t=math.radians(c+a); o+=('M' if not o else 'L')+f'{fmt(32+r*math.sin(t))} {fmt(32-r*math.cos(t))}'
        return f'<path fill-rule="evenodd" d="{o}ZM32 17.6a14.4 14.4 0 1 0 0 28.8a14.4 14.4 0 1 0 0-28.8Z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'
def svg(name, size=48, ink='#2F7FD6', gold='#E0A02C', started=True, attrs='aria-hidden="true"'):
    (cx,cy,r),parts=S[name]
    disc=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{gold}"/>' if started else f'<circle cx="{cx}" cy="{cy}" r="{fmt(r-1.6)}" fill="none" stroke="currentColor" stroke-width="3.2"/>'
    return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" fill="currentColor" style="color:{ink};display:block;flex:none" {attrs}>'+''.join(draw(p) for p in parts)+disc+'</svg>'
NAMES={'mathematics':'Mathematics','physics':'Physics','quantum-mechanics':'Quantum mechanics','quantum-computing':'Quantum computing','astrophysics':'Astrophysics','space-science':'Space science','chemistry':'Chemistry','biochemistry':'Biochemistry','biophysics':'Biophysics','biology':'Biology','cell-biology':'Cell biology','genetics':'Genetics','neuroscience':'Neuroscience','bioinformatics':'Bioinformatics','marine-biology':'Marine biology','botany':'Botany','zoology':'Zoology','medicine':'Medicine','pharmacology':'Pharmacology','engineering':'Engineering','agriculture':'Agriculture'}
AREAS=[('Maths and physics',['mathematics','physics','quantum-mechanics','quantum-computing']),('Space',['astrophysics','space-science']),('Chemistry',['chemistry','biochemistry','biophysics']),('Life',['biology','cell-biology','genetics','neuroscience','bioinformatics','marine-biology','botany','zoology']),('Medicine',['medicine','pharmacology']),('Building and growing',['engineering','agriculture'])]
if __name__=='__main__':
    h='<body style="margin:0;font:14px sans-serif;background:#fff;color:#0B1730"><div style="display:grid;grid-template-columns:repeat(7,150px);gap:22px 18px;padding:28px;width:1160px">'
    for i,n in enumerate(NAMES): h+=f'<div style="text-align:center"><div style="display:flex;gap:10px;align-items:end;justify-content:center">{svg(n,96,started=i%3!=2)}{svg(n,28,started=i%3!=2)}</div><div style="margin-top:8px">{NAMES[n]}</div></div>'
    h+='</div><div style="background:#0B1730;color:#F3EBDD;padding:24px 28px;display:flex;gap:20px;flex-wrap:wrap;width:1104px">'+''.join(svg(n,56,'#F3EBDD','#E9B44C') for n in NAMES)+'</div></body>'
    open('signs.html','w').write(h)
