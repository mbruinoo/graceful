from l11 import *
from collections import Counter
C=Counter(); ex={}
for s in WG[2]:
    for d in DIG:
        t=trans(s,d,True)
        inside=[dr[0] for n,dr in t if n in WG[0]]
        C[len(t),len(inside)]+=1
        print_=None
        if len(inside)<3: ex.setdefault(ST[s][:3],[]).append((d,inside,[ST[n] for n,dr in t if n not in WG[0]]))
print(C)
for k,v in list(ex.items())[:2]: print(k,v[:6])
