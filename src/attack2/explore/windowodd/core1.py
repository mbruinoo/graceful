"""Core problem C(m) of the k=6m+1 frame (z = 2m):
bijection p in [4m-1, 5m+2] -> x in {m+1} u [2m+1, 3m+1] u {4m+1, 4m+2}
with differences exactly T = {1} u ([m, 3m] minus {m+4, m+6, ..., 3m-2})."""
import sys
from ortools.sat.python import cp_model
def sets(m):
    P=list(range(4*m-1,5*m+3)); X=[m+1]+list(range(2*m+1,3*m+2))+[4*m+1,4*m+2]
    T=[1]+[d for d in range(m,3*m+1) if not (m+4<=d<=3*m-2 and (d-m)%2==0)]
    return P,X,T
def solve(m,T=30,pieces=False):
    P,X,Tg=sets(m); Ts=set(Tg); assert len(P)==len(X)==len(Tg),(len(P),len(X),len(Tg))
    M=cp_model.CpModel(); b={(p,x):M.NewBoolVar('') for p in P for x in X if p-x in Ts}
    for p in P: M.AddExactlyOne([b[p,x] for x in X if (p,x) in b])
    for x in X: M.AddExactlyOne([b[p,x] for p in P if (p,x) in b])
    for d in Tg: M.AddExactlyOne([v for (p,x),v in b.items() if p-x==d])
    if pieces:
        br=[]
        for (p,x),v in b.items():
            pred=[b[p-1,x-s] for s in (1,-1,2,-2,3,-3) if (p-1,x-s) in b]
            z=M.NewBoolVar(''); M.Add(z>=v-sum(pred)); br.append(z)
        M.Minimize(sum(br))
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=T; S.parameters.num_workers=1
    r=S.Solve(M)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE): return {p:x for (p,x),v in b.items() if S.Value(v)}, r==cp_model.OPTIMAL
    return ('inf' if r==cp_model.INFEASIBLE else '?'), False
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        s,opt=solve(m,float(sys.argv[3]),pieces=len(sys.argv)>4)
        if isinstance(s,dict):
            print(m,'opt' if opt else 'feas',' '.join(f"{p}:{s[p]}({p-s[p]})" for p in sorted(s)),flush=True)
        else: print(m,s,flush=True)
