# except.py "legs" m l Kmin Kmax seconds : is (B) true for v with bare legs, l leaves, a path of m nodes to q with K legs of 2?  CP-SAT on the definition; every answer 'yes' re-tested by deletion.
import sys; from ortools.sat.python import cp_model
from defs import graceful,comes_off
def solve(P,q,legs2,y,sec,extra=None):      # P[i] = parent of node i (P[0]=-1), v=0 on slot 0, y must come off alone
    n=len(P); M=cp_model.CpModel(); s=[M.NewIntVar(0,n-1,'') for _ in P]; M.Add(s[0]==0); M.AddAllDifferent(s); d={}; 
    for u in range(1,n):
        d[u]=M.NewIntVar(1,n-1,''); b=M.NewBoolVar('up%d'%u)
        M.Add(s[u]-s[P[u]]==d[u]).OnlyEnforceIf(b); M.Add(s[P[u]]-s[u]==d[u]).OnlyEnforceIf(b.Not())
    M.AddAllDifferent(list(d.values()))
    for u in range(1,n):
        if u==y: continue
        L=M.NewBoolVar(''); M.Add(d[u]>=d[y]+1).OnlyEnforceIf(L); M.Add(d[u]<=d[y]-1).OnlyEnforceIf(L.Not())
        p=P[u]
        A=M.NewBoolVar(''); M.Add(s[u]<=s[y]).OnlyEnforceIf(A); M.Add(s[u]>=s[y]+1).OnlyEnforceIf(A.Not())
        B=M.NewBoolVar(''); M.Add(s[p]<=s[y]).OnlyEnforceIf(B); M.Add(s[p]>=s[y]+1).OnlyEnforceIf(B.Not())
        if p==P[y] and p==u: continue
        M.AddBoolXOr([A,B,L.Not()])          # over the slot  <=>  longer
    o=[a for a,b in legs2 if b!=y]
    for a,b in zip(o,o[1:]): M.Add(s[a]<s[b])
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=sec; S.parameters.num_workers=2; r=S.Solve(M)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        l={i:S.Value(x) for i,x in enumerate(s)}; E=[(P[i],i) for i in range(1,n)]; assert graceful(E,l) and l[0]==0 and comes_off(E,l,y); return 'yes',l
    return ('NO' if r==cp_model.INFEASIBLE else '?'),None
if __name__=='__main__':
    A=tuple(map(int,sys.argv[1].split())); m,l,k0,k1=map(int,sys.argv[2:6]); sec=float(sys.argv[6]); out=[]
    for K in range(k0,k1+1):
        P=[-1]; tips=[]
        for i,k in enumerate((m,)+A):
            p=0
            for _ in range(k): P.append(p); p=len(P)-1
            if i: tips.append(p)
            else: q=p
        P+=[0]*l; legs=[]
        for _ in range(K): P.append(q); P.append(len(P)-1); legs.append((len(P)-2,len(P)-1))
        r1=[solve(P,q,legs,y,sec)[0] for y in sorted(set(tips))[:1]]; r2=solve(P,q,legs,legs[-1][1],sec)[0] if 'yes' not in r1 else '-'
        out.append('%d:%s/%s'%(K,r1[0],r2)); 
    print('legs',A,'m',m,'leaves',l,'nodes to',len(P),'| K: tip on v / tip on q |',' '.join(out),flush=True)
