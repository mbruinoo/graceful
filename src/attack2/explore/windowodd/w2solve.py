"""Frame W2 via CP-SAT: X = [m+1, m+t], region r in [1, 3t+2] (label m+t+r), loop z with
z_r = (2t-m+3)/3 and mu(z_r) = 2z (relative).  Mirror construction."""
import sys
sys.path.insert(0,'../window')
from ortools.sat.python import cp_model
from core import check
def legs_w2(m,t,beta):
    base=m+t; R=3*t+2; zr=(2*t-m+3)//3; z=base+zr
    legs=[(2*z,z)]
    for p,x in beta.items():
        legs.append((base+p-x, base+p)); legs.append((base+R+1-p+x, x))
    return legs
def w2(m,t,T=30,extra=None,workers=1):
    if (m+t)%3: return None
    R=3*t+2; zr=(2*t-m+3)//3; mu=lambda r:R+1-r; holes={zr,mu(zr)}
    X=list(range(m+1,m+t+1)); M=cp_model.CpModel()
    reg=[r for r in range(1,R+1) if r not in holes]
    inP={r:M.NewBoolVar('') for r in reg}
    y={(r,x):M.NewBoolVar('') for r in reg for x in X if r-x>=1 and r-x not in holes}
    for r in reg:
        M.Add(inP[r]==inP[mu(r)]); M.Add(sum(y[r,x] for x in X if (r,x) in y)==inP[r])
    for x in X: M.AddExactlyOne([y[r,x] for r in reg if (r,x) in y])
    cov={r:[] for r in reg}
    for (r,x),v in y.items(): cov[r-x].append(v); cov[mu(r-x)].append(v)
    for r in reg: M.Add(inP[r]+sum(cov[r])==1)
    if extra: extra(M,inP,y,X)
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=T; S.parameters.num_workers=workers
    st=S.Solve(M)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        b={r:x for (r,x),v in y.items() if S.Value(v)}
        assert check(m,2*t+1,legs_w2(m,t,b)); return b
    return 'inf' if st==cp_model.INFEASIBLE else '?'
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        row=[]
        for k in range(4*m+3,6*m+2,2):
            t=(k-1)//2
            if (m+t)%3: row.append(f'{k}:-'); continue
            r=w2(m,t,float(sys.argv[3]))
            row.append(f"{k}:{'#' if isinstance(r,dict) else r}")
        print(m,' '.join(row),flush=True)
