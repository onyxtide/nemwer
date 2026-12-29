"""Node-based curves. A node is (x,y,dir_deg,h_in,h_out) for a smooth point, or
(x,y,(dir_in,dir_out),h_in,h_out) for a corner. Directions are travel directions, y down, 0=right, 90=down."""
import numpy as np
from geom import fmt,bez,dbez
def _u(a): a=np.radians(a); return np.array([np.cos(a),np.sin(a)])
def path(nodes,closed=True):
    segs=nodes_to_segs(nodes,closed)
    d='M'+fmt(segs[0][0][0])+' '+fmt(segs[0][0][1])
    for s in segs:
        # straight?
        d+='C'+' '.join(fmt(v) for q in s[1:] for v in q)
    return d+('Z' if closed else '')
def nodes_to_segs(nodes,closed=True):
    n=len(nodes); segs=[]
    for i in range(n if closed else n-1):
        a=nodes[i]; b=nodes[(i+1)%n]
        da=a[2][1] if isinstance(a[2],tuple) else a[2]
        db=b[2][0] if isinstance(b[2],tuple) else b[2]
        p0=np.array(a[:2],float); p3=np.array(b[:2],float)
        segs.append(np.array([p0,p0+_u(da)*a[4],p3-_u(db)*b[3],p3]))
    return segs
def curv(seg,t):
    p=seg; d1=dbez(p,[t])[0]; tt=t
    d2=6*(1-tt)*(p[2]-2*p[1]+p[0])+6*tt*(p[3]-2*p[2]+p[1])
    return (d1[0]*d2[1]-d1[1]*d2[0])/max(np.hypot(*d1)**3,1e-9)
def report(nodes,closed=True):
    s=nodes_to_segs(nodes,closed); n=len(s)
    for i in range(n):
        k0=curv(s[i-1],1) if (closed or i>0) else 0; k1=curv(s[i],0)
        print(i,nodes[i][:2],'smooth' if not isinstance(nodes[i][2],tuple) else 'corner','k_in %.4f k_out %.4f'%(k0,k1))
