"""Frame WG: X = [m+1, m+t]; region r in [1, 3t+2g] (label m+t+r), mirror mu(r) = 3t+2g+1-r.
A gadget of g legs lives in the region (its outers = its ds, inners in region; label set mu-symmetric).
The rest: P mu-symmetric, beta: P -> X, D = P - beta, S = mu(D): D, P, mu(D) tile region minus gadget.
k = 2t + g."""
import sys
sys.path.insert(0,'../window')
from ortools.sat.python import cp_model
from core import check
def legs_wg(m,t,g,beta,gad):
    base=m+t; R=3*t+2*g; legs=[]
    for p,x in beta.items():
        legs.append((base+p-x, base+p)); legs.append((base+R+1-p+x, x))
    for (v,d,s) in gad: legs.append((base+v+s*d - (0 if s==1 else 0) , base+v) if False else None)
    return legs
def wg(m,t,g,T=30,workers=1,sumonly=False,fix=None):
    R=3*t+2*g; mu=lambda r:R+1-r; base=m+t
    X=list(range(m+1,m+t+1)); M=cp_model.CpModel()
    reg=range(1,R+1)
    inP={r:M.NewBoolVar('') for r in reg}
    gO={r:M.NewBoolVar('') for r in reg}   # gadget outer
    gI={r:M.NewBoolVar('') for r in reg}   # gadget inner
    y={(r,x):M.NewBoolVar('') for r in reg for x in X if r-x>=1}
    # gadget legs: outer a (abs base+a), d (abs base+b), inner abs base+a+base+b (sum) or (a-b) rel -> abs base+a-base-b
    ge={}
    for a in reg:
        for b in reg:
            c=a+b+base          # sum: abs (base+a)+(base+b) = base + (a+b+base)
            if c<=R: ge[a,b,1]=(M.NewBoolVar(''),c)
            if not sumonly:
                c2=a-b-base     # diff: (base+a)-(base+b) = base + (a-b-base); need > base+b
                if c2>=1 and c2>b: ge[a,b,-1]=(M.NewBoolVar(''),c2)
    byO={r:[] for r in reg}; byD={r:[] for r in reg}; byI={r:[] for r in reg}
    for (a,b,s),(v,c) in ge.items():
        byO[a].append(v); byD[b].append(v); byI[c].append(v)
    for r in reg:
        M.Add(sum(byO[r])==gO[r]); M.Add(sum(byD[r])==gO[r]); M.Add(sum(byI[r])==gI[r])
        M.Add(inP[r]==inP[mu(r)]); M.Add(gO[r]+gI[r]==gO[mu(r)]+gI[mu(r)])
        M.Add(sum(y[r,x] for x in X if (r,x) in y)==inP[r])
    M.Add(sum(gO.values())==g)
    for x in X: M.AddExactlyOne([y[r,x] for r in reg if (r,x) in y])
    cov={r:[] for r in reg}
    for (r,x),v in y.items(): cov[r-x].append(v); cov[mu(r-x)].append(v)
    for r in reg: M.Add(inP[r]+sum(cov[r])+gO[r]+gI[r]==1)
    if fix: fix(M,gO,gI,ge,y)
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=T; S.parameters.num_workers=workers
    st=S.Solve(M)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        b={r:x for (r,x),v in y.items() if S.Value(v)}
        gad=[(a,bb,s,c) for (a,bb,s),(v,c) in ge.items() if S.Value(v)]
        legs=[]
        for p,x in b.items():
            legs.append((base+p-x, base+p)); legs.append((base+R+1-p+x, x))
        for a,bb,s,c in gad: legs.append((base+c, base+a))
        assert check(m,2*t+g,legs),(m,t,g)
        return b,gad
    return 'inf' if st==cp_model.INFEASIBLE else '?'
if __name__=='__main__':
    g=int(sys.argv[3]); T=float(sys.argv[4]); so=len(sys.argv)>5
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        row=[]
        for k in range(4*m+3,6*m+2,2):
            if (k-g)%2: continue
            t=(k-g)//2
            r=wg(m,t,g,T,sumonly=so)
            if isinstance(r,tuple): row.append(f"{k}:#{[(a+m+t,b+m+t,s) for a,b,s,c in r[1]]}")
            else: row.append(f"{k}:{r}")
        print(m,' '.join(row),flush=True)
