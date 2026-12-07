import sys; sys.dont_write_bytecode=True
from ortools.sat.python import cp_model
"""P3: bijection psi: A -> J with a+psi(a) a permutation of S. Max translation continuations."""
def p3(A,J,S,T=60,workers=4):
    M=cp_model.CpModel(); x={}
    Js=set(J); Ss=set(S)
    for a in A:
        for j in J:
            if a+j in Ss: x[a,j]=M.NewBoolVar('')
    for a in A: M.AddExactlyOne([v for (aa,j),v in x.items() if aa==a])
    for j in J: M.AddExactlyOne([v for (a,jj),v in x.items() if jj==j])
    for s in S: M.AddExactlyOne([v for (a,j),v in x.items() if a+j==s])
    cont=[]
    for (a,j),v in x.items():
        w=x.get((a+1,j+1))
        if w is not None:
            c=M.NewBoolVar(''); M.AddImplication(c,v); M.AddImplication(c,w); cont.append(c)
    M.Maximize(sum(cont))
    S_=cp_model.CpSolver(); S_.parameters.max_time_in_seconds=T; S_.parameters.num_workers=workers
    st=S_.Solve(M)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        return {a:j for (a,j),v in x.items() if S_.Value(v)}, S_.StatusName(st)
    return None, S_.StatusName(st)
def pieces(psi):
    out=[]; cur=None
    for a in sorted(psi):
        d=psi[a]-a
        if cur and cur[1]==a-1 and cur[2]==d: cur[1]=a
        else:
            if cur: out.append(tuple(cur))
            cur=[a,a,d]
    out.append(tuple(cur)); return out
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        A=[a for a in range(-m,m+1) if a not in (-m,-1,1,m)]
        J=list(range(-(m-2),m-1)); S=J
        psi,st=p3(A,J,S,float(sys.argv[3]))
        print(m,st,pieces(psi) if psi else None,flush=True)
