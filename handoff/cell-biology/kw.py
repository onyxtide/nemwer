"""kw.py FILE REGEX [width] [max] : print the sentences around each match."""
import sys,re
t=open(sys.argv[1]).read(); t=re.sub(r"\s+"," ",t); w=int(sys.argv[3]) if len(sys.argv)>3 else 260; m=int(sys.argv[4]) if len(sys.argv)>4 else 6
last=-1;n=0
for x in re.finditer(sys.argv[2],t,re.I):
    if x.start()<last: continue
    a=max(0,x.start()-w); b=min(len(t),x.end()+w); print("…"+t[a:b]+"…\n"); last=b; n+=1
    if n>=m: break
if not n: print("no match")
