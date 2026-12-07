import sys
from q4m3 import Q
from w2pieces import show
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
    b=Q(m,float(sys.argv[3]),fixP=set(range(2*m+2,3*m+2)),pieces=True)
    if not isinstance(b,dict): print(m,b,flush=True); continue
    print('m',m)
    for p0,p1,x0,x1,st,n in show(b):
        print(f"   P {p0}..{p1} -> X {x0}..{x1} step {st} len {n}  diffs {p0-x0}..{p1-x1}",flush=True)
