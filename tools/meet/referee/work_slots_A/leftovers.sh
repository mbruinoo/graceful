#!/bin/sh
# leftovers.sh FILE.. : (branch, slot) pairs that balance allows and search refuses, from all.cpp output
# printed: nodes, tail or REST, branch, slots of the root side, refused slots
python3 - "$@" <<'P'
import sys
for fn in sys.argv[1:]:
    for l in open(fn):
        m,f,s,b=l.split();f,s,b=int(f),int(s),int(b)
        if s==b: continue
        d=k=0
        for c in m: d+=1 if c=='(' else -1;k+=c=='(' and d==2
        x=b&~s;print(len(m)//2,'tail' if k==1 and x==(1|1<<f-1) else 'REST',m,f,*[p for p in range(f) if x>>p&1])
P
