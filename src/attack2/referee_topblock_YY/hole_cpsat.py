# Independent CP-SAT test of obstruction D: is there a block (offset m, k legs) in which labels
# [h+1,h+2j] are paired among themselves, with all numbers |u-v|>h on those legs?
import sys
from ortools.sat.python import cp_model
from tb import check
def solve(m,k,h=None,j=None,tl=60):
    top=m+2*k; L=range(m+1,top+1)
    M=cp_model.CpModel(); e={}
    for u in L:
        for v in L:
            if u!=v and abs(u-v)<u: e[u,v]=M.NewBoolVar(f'e{u}_{v}')
    for l in L:
        M.Add(sum(e[u,v] for (u,v) in e if u==l or v==l)==1)            # label used once
        M.Add(sum(e[u,v] for (u,v) in e if u==l or abs(u-v)==l)==1)     # number used once
    if h is not None:
        inI=lambda t:h<t<=h+2*j
        for (u,v),b in e.items():
            if inI(u)!=inI(v): M.Add(b==0)
            elif inI(u) and abs(u-v)<=h: M.Add(b==0)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=4
    r=s.Solve(M)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        legs=[key for key,b in e.items() if s.Value(b)]
        assert check(m,legs); return 'SAT',legs
    return ('UNSAT' if r==cp_model.INFEASIBLE else 'UNKNOWN'),None
if __name__=='__main__':
    mmax=int(sys.argv[1])
    for m in range(1,mmax+1):
        res={'UNSAT':0,'SAT':0,'UNKNOWN':0}; sat=[]
        for k in range(2*m+1,4*m+3):
            top=m+2*k
            for h in range(m+1,top):
                for j in range(2*h+1,k+1):
                    if h+2*j>top: break
                    r,_=solve(m,k,h,j); res[r]+=1
                    if r!='UNSAT': sat.append((k,h,j,r))
        print('m',m,'k in [2m+1,4m+2]',res,sat,flush=True)
    # sanity: known hole at m=1,k=11,(h,j)=(3,7)
    print('sanity m=1,k=11,h=3,j=7:',solve(1,11,3,7)[0])
    print('sanity m=1,k=7..10 (h,j)=(3,j<=?)')
