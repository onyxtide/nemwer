"""Final mark geometry. Every mark is a list of (role, path) in a 1000 box. Roles are coloured per theme."""
from horns import *; from ops import *; from nodes import path, report
K=[(0,180),(.35,142),(.7,90),(.85,97),(1,126)]
def horns(cx,by,span,top,w,p=2.1,tol=.5):
    # each half runs a touch past the centre line so the two merge with no seam
    h=horn_d(K,(cx,by),(cx-span,top),tw(w,p,.95),tol=tol)
    y0,y1=by-w/2,by+w/2
    bridge=f'M{cx-1.5} {y0}H{cx+1.5}V{y1}H{cx-1.5}Z'
    return union(union(h,bridge),mirror_d(h,cx))
GAP=14
# ------------------------------------------------ 1. profile
def profile():
    head=path([
      (396,536,(51.6,256),74,25),     # notch behind the poll
      (388,470,277,24,48),
      (484,394,0,54,50),
      (592,456,58,46,74),
      (748,634,38.5,78,34),
      (824,702,73.5,40,34),
      (822,800,115,28,34),
      (722,822,195.5,44,46),
      (610,868,(103,166),44,84),      # throat to neck base
      (348,868,(194,287),84,100),
      (397,590,(275,177),104,66),     # under the ear
      (202,486,(238,338),102,80),     # ear tip
    ])
    collar=path([(341,894,(196,14),1,88),(613,894,(346,84),88,1),(618,938,(84,166),1,90),(334,938,(194,279),90,1)])
    muz='M722 590C672 652 660 748 700 846H890V570Z'
    eye='M452 563L514 551C548 509 612 513 646 561C610 603 552 605 514 576L452 585Z'
    white='M534 561C557 532 600 534 624 561C598 584 558 586 534 561Z'
    iris=circ(582,556,19)
    nostril='M764 702C776 686 804 692 803 712C801 728 784 729 775 718C771 711 769 707 764 702Z'
    mouth='M842 767C808 779 780 772 754 753A5.5 5.5 0 0 0 747 762C776 784 808 791 846 778Z'
    h=horns(486,438,308,110,92)
    h=diff(h,grow(head,GAP))
    return [('horn',h),('sun',circ(486,256,92)),
            ('head',diff(head,muz)),('muzzle',inter(head,muz)),
            ('ink',eye),('white',inter(white,diff(circ(579,560,200),iris))),
            ('ink',nostril),('ink',inter(mouth,head)),('gold',collar)]
# ------------------------------------------------ 2. horns and sun
def profile_small():
    """same bull with fewer, larger shapes, for 32 px and below"""
    head=path([(396,536,(51.6,256),74,25),(388,470,277,24,48),(484,394,0,54,50),(592,456,58,46,74),(748,634,38.5,78,34),
      (824,702,73.5,40,34),(822,800,115,28,34),(722,822,195.5,44,46),(622,888,(103,180),48,84),(334,888,(180,287),84,110),
      (397,590,(275,177),104,66),(186,480,(238,338),102,84)])
    muz='M716 590C666 652 654 748 694 850H890V570Z'
    h=diff(horns(486,440,322,96,122,p=1.9),grow(head,20))
    eye='M470 556L522 548C560 498 626 504 664 562C624 612 560 612 524 582L470 592Z'
    return [('horn',h),('sun',circ(486,244,98)),('head',diff(head,muz)),('muzzle',inter(head,muz)),('ink',eye)]
FACE=path([(396,604,(274,14),42,68),(604,604,(346,86),68,42),(578,708,103,46,42),(500,812,180,62,62),(422,708,257,42,46)])
def glyph():
    ear=path([(376,622,(214,214),1,64),(196,632,(152,48),70,70),(384,660,(336,262),76,14)])
    return [('head',horns(500,520,332,134,112)),('sun',circ(500,296,118)),('head',FACE),('head',ear),('head',mirror_d(ear))]
# ------------------------------------------------ 3. sun disc
def disc():
    R,cy,sr,sy,ho,hy=364,516,146,300,236,332
    crescent=diff(circ(500,hy,ho),circ(500,sy,sr))
    face='M388 480H612C622 560 598 632 580 704C568 760 556 806 500 806C444 806 432 760 420 704C402 632 378 560 388 480Z'
    ear='M424 521C354 494 276 500 216 546C268 600 346 608 424 580Z'
    bull=union(union(union(crescent,face),ear),mirror_d(ear))
    return [('disc',diff(circ(500,cy,R),union(bull,circ(500,sy,sr)))),('sun',circ(500,sy,sr))]
# ------------------------------------------------ 4. letter N
def letter():
    l='M248 860V500C248 320 216 200 150 122C290 158 372 300 372 500V860Z'
    d='M396 438L604 680V860L396 618Z'
    return [('head',l),('head',mirror_d(l)),('head',d),('sun',circ(500,262,100))]
MARKS={'profile_small':profile_small(),'profile':profile(),'glyph':glyph(),'disc':disc(),'letter':letter()}
NAVY='#0B1730';LAPIS='#2F7FD6';GOLD='#E9B44C';IVORY='#F3EBDD';PALE='#B9CDE8'
DARK=dict(horn=PALE,sun=GOLD,gold=GOLD,head=LAPIS,muzzle=PALE,ink=NAVY,white=IVORY,disc=LAPIS)
LIGHT=dict(DARK,horn=NAVY)
def draw(name,theme=DARK,tf=''):
    s=''.join(f'<path d="{d}" fill="{theme[r]}"/>' for r,d in MARKS[name])
    return f'<g transform="{tf}">{s}</g>' if tf else s
def bbox(name):
    import pathops
    xs=[to_po(d).bounds for _,d in MARKS[name]]
    return min(b[0] for b in xs),min(b[1] for b in xs),max(b[2] for b in xs),max(b[3] for b in xs)
if __name__=='__main__':
    for k in MARKS: print(k,[round(v) for v in bbox(k)],len(MARKS[k]),'shapes', sum(len(d) for _,d in MARKS[k]),'chars')
