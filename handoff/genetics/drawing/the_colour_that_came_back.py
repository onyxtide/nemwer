from figlib import *
D=str(__import__("pathlib").Path(__file__).resolve().parent.parent/"the-colour-that-came-back/figures")+"/"
# 1 two mice and an empty nest
def nest(x,y,w=92):
    a=w/2
    return (f'<path d="M{x-a} {y-20} q2 36 {a} 36 q{a-2} 0 {a} -36 z" fill="{c("gold")}" fill-opacity="0.45" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<ellipse cx="{x}" cy="{y-20}" rx="{a}" ry="9" fill="{GROUND}" stroke="{INK}" stroke-width="2.4"/>'
            + line(f"M{x-34} {y-6} l22 8 M{x-20} {y+9} l24 -6 M{x-4} {y-6} l22 9 M{x+12} {y+8} l20 -12 M{x-46} {y-22} l-8 -7 M{x+44} {y-22} l9 -6","ink",1.8))
save(D+"two-mice.svg","A grey mouse, a white mouse and an empty nest",
     mouse(72,196,1.3,"grey",look=1.5), mouse(278,196,1.3,"white",flip=True,look=1.5),
     nest(175,236), text(175,196,"?",52,"blue",weight=700), text(72,224,"Grey"), text(278,224,"White"))
# 3 paint pots
def pot(x,y,fill,op=1,hatch=False,w=74,h=62):
    o=f'<path d="M{x-w/2} {y-h} v{h-10} q0 10 10 10 h{w-20} q10 0 10 -10 v{-(h-10)} z" fill="{GROUND}" stroke="{INK}" stroke-width="2.4"/>'
    o+=f'<ellipse cx="{x}" cy="{y-h}" rx="{w/2}" ry="11" fill="{GROUND}" stroke="{INK}" stroke-width="2.4"/>'
    if fill: o+=f'<ellipse cx="{x}" cy="{y-h}" rx="{w/2-6}" ry="7.500" fill="{c(fill)}" fill-opacity="{op}"/>'
    if hatch: o+=line(f"M{x-20} {y-h-3} l8 6 M{x-6} {y-h-5} l8 9 M{x+8} {y-h-5} l8 8","ink",1.7)
    return o
save(D+"paint.svg","Two pots of paint are poured together",
     pot(80,98,"soft",0.6,True), pot(270,98,"white" if HAS_WHITE else None),
     text(80,82,"Grey"), text(270,82,"White"),
     arrow(98,112,146,166,"soft",3.5), arrow(252,112,204,166,"soft",3.5),
     pot(175,244,"soft",0.25,False,92,58), text(175,226,"Pale grey"))
# 4 three generations
save(D+"three-generations.svg","Three generations of mice",
     mouse(120,74,0.6,"grey"), mouse(230,74,0.6,"white",flip=True), text(175,48,"×",22),
     arrow(175,64,175,92,"soft",3),
     mouse(120,164,0.6,"grey"), mouse(230,164,0.6,"grey",flip=True), text(175,138,"×",22),
     arrow(175,154,175,182,"soft",3),
     mouse(55,258,0.6,"grey"), mouse(135,258,0.6,"grey"), mouse(215,258,0.6,"grey"), mouse(295,258,0.6,"white"),
     line("M10 84 H340","line",2,"6 6"), line("M10 174 H340","line",2,"6 6"))
# 5 marbles
def marble(x,y,kind,r=13):
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c("blue") if kind=="blue" else WHITE}" stroke="{INK if kind=="blue" else EDGE}" stroke-width="2.4"/>'
    if kind=="blue": o+=f'<path d="M{x-7} {y+3} q7 8 14 -2" fill="none" stroke="{GROUND}" stroke-width="2.600" stroke-linecap="round"/>'
    else: o+=f'<path d="M{x-5} {y-6} q3 -3 7 -2" fill="none" stroke="{c("soft")}" stroke-width="2.200" stroke-linecap="round"/>'
    return o
bag=lambda x,y: (f'<path d="M{x-46} {y-88} q-26 88 12 90 h68 q38 -2 12 -90 q-46 14 -92 0 z" fill="{c("gold")}" fill-opacity="0.35" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
                 +line(f"M{x-46} {y-88} q46 -16 92 0","ink",2.4))
save(D+"marbles.svg","Paint in a pot, and marbles in a bag",
     pot(88,206,"blue",0.45,False,112,86), text(88,176,"Mixed for good",14), text(88,246,"Paint"),
     bag(262,206), marble(236,176,"blue"), marble(263,186,"blue"), marble(289,172,"blue"), marble(247,150,"blue"), marble(275,148,"blue"),
     marble(262,66,"white",16), arrow(262,112,262,88,"soft",3.5), text(262,246,"Marbles"),
     line("M175 50 V250","line",2,"6 6"))
# 7 pea flowers
def flower(x,y,kind,s=1.0):
    col = f'fill="{c("violet")}"' if kind=="violet" else f'fill="{WHITE}"'
    edge = INK if kind=="violet" else EDGE
    o=line(f"M{x} {y} q-6 40 2 78","leaf",4)+f'<path d="M{x+1} {y+50} q24 -22 34 -2 q-16 16 -34 2 z" fill="{c("leaf")}" stroke="{INK}" stroke-width="2"/>'
    o+=f'<g stroke="{edge}" stroke-width="2.4" stroke-linejoin="round"><path d="M{x} {y} q-40 -4 -30 -34 q14 -22 30 -8 q16 -14 30 8 q10 30 -30 34 z" {col}/><path d="M{x} {y+2} q-20 -8 -14 -24 q14 -10 28 0 q6 16 -14 24 z" {col}/>'
    if kind=="violet": o+=f'<path d="M{x-20} {y-26} q4 10 10 12 M{x+20} {y-26} q-4 10 -10 12 M{x} {y-38} v10" fill="none" stroke="{GROUND}" stroke-width="2"/>'
    return o+"</g>"
save(D+"pea-flowers.svg","Four pea flowers, three of them coloured and one white",
     flower(48,112,"violet"), flower(132,112,"violet"), flower(216,112,"violet"), flower(300,112,"white"),
     line("M8 190 H342","line",3), text(132,222,"705 violet-red"), text(300,222,"224 white"))
