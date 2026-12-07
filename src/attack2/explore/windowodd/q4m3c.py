import sys
from q4m3 import Q
from w2pieces import show
from core import runs
import sys
sys.path.insert(0,'../window')
m=int(sys.argv[1]); T=float(sys.argv[2]); fix=len(sys.argv)>3
b=Q(m,T,fixP=set(range(2*m+2,3*m+2)) if fix else None,pieces=True)
if not isinstance(b,dict): print(m,b); sys.exit()
pc=show(b)
print('m',m,'fix',fix,'pieces',len(pc),'P_low',runs(sorted(p for p in b if p<=3*m+2)))
for p0,p1,x0,x1,st,n in pc:
    print(f"   P {p0}..{p1} -> X {x0}..{x1} step {st} len {n}  diffs {p0-x0}..{p1-x1}",flush=True)
