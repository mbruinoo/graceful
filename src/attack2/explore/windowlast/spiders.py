"""End-to-end graceful check of the spider (one leg of length m, k legs of length 2) with the
short legs from Q (k=6m+1) and P (k=6m-1); same labelling as newshape/endtoend2.py, re-implemented."""
import sys; sys.dont_write_bytecode=True
from famq import Q_legs
from famp import P_legs
def graceful(m, legs):
    k=len(legs); N=m+2*k
    path=[0]; lo,hi=1,m
    for j in range(m):
        if j%2==0: path.append(hi); hi-=1
        else: path.append(lo); lo+=1
    edges=list(zip(path,path[1:])); verts=list(path)
    for inner,outer in legs:
        edges+=[(0,inner),(inner,outer)]; verts+=[inner,outer]
    return sorted(verts)==list(range(N+1)) and sorted(abs(a-b) for a,b in edges)==list(range(1,N+1))
M=int(sys.argv[1]); bad=[]; c=0
for m in range(1,M+1):
    if not graceful(m,Q_legs(m)): bad.append(('Q',m))
    c+=1
    if m>=3:
        if not graceful(m,P_legs(m)): bad.append(('P',m))
        c+=1
print(f'spiders checked graceful from the definition: m <= {M}, k = 6m+1 and (m>=3) k = 6m-1: {c} trees, failures {bad}')
