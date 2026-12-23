"""An animal cell, cut open. True arrangement, simplified shapes, matte colours by role."""
import numpy as np
from sdf import *
from creature import *
RX, RY, RZ = 1.62, 1.30, .86
def build(S, M, name='animal_cell', parent=None, gold=None):
    root = S.empty(name, parent); P = {}
    def part(n): P[n] = Figure(S, M, n, root); return P[n]
    wob = lambda p: .030*np.sin(3.1*p[...,0]+.6)*np.cos(2.7*p[...,1])
    outer = lambda p: ellipsoid((0,0,0), (RX,RY,RZ))(p)+wob(p); inner = lambda p: ellipsoid((0,0,0), (RX-.105,RY-.105,RZ-.105))(p)+wob(p)
    cut = lambda p: p[...,2]
    m = part('cell_membrane'); m.solid(ssub(.02, lambda p: -smin(-outer(p), -cut(p), .05), inner), (-1.75,-1.42,-.95), (1.75,1.42,.05), .024, 'mblue', 7000)
    cy = part('cytoplasm'); top = -.13; cy.solid(inter(lambda p: inner(p)-.055, lambda p: p[...,2]-top), (-1.65,-1.32,-.85), (1.65,1.32,top+.03), .028, 'sky', 3000)
    # nucleus, cut to show the nucleolus
    nc = (-.42,.14,.02); R = .52; wedge = lambda p: np.maximum(-(p[...,0]-nc[0]-.03), np.maximum((p[...,1]-nc[1]+.02), -(p[...,2]-nc[2]+.02)))
    n = part('nucleus'); shell = sub(sphere(nc,R), sphere(nc,R-.055)); core = sphere(nc, R-.050)
    n.solid(ssub(.012, shell, wedge), (-1.0,-.45,-.55), (.16,.72,.60), .013, 'violet', 6000, 'envelope')
    n.solid(ssub(.012, core, wedge), (-.95,-.40,-.5), (.12,.68,.55), .016, 'sky' if False else 'ivory', 3000, 'inside')
    n.solid(sphere((nc[0]+.10,nc[1]-.10,nc[2]+.09), .155), (-.55,-.2,-.1), (-.12,.25,.32), .010, 'violet', 900, 'nucleolus')
    # rough endoplasmic reticulum: folded sheets round the nucleus, with ribosomes
    er = part('rough_er'); fs = []; dots = []; rng = np.random.default_rng(4)
    for i, (r, a0, a1) in enumerate(((.655,-150,62),(.775,-140,48),(.895,-126,30))):
        t = np.radians(np.linspace(a0,a1,40)); pts = np.c_[nc[0]+r*np.cos(t), nc[1]+r*.97*np.sin(t)]
        def sheet(p, pts=pts, i=i):
            q = p[...,:2]; best = None
            for k in range(len(pts)-1):
                a, b = pts[k].astype(np.float32), pts[k+1].astype(np.float32); ba = b-a; h = np.clip(((q-a)@ba)/(ba@ba),0,1); d = np.sqrt((((q-a)-h[...,None]*ba)**2).sum(-1)); best = d if best is None else np.minimum(best, d)
            zc = np.abs(p[...,2]-(.02-.03*i))-(.16-.02*i); return np.sqrt(np.maximum(best-.0,0)**2+np.maximum(zc,0)**2)-.034
        fs.append(sheet)
        for j in range(2, 38, 4): dots.append((pts[j][0], pts[j][1], .02-.03*i+.16-.02*i+.042))
    keep = lambda p: outer(p)+.13
    er.solid(inter(union(*fs), keep), (-1.45,-.95,-.22), (.62,1.05,.25), .017, 'mblue', 9000, 'sheets')
    dots = [d for d in dots if float(keep(np.array([[d]],np.float32))[0,0]) < -.02]
    er.solid(union(*[sphere(d,.028) for d in dots]), (-1.45,-.95,-.1), (.62,1.05,.32), .011, 'navy', 2600, 'ribosomes')
    # Golgi apparatus: a stack of curved sacs and the vesicles leaving it
    g = part('golgi_apparatus'); gs = []
    for i in range(5):
        L = .30-.022*abs(i-1.6); x0 = .74+.085*i; pts = [(x0+.055*(1-(u/L)**2)+.0, .60+u*.98, -.02+.02*i) for u in np.linspace(-L,L,14)]
        w = tube(pts, np.r_[.050,np.full(12,.034),.050]); gs.append(lambda p, w=w, i=i: w(np.stack([p[...,0], p[...,1], (p[...,2]+.02-.02*i)*.42-.02+.02*i], -1)))
    g.solid(union(*gs), (.62,.12,-.20), (1.30,1.06,.24), .013, 'leaf', 6000, 'stack')
    g.solid(union(sphere((1.18,.28,.0),.050), sphere((1.24,.44,.03),.042), sphere((1.10,.17,-.02),.040)), (1.0,.08,-.1), (1.32,.52,.12), .010, 'leaf', 700, 'vesicles')
    # mitochondria, cut along the top to show the folded inner membrane
    mi = part('mitochondria')
    for i, (c, ang, L) in enumerate((((.60,-.68,.0), 20, .24), ((-.78,-.86,-.02), -24, .20), ((1.24,-.16,-.02), 80, .20))):
        Rm = rot('z', ang); body = at(lambda p, L=L: ln(np.stack([np.maximum(np.abs(p[...,0])-L,0), p[...,1], p[...,2]],-1))-.145, c, Rm)
        scoop = at(lambda p, L=L: np.maximum(ln(np.stack([np.maximum(np.abs(p[...,0])-L,0), p[...,1], p[...,2]],-1))-.112, .035-p[...,2]), c, Rm)
        lo, hi = np.array(c)-.42, np.array(c)+.42; mi.solid(ssub(.012, inter(body, at(lambda p: p[...,2]-.085, c, Rm)), scoop), lo, hi, .012, 'mgold' if gold == 'mitochondria' else 'ember', 3000)
        z = [((-L-.06)+(2*L+.12)*k/8, (.072 if k % 2 else -.072), .045) for k in range(9)]; fold = at(tube(spline(z,60), np.full(len(spline(z,60)), .021)), c, Rm); mi.solid(fold, lo, hi, .010, 'ivory', 1500)
    # lysosomes and the centrosome
    ly = part('lysosomes'); ly.solid(union(sphere((.16,-.92,-.02),.105), sphere((-.02,1.0,-.02),.090), sphere((.42,.98,-.04),.070)), (-.2,-1.1,-.16), (.55,1.12,.12), .012, 'violet', 1500)
    ce = part('centrosome')
    for j, (c, ax) in enumerate((((.62,-.04,.02),0), ((.78,.06,.02),1))):
        tubes = []
        for k in range(9):
            t = 2*np.pi*k/9; o = np.array([np.cos(t),np.sin(t)])*.050; a = np.array(c, float); b = a.copy(); I = [q for q in range(3) if q != ax]
            a[I[0]] += o[0]; b[I[0]] += o[0]; a[I[1]] += o[1]; b[I[1]] += o[1]; a[ax] -= .085; b[ax] += .085; tubes.append(capsule(a, b, .017))
        ce.solid(union(*tubes), np.array(c)-.16, np.array(c)+.16, .008, 'navy', 1800)
    return root, P
