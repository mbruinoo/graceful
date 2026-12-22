"""near.py N0 N1 STEP SMAX D : v = 0 with one long leg and D-1 small branches (every choice of rooted trees with SMAX nodes or fewer in all), n nodes."""
import sys
from sec5 import forests, flat
a,b,st,S,D=map(int,sys.argv[1:])
for n in range(a,b+1,st):
    for s in range(D-1,S+1):
        for f in forests(s,(s,10**9)):
            if len(f)!=D-1: continue
            t=()
            for _ in range(n-1-s): t=(t,)
            ch=flat(f+t); print(0,*["%d-%d"%(p,c) for p in range(len(ch)) for c in ch[p]])
