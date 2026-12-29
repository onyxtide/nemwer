"""Small vector-drawing helpers: tapered strokes, curve fitting, booleans, SVG output."""
import numpy as np, math
import pathops

# ---------- cubic bezier basics ----------
def bez(p, t):
    p = np.asarray(p, float); t = np.atleast_1d(t)[:, None]
    return ((1-t)**3)*p[0] + 3*((1-t)**2)*t*p[1] + 3*(1-t)*t*t*p[2] + t**3*p[3]
def dbez(p, t):
    p = np.asarray(p, float); t = np.atleast_1d(t)[:, None]
    return 3*((1-t)**2)*(p[1]-p[0]) + 6*(1-t)*t*(p[2]-p[1]) + 3*t*t*(p[3]-p[2])

def sample_spine(segs, n=400):
    """segs: list of 4-point cubics. returns arc-length-even points, unit tangents, s in 0..1"""
    P=[];D=[]
    for s in segs:
        t=np.linspace(0,1,600); P.append(bez(s,t)); D.append(dbez(s,t))
    P=np.vstack(P);D=np.vstack(D)
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    keep=np.r_[True,np.diff(d)>1e-9]; P,D,d=P[keep],D[keep],d[keep]
    u=np.linspace(0,d[-1],n)
    pts=np.c_[np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])]
    tan=np.c_[np.interp(u,d,D[:,0]),np.interp(u,d,D[:,1])]
    tan/=np.hypot(*tan.T)[:,None]
    return pts,tan,u/d[-1],d[-1]

# ---------- Schneider curve fitting ----------
def _fit_once(pts,u,t1,t2):
    b0=(1-u)**3;b1=3*u*(1-u)**2;b2=3*u*u*(1-u);b3=u**3
    A1=b1[:,None]*t1;A2=b2[:,None]*t2
    C=np.array([[np.sum(A1*A1),np.sum(A1*A2)],[np.sum(A1*A2),np.sum(A2*A2)]])
    tmp=pts-((b0+b1)[:,None]*pts[0]+(b2+b3)[:,None]*pts[-1])
    X=np.array([np.sum(A1*tmp),np.sum(A2*tmp)])
    det=np.linalg.det(C); L=np.hypot(*(pts[-1]-pts[0]))
    if abs(det)>1e-12: a1,a2=np.linalg.solve(C,X)
    else: a1=a2=L/3
    if a1<1e-6*L or a2<1e-6*L: a1=a2=L/3
    return np.array([pts[0],pts[0]+t1*a1,pts[-1]+t2*a2,pts[-1]])
def _reparam(c,pts,u):
    d=bez(c,u)-pts; d1=dbez(c,u)
    p=c; tt=u[:,None]
    d2=6*(1-tt)*(p[2]-2*p[1]+p[0])+6*tt*(p[3]-2*p[2]+p[1])
    num=np.sum(d*d1,1); den=np.sum(d1*d1,1)+np.sum(d*d2,1)
    den[np.abs(den)<1e-12]=1e-12
    return np.clip(u-num/den,0,1)
def fit(pts,tol=0.25,t1=None,t2=None,depth=0):
    pts=np.asarray(pts,float)
    k=min(6,len(pts)-1)
    if t1 is None: v=pts[k]-pts[0]; v=pts[1]-pts[0]; t1=v/np.hypot(*v)
    if t2 is None: v=pts[-2]-pts[-1]; t2=v/np.hypot(*v)
    if len(pts)<=3:
        L=np.hypot(*(pts[-1]-pts[0]))/3
        return [np.array([pts[0],pts[0]+t1*L,pts[-1]+t2*L,pts[-1]])]
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; u=d/d[-1]
    best=None
    for _ in range(40):
        c=_fit_once(pts,u,t1,t2); e=np.hypot(*(bez(c,u)-pts).T)
        if best is None or e.max()<best[0]: best=(e.max(),c,int(e.argmax()))
        if e.max()<tol: return [c]
        u=np.maximum.accumulate(_reparam(c,pts,u))
    if depth>10: return [best[1]]
    i=min(max(best[2],3),len(pts)-4)
    v=pts[i+1]-pts[i-1]; v/=np.hypot(*v)
    return fit(pts[:i+1],tol,t1,-v,depth+1)+fit(pts[i:],tol,v,t2,depth+1)

def fmt(x): 
    s=f'{x:.2f}'.rstrip('0').rstrip('.'); return '0' if s=='-0' else s
def segs_d(segs,move=True):
    out=[]
    if move: out.append('M'+fmt(segs[0][0][0])+' '+fmt(segs[0][0][1]))
    for s in segs:
        out.append('C'+' '.join(fmt(v) for q in s[1:] for v in q))
    return ''.join(out)

# ---------- tapered stroke ----------
def taper(spine,width,tol=0.2,cap0='flat',cap1='point',n=500):
    """spine: list of cubics; width(s)-> full width. returns svg path d"""
    P,T,s,L=sample_spine(spine,n)
    N=np.c_[-T[:,1],T[:,0]]
    w=np.nan_to_num(np.array([np.real(width(min(max(float(x),0.0),1.0))) for x in s]))/2
    # true envelope correction for changing width
    dw=np.gradient(w,s*L); 
    Lp=P+N*w[:,None]; Rp=P-N*w[:,None]
    def tan(Q): 
        v0=Q[1]-Q[0]; v1=Q[-2]-Q[-1]; return v0/np.hypot(*v0),v1/np.hypot(*v1)
    a=fit(Lp,tol); b=fit(Rp[::-1],tol)
    d=segs_d(a)
    if cap1=='round' and w[-1]>0.01:
        r=fmt(w[-1]); d+=f'A{r} {r} 0 0 0 {fmt(Rp[-1][0])} {fmt(Rp[-1][1])}'
    else: d+=f'L{fmt(Rp[-1][0])} {fmt(Rp[-1][1])}'
    d+=segs_d(b,move=False)
    if cap0=='round':
        r=fmt(w[0]); d+=f'A{r} {r} 0 0 0 {fmt(Lp[0][0])} {fmt(Lp[0][1])}'
    return d+'Z'

def mirror_d(d,cx=500):
    """mirror an absolute M/L/C/Z/A path horizontally about x=cx"""
    import re
    tok=re.findall(r'[MLCZAHVQ]|-?\d*\.?\d+(?:e-?\d+)?',d)
    out=[];i=0;cmd=None
    while i<len(tok):
        if tok[i].isalpha(): cmd=tok[i]; out.append(cmd); i+=1; 
        if cmd=='Z': continue
        if cmd in 'MLCQ':
            n={'M':2,'L':2,'C':6,'Q':4}[cmd]; v=list(map(float,tok[i:i+n])); i+=n
            out.append(' '.join(fmt(2*cx-x) if k%2==0 else fmt(x) for k,x in enumerate(v))+' ')
        elif cmd=='A':
            v=list(map(float,tok[i:i+7])); i+=7
            v[4]=1-v[4]; v[5]=2*cx-v[5]
            out.append(' '.join(fmt(x) for x in v)+' ')
        elif cmd=='H': out.append(fmt(2*cx-float(tok[i]))+' '); i+=1
        elif cmd=='V': out.append(fmt(float(tok[i]))+' '); i+=1
    return ''.join(out)
def circ(cx,cy,r): 
    return f'M{fmt(cx-r)} {fmt(cy)}A{fmt(r)} {fmt(r)} 0 1 1 {fmt(cx+r)} {fmt(cy)}A{fmt(r)} {fmt(r)} 0 1 1 {fmt(cx-r)} {fmt(cy)}Z'
