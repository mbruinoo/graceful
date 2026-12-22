# stay.py : no-slot branches C: after adding the node above with one leaf, split by "still diameter 4, not a caterpillar"
from rescue import S,look
from nogap import adj,canon
for n in range(7,15):
    t={}
    for k in S:
        if k.count('(')!=n or S[k]: continue
        s=look([k,'()']);a=adj('('+k+'())');D=canon(a)[1]
        key=('diam4' if D==4 else 'diam5+');x=t.setdefault(key,[0,0]);x[s==0]+=1
    print(n,{k:'rescued %d, still none %d'%tuple(v) for k,v in t.items()})
