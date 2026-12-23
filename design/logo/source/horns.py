"""Horns drawn from a heading profile, so curvature is continuous along the whole horn."""
from geom import *
from scipy.interpolate import PchipInterpolator, CubicSpline
def spine_from_heading(keys, n=1200):
    """keys: [(s,deg)] heading measured with y up; returns unit-length polyline starting at 0,0 (y down)"""
    s=np.linspace(0,1,n); k=np.array(keys,float)
    th=np.radians(CubicSpline(k[:,0],k[:,1],bc_type=((1,(k[1,1]-k[0,1])/(k[1,0]-k[0,0])),(1,(k[-1,1]-k[-2,1])/(k[-1,0]-k[-2,0]))))(s))
    dx=np.cos(th);dy=-np.sin(th); ds=1/(n-1)
    x=np.r_[0,np.cumsum((dx[1:]+dx[:-1])/2*ds)]; y=np.r_[0,np.cumsum((dy[1:]+dy[:-1])/2*ds)]
    return np.c_[x,y]
def horn_from(keys,base,tip,width,tol=0.25,n=500,cap0='flat'):
    """fit unit spine so it starts at base and ends at tip using independent x/y scale (affine keeps smoothness)"""
    U=spine_from_heading(keys); base=np.array(base,float); tip=np.array(tip,float)
    sx=(tip[0]-base[0])/U[-1,0]; sy=(tip[1]-base[1])/U[-1,1]
    P=base+U*[sx,sy]
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],n)
    P=np.c_[np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])]
    T=np.gradient(P,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.c_[-T[:,1],T[:,0]]
    s=u/d[-1]; w=np.nan_to_num(np.array([width(min(max(x,0),1)) for x in s]))/2
    L=P+N*w[:,None]; R=P-N*w[:,None]
    a=fit(L,tol); b=fit(R[::-1],tol)
    return a,b,(sx,sy)
def horn_d(*a,**k):
    A,B,_=horn_from(*a,**k)
    return segs_d(A)+f'L{fmt(B[0][0][0])} {fmt(B[0][0][1])}'+segs_d(B,move=False)+'Z'
def tw(w0,p=2.0,k=0.9): return lambda s:w0*max(0,1-s**p)**k
