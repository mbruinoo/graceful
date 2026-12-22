"""Independent solver (CP-SAT, OR-tools): can the root of a branch stand on slot t in a line with a gap?  usage: solve.py BRANCH [t ...]"""
import sys
from ortools.sat.python import cp_model
def parse(s):
    P=[];st=[]
    for ch in s:
        if ch=="(": P.append(st[-1] if st else -1); st.append(len(P)-1)
        else: st.pop()
    return P
def solve(P,t,limit=100,workers=2):
    n=len(P);dep=[0]*n
    for v in range(1,n): dep[v]=dep[P[v]]+1
    A=[v for v in range(n) if dep[v]%2==0];B=[v for v in range(n) if dep[v]%2]
    m=cp_model.CpModel();x={}
    for S in (A,B):
        for v in S:x[v]=m.NewIntVar(0,len(S)-1,"")
        m.AddAllDifferent([x[v] for v in S])
    m.AddAllDifferent([x[v]+x[P[v]] for v in range(1,n)]);m.Add(x[0]==t)
    kids={}
    for v in range(1,n): kids.setdefault(P[v],[]).append(v)
    for k in kids.values():                       # interchangeable leaves in order
        l=[v for v in k if v not in kids]
        for a,b in zip(l,l[1:]):m.Add(x[a]<x[b])
    s=cp_model.CpSolver();s.parameters.max_time_in_seconds=limit;s.parameters.num_workers=workers
    r=s.Solve(m)
    if r in(cp_model.OPTIMAL,cp_model.FEASIBLE):
        y=[s.Value(x[v]) for v in range(n)];lab=[y[v] if dep[v]%2==0 else n-1-y[v] for v in range(n)]
        assert sorted(lab)==list(range(n)) and sorted(abs(lab[v]-lab[P[v]]) for v in range(1,n))==list(range(1,n)) and lab[0]==t
        return "yes",lab
    return ("no" if r==cp_model.INFEASIBLE else "unknown"),None
if __name__=="__main__":
    P=parse(sys.argv[1])
    for t in map(int,sys.argv[2:]): print(t,*solve(P,t),flush=True)
