"""k = 4m+3, frame W3 with gadget {rel 1, 2, 3m+3, 3m+4, 6m+5, 6m+6} (3-cycle 3m+1 -> 3m+2 -> 6m+4 -> 3m+1).
Q(m): P_low in [3, 3m+2], |P_low| = m, P = P_low u mu(P_low) (mu r = 6m+7-r),
beta: P -> X = [m+1, 3m] with differences [3, 3m+2] minus P_low."""
import sys
sys.path.insert(0,'../window')
from ortools.sat.python import cp_model
from core import check, runs
def legs(m,beta):
    t=2*m; base=3*m; R=6*m+6; L=[(6*m+3,3*m+1),(9*m+6,3*m+2),(9*m+5,6*m+4)]
    for p,x in beta.items():
        L.append((base+p-x,base+p)); L.append((base+R+1-p+x,x))
    assert check(m,4*m+3,L); return L
def Q(m,T=30,fixP=None,pieces=False):
    mu=lambda r:6*m+7-r; low=range(3,3*m+3); X=range(m+1,3*m+1)
    M=cp_model.CpModel(); inP={r:M.NewBoolVar('') for r in low}
    if fixP is not None:
        for r in low: M.Add(inP[r]==(1 if r in fixP else 0))
    M.Add(sum(inP.values())==m)
    allP=list(low)+[mu(r) for r in low]
    y={(p,x):M.NewBoolVar('') for p in allP for x in X if 3<=p-x<=3*m+2}
    for p in allP:
        q=p if p in inP else mu(p)
        M.Add(sum(y[p,x] for x in X if (p,x) in y)==inP[q])
    for x in X: M.AddExactlyOne([y[p,x] for p in allP if (p,x) in y])
    for d in low: M.Add(sum(v for (p,x),v in y.items() if p-x==d)+inP[d]==1)
    if pieces:
        br=[]
        for (p,x),v in y.items():
            pred=[y[p-a,x-b] for a,b in [(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1)] if (p-a,x-b) in y]
            z=M.NewBoolVar(''); M.Add(z>=v-sum(pred)); br.append(z)
        M.Minimize(sum(br))
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=T; S.parameters.num_workers=1
    st=S.Solve(M)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        b={p:x for (p,x),v in y.items() if S.Value(v)}; legs(m,b); return b
    return 'inf' if st==cp_model.INFEASIBLE else '?'
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        b=Q(m,float(sys.argv[3]))
        if isinstance(b,dict):
            Pl=sorted(p for p in b if p<=3*m+2)
            print(m,'P_low',runs(Pl),flush=True)
        else: print(m,b,flush=True)
