# own CP(h,s) solver via CP-SAT (independent of the helper's code)
import sys
sys.dont_write_bytecode=True
from ortools.sat.python import cp_model
_cache={}
def cp(h,s,tl=60):
    """perm sigma of 1..n (n=2h+1-s) with sums = [c-h,c+h] minus {c-s+1,c-s+3,..,c+s-1}, c=n+1. returns list sigma[1..n] (index 0 unused) or None"""
    if (h,s) in _cache: return _cache[(h,s)]
    n=2*h+1-s; c=n+1
    target=set(range(c-h,c+h+1))-set(c-s+1+2*i for i in range(s))
    assert len(target)==n
    M=cp_model.CpModel()
    sg=[None]+[M.NewIntVar(1,n,f's{i}') for i in range(1,n+1)]
    M.AddAllDifferent(sg[1:])
    sm=[None]
    tl_=sorted(target)
    for i in range(1,n+1):
        v=M.NewIntVarFromDomain(__import__('ortools.sat.python.cp_model',fromlist=['x']).Domain.FromValues(tl_),f'u{i}')
        M.Add(v==i+sg[i]); sm.append(v)
    M.AddAllDifferent(sm[1:])
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=tl; S.parameters.num_workers=4
    r=S.Solve(M)
    res=[None]+[S.Value(sg[i]) for i in range(1,n+1)] if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else None
    _cache[(h,s)]=res
    return res
if __name__=='__main__':
    import time
    for h in (10,20,30):
        t=time.time()
        bad=[s for s in range(0,h+2) if cp(h,s,30) is None]
        print(h,bad,time.time()-t)
