"""cuts the 3D pictures to a common frame and saves them for the screens: python cutpics.py name=src.png[:box] ...; box = cat | bull | rabbit | tight"""
import sys; from PIL import Image
BOX={'cat':(236,170,836,1110),'fur':(136,170,936,1110),'statue':(176,186,836,1138),'bull':(268,214,888,1054),'rabbit':(236,136,776,1116)}
for a in sys.argv[1:]:
    n,s=a.split('='); s,_,b=s.partition(':'); I=Image.open(s).convert('RGBA'); k=I.width/1000
    if b in BOX: I=I.crop(tuple(round(v*k) for v in BOX[b]))
    elif b=='tight': I=I.crop(I.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox())
    if k<1: I=I.resize((round(I.width/k),round(I.height/k)),Image.LANCZOS)
    I.save(f'../../screens/pages/img/{n}.webp',quality=90,method=6); print(n,I.size,__import__("os").path.getsize(f'../../screens/pages/img/{n}.webp')//1024,'KB')
