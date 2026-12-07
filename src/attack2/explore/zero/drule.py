# Theorem D (REPORT.md §2): build, from the divisor rule, a graceful labelling of D(a,b) with the centre at 0,
# check it from the definition, and confirm that the rule's "no" cases match the exhaustive search (zero.cpp
# data, a+b <= 12, via dcheck.py) -- here we check sufficiency for all a+b <= SMAX and print the worked examples.
import sys
from dcheck import centre_ok
def build(a,b):
    m=a+b+2
    for d in range(1,m//2+1):
        if m%d: continue
        y=m-d; path=list(range(d,y,d)) if d<y else []
        upper=list(range(y+1,m)); pairs=[(z,m+y-z) for z in upper if z<m+y-z]; fix=[(m+y)//2] if (m+y)%2==0 else []
        for q,p in ((a,b),(b,a)):          # q leaves at the centre labelled y, p at the centre labelled m
            j=q-len(path)
            if j<0 or j>d-1 or (d%2==1 and j%2): continue
            U=[]; 
            if j%2: U+=fix
            for pr in pairs[: j//2]: U+=list(pr)
            Z=path+U; X=[t for t in range(1,m) if t!=y and t not in Z]
            return m,d,y,Z,X
    return None
def check(m,y,Z,X):
    labels=[0,m,y]+Z+X; lengths=[m,y]+[m-x for x in X]+[abs(y-z) for z in Z]
    return sorted(labels)==list(range(m+1)) and sorted(lengths)==list(range(1,m+1))
SMAX=int(sys.argv[1]) if len(sys.argv)>1 else 60
bad=0; built=0
for s in range(2,SMAX+1):
    for b in range(1,s//2+1):
        a=s-b; r=build(a,b)
        if (r is not None)!=centre_ok(a,b): bad+=1
        if r: built+=1; bad+= not check(r[0],r[2],r[3],r[4])
print(f"a+b <= {SMAX}: labellings built and checked {built}, disagreements {bad}")
for a,b in [(4,3),(6,3),(2,1)]:
    r=build(a,b); print((a,b), "no labelling with the centre at 0 (rule)" if r is None else f"m={r[0]} d={r[1]} centre-labels m and y={r[2]}; leaves at y: {r[3]}; leaves at m: {r[4]}")
