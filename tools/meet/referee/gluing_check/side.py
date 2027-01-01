# tightness on D(a,b) with both stars large, and the note's remarks about hanging a leg
import sys,math,time
from lib import *
z=Z(sys.argv[1])
tight=[]
for a in range(1,16):
    for b in range(a,16):
        c,s=z(D(a,b),lim=5_000_000)
        if s==0 and c==math.factorial(a)*math.factorial(b): tight.append((a,b))
print("D(a,b) with count exactly a! b! (ratio 1), a<=b<=15:",len(tight),[t for t in tight if t[0]>=5])
for k in (1,2,3,4):           # k = nodes added by the leg
    S=plant(leaf,k); worst={}
    low=[];
    for n in range(3,12):
        for t in rooted(n):
            zt=z(t)[0]
            if not zt: continue
            g=glue(t,S); zg=z(g)[0]
            if zg<(2 if k>=3 else 1)*zt: low.append((t,zt,zg,is_exc(g)))
    print("leg of",k,"added nodes: cases below",2 if k>=3 else 1,"times Z(T):",len(low),"of them exceptional zero:",sum(1 for x in low if x[3] and x[2]==0),"first:",low[:3],flush=True)
