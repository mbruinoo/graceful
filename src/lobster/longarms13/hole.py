from rows import *
import random
rng=random.Random(5)
from check import sizes
worst=[0,0,0,0]
for i in range(12):
    X,Y,S=sizes(rng); B=X+Y+WB; total=B+S+W
    miss=[]
    for c,lo,hi in (('|B|',B-15,B+15),('bottom',1,30),('top',total-30,total-1),('S',S-15,S+15),('2S',2*S-15,2*S+15),('Y',Y-15,Y+15),('2Y',2*Y-15,2*Y+15),('X',X-15,X+15),('B-S',B-S-15,B-S+15),('mid',total//2-15,total//2+15)):
        z=Q(lo)+Q(1,8)
        while z<hi:
            if not N(X,Y,S,z): miss.append((c,float(z)-({'|B|':B,'bottom':0,'top':total}.get(c,(lo+hi)//2))))
            z+=Q(1,1)
    d={}
    for c,v in miss: d.setdefault(c,[]).append(v)
    print({c:(min(v),max(v)) for c,v in d.items()},flush=True)
