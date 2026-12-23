"""Hand-drawn wordmark letters: N e m w e r. y down, baseline y=0, x-height -500, cap -700."""
from geom import *; from ops import *
import math
S=100   # stem
def tr(d,dx=0,dy=0,sx=1,sy=1):
    p=to_po(d); q=p.transform(sx,0,0,sy,dx,dy); return from_po(q)
def rot180(d,cx,cy):
    p=to_po(d); return from_po(p.transform(-1,0,0,-1,2*cx,2*cy))
def flipv(d,cy):
    p=to_po(d); q=p.transform(1,0,0,-1,0,2*cy); q.reverse(); return from_po(q)
XH=500
def arch(x,c,S=S,top=-512,th=90,spr=-300,join=-372):
    """arch springing from the right side of a stem whose right edge is x; counter width c; ends in a stem"""
    r=x+c; R=r+S; mid=x+c*0.56
    k=.58
    outer=f'M{x} {join}C{x+c*.10} {join-86} {mid-c*.30-6} {top} {mid+14} {top}C{R-62} {top} {R} {top+88} {R} {spr}V0H{r}'
    inner=f'V{spr+8}C{r} {top+th+46} {r-46} {top+th} {mid-8} {top+th}C{x+62} {top+th} {x} {top+th+58} {x} {spr+26}Z'
    return outer+inner
def n_stem(x,h=XH,S=S): return f'M{x} {-h}H{x+S}V0H{x}Z'
def m(c=178):
    d=n_stem(0); d=union(d,arch(S,c)); d=union(d,arch(S+c+S,c)); return d,3*S+2*c
def ms(c=190,S=S,top=-512,th=92):
    """spurless m: two equal round arches, symmetric left to right"""
    def a(x):
        R=(c+2*S)/2; r=c/2; cx=x+R; ry=R*1.0
        return f'M{x} 0V{top+R}A{R} {R} 0 0 1 {x+2*R} {top+R}V0H{x+2*R-S}V{top+R}A{r} {R-th} 0 0 0 {x+S} {top+R}V0Z'
    d=union(a(0),a(c+S)); return d,2*c+3*S
def e(R=262,th=92,side=100,bar=84,by=-268,cut='angled',cutgap=62):
    cx=R; cy=-250
    o=circ(cx,cy,R); 
    i=f'M{cx-R+side} {cy}A{R-side} {R-th} 0 1 1 {cx+R-side} {cy}A{R-side} {R-th} 0 1 1 {cx-R+side} {cy}Z'
    ring=diff(o,i)
    ring=union(ring,f'M{cx-R+side*.5} {by+0}H{cx+R-side*.5}V{by+bar}H{cx-R+side*.5}Z')
    y1=by+bar
    if cut=='angled':
        t=math.tan(math.radians(28)); ax,ay=cx+84,cy+84
        w=f'M{ax} {y1}H{cx+2*R}V{ay+(2*R-84)*t:.2f}L{ax} {ay}Z'
    else:
        w=f'M{cx+60} {y1}H{cx+2*R}V{y1+cutgap}H{cx+60}Z'
    return diff(ring,w),2*R
def r(w=176):
    d=n_stem(0); x=S
    top=-512; th=94
    a=f'M{x} -372C{x+14} -462 {x+70} {top} {x+146} {top}C{x+160} {top} {x+172} {top+1} {x+184} {top+4}V{top+4+96}C{x+170} {top+98} {x+158} {top+97} {x+144} {top+97}C{x+52} {top+97} {x} -350 {x} -262Z'
    return union(d,a),S+184
def rs(c=190,S=S,top=-512,th=92,reach=52):
    """spurless r: the first half of the m arch, cut upright"""
    R=(c+2*S)/2; r0=c/2
    d=f'M0 0V{top+R}A{R} {R} 0 0 1 {2*R} {top+R}V0H{2*R-S}V{top+R}A{r0} {R-th} 0 0 0 {S} {top+R}V0Z'
    X=R+reach
    keep=f'M-10 -900H{X}V{top+R+20}H{S+4}V10H-10Z'
    return inter(d,keep),X
def N(w=560,h=700,S=108):
    dg=f'M0 {-h}H{S+22}L{w} 0H{w-S-22}L0 {-h}Z'
    dg=f'M0 {-h}H{S+16}L{w} {-2}V0H{w-S-16}L0 {-h+2}Z'
    return union(union(f'M0 {-h}H{S}V0H0Z',f'M{w-S} {-h}H{w}V0H{w-S}Z'),dg),w
def word(kind='wave',track=0,ecut='angled',rkind='spur',letters='Nemwer',gaps=None):
    md,mw=(m() if kind=='plain' else ms())
    wd=flipv(md,-250) if kind!='plain' else rot180(md,mw/2,-250)
    G={'N':N(),'e':e(cut=ecut),'m':(md,mw),'w':(wd,mw),'r':r() if rkind=='spur' else rs()}
    gp={'Ne':64,'em':66,'mw':84,'we':62,'er':66}
    if gaps: gp.update(gaps)
    x=0;out=[]
    for i,c in enumerate(letters):
        d,w=G[c]; out.append(tr(d,x,0))
        x+=w+(gp[letters[i:i+2]]+track if i<len(letters)-1 else 0)
    return out,x
if __name__=='__main__':
    import subprocess
    body='<body style="margin:0;background:#0B1730;padding:40px">'
    for kw in (dict(),dict(ecut='flat'),dict(rkind='s'),dict(rkind='s',ecut='flat')):
        d,w=word(**kw)
        body+=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 -740 {w+40:.0f} 780" style="display:inline-block;width:900px;margin:0 40px 40px 0"><path d="{"".join(d)}" fill="#F3EBDD"/></svg>'
    open('word.html','w').write(body)
    subprocess.run(['node','render.js','word.html','word.png','1960','640'])
