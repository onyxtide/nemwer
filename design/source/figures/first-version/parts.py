"""The parts of every animal in the order in which they get polished: from the feet up, the eyes last."""
import numpy as np
from sdf import rot, V
CAT = ['cat-paws','cat-tail','cat-haunches','cat-back','cat-forelegs','cat-chest','cat-collar','cat-face','cat-crown','cat-ears','cat-eyes']
RABBIT = ['rabbit-paws','rabbit-tail','rabbit-haunches','rabbit-back','rabbit-forelegs','rabbit-chest','rabbit-collar','rabbit-face','rabbit-crown','rabbit-ears','rabbit-eyes']
BULL = ['bull-hooves','bull-legs','bull-tail','bull-belly','bull-back','bull-shoulders','bull-chest','bull-muzzle','bull-face','bull-ears','bull-horns','bull-sun','bull-eyes']
def pick(*rules):
    """rules: (condition, part) ...; the first one that holds decides"""
    return list(np.select([c for c, _ in rules], [p for _, p in rules], rules[-1][1]))
def one(p, P): return [p]*len(P)
def cat(name, P):
    x, y, z = np.abs(P[:,0]), P[:,1], P[:,2]; yes = np.ones(len(P), bool)
    if name.startswith('foot'): return one('cat-paws', P)
    if name.startswith('arm'): return pick((z < .20, 'cat-paws'), (yes, 'cat-forelegs'))
    if name == 'tail': return one('cat-tail', P)
    if name.startswith(('collar','sun')): return one('cat-collar', P)
    if name.startswith(('bez','eye','pu','gl')): return one('cat-eyes', P)
    if name == 'torso': return pick(((y < -.12)&((z > .66)|(x < .16)), 'cat-chest'), ((z < .64)&(x > .10), 'cat-haunches'), (yes, 'cat-back'))
    if name == 'head': p = ((P-np.array([0,-.12,1.86]))@(rot('z',-14)@rot('x',2)))/1.10; return pick((p[:,2] > .47, 'cat-ears'), (p[:,2] > .20, 'cat-crown'), (yes, 'cat-face'))
    return one('cat-face', P)
def rabbit(name, P):
    x, y, z = np.abs(P[:,0]), P[:,1], P[:,2]; yes = np.ones(len(P), bool)
    if name.startswith('foot'): return one('rabbit-paws', P)
    if name.startswith('arm'): return pick((z < .20, 'rabbit-paws'), (yes, 'rabbit-forelegs'))
    if name == 'tail': return one('rabbit-tail', P)
    if name.startswith('ear'): return one('rabbit-ears', P)
    if name.startswith(('collar','sun')): return one('rabbit-collar', P)
    if name.startswith(('bez','eye','pu','gl')): return one('rabbit-eyes', P)
    if name == 'torso': return pick(((y < -.10)&((z > .62)|(x < .16)), 'rabbit-chest'), ((z < .62)&(x > .12), 'rabbit-haunches'), (yes, 'rabbit-back'))
    if name == 'head': import rabbit as X; p = ((P-np.array(X.H))@(rot('z',-14)@rot('x',2)))/1.06; return pick((p[:,2] > .14, 'rabbit-crown'), (yes, 'rabbit-face'))
    return one('rabbit-face', P)
def bull(name, P):
    x, y, z = np.abs(P[:,0]), P[:,1], P[:,2]; yes = np.ones(len(P), bool)
    if name.startswith('leg'): return pick((z < .24, 'bull-hooves'), (yes, 'bull-legs'))
    if name == 'tail': return one('bull-tail', P)
    if name.startswith('ear'): return one('bull-ears', P)
    if name.startswith('horn'): return one('bull-horns', P)
    if name.startswith('sun'): return one('bull-sun', P)
    if name.startswith(('bez','eye','pu','gl')): return one('bull-eyes', P)
    if name.startswith('nos'): return one('bull-muzzle', P)
    if name == 'trunk': return pick((y < -.18, 'bull-chest'), ((z > 1.12)&(y < .45), 'bull-shoulders'), (z < .82, 'bull-belly'), (yes, 'bull-back'))
    if name == 'head': import bull as X; p = (P-np.array(X.HC))@rot('z',-10); return pick((p[:,2] < -.24, 'bull-muzzle'), (yes, 'bull-face'))
    return one('bull-face', P)
