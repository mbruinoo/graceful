import sys
from ortools.sat.python import cp_model
from ref import *
def solve(h,s):
    n=2*h+1-s; T=sorted(cp_target(h,s)); assert len(T)==n
    M=cp_model.CpModel()
    x=[M.NewIntVar(1,n,f'x{i}') for i in range(n)]
    M.AddAllDifferent(x)
    y=[M.NewIntVarFromDomain(cp_model.Domain.FromValues(T),f'y{i}') for i in range(n)]
    for i in range(n): M.Add(y[i]==x[i]+i+1)
    M.AddAllDifferent(y)
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=120; S.parameters.num_workers=8
    r=S.Solve(M)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE): return [S.Value(v) for v in x]
    return None
bad=[];cnt=0
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for m in range(lo,hi+1):
    for s in range(0,m+2):
        sig=solve(m,s)
        if sig is None: print("NOSOL",m,s,flush=True); bad.append((m,s)); continue
        assert is_cp(m,s,sig)
        if s>=1:
            L=lower(m,s,sig); ok=valid_block(m,L)
            if not ok or len(L)!=2*m+1+s: print("LOWFAIL",m,s,ok,len(L)); bad.append((m,s,'L'))
            cnt+=1
        if s<=m:
            U=upper(m,s,sig); ok=valid_block(m,U)
            if not ok or len(U)!=4*m+2-s: print("UPFAIL",m,s,ok,len(U)); bad.append((m,s,'U'))
            cnt+=1
        # negative control: perturb sigma (swap two entries) if not CP
        if len(sig)>=2:
            sg=sig[:]; sg[0],sg[1]=sg[1],sg[0]
            if not is_cp(m,s,sg):
                for nm,fn,ok_s in (('L',lower,s>=1),('U',upper,s<=m)):
                    if ok_s:
                        try: v=valid_block(m,fn(m,s,sg))
                        except Exception as e: v=False
                        if v: print("NEGCTRL FAIL",m,s,nm); bad.append((m,s,'neg'+nm))
print("range",lo,hi,"blocks checked",cnt,"bad",bad)
