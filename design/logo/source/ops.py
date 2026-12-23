import pathops
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen
from geom import fmt
def to_po(d):
    p=pathops.Path(); parse_path(d,p.getPen(glyphSet=None)); return p
def from_po(p):
    pen=SVGPathPen(None,ntos=lambda v:fmt(v)); p.draw(pen); return pen.getCommands()
def op(a,b,o):
    return from_po(pathops.op(to_po(a),to_po(b),o,fix_winding=True,keep_starting_points=False))
diff=lambda a,b:op(a,b,pathops.PathOp.DIFFERENCE)
union=lambda a,b:op(a,b,pathops.PathOp.UNION)
inter=lambda a,b:op(a,b,pathops.PathOp.INTERSECTION)
def grow(d,g):
    """outline d pushed out by g (round joins)"""
    p=to_po(d); s=pathops.Path(p); s.stroke(2*g,pathops.LineCap.ROUND_CAP,pathops.LineJoin.ROUND_JOIN,4); s.convertConicsToQuads(0.05)
    return from_po(pathops.op(p,s,pathops.PathOp.UNION,fix_winding=True))
