"""exact decision (CP-SAT) for a word: first node on slot s, last node at depth e, throat line. stdin: word s e ; found lines are tested from the definition. args: seconds per question"""
import sys
from ortools.sat.python import cp_model
from build_B import nn,col,edges,check
def ask(w,s,e,T,workers=1,seed=1):
    c=col(w);n=nn(w);o=c.count(0);sz=(o,n-o);M=cp_model.CpModel()
    d=[M.NewIntVar(1,sz[c[u]],'') for u in range(n)]
    for z in(0,1): M.AddAllDifferent([d[u] for u in range(n) if c[u]==z])
    Ed=edges(w,0,None);M.AddAllDifferent([d[a]+d[b] for a,b in Ed]);M.Add(d[0]==o-s)
    off=0
    for i,x in enumerate(w):
        y=off
        if x=='2': M.Add(d[off+1]>d[off+2])
        off+=1+int(x)
    M.Add(d[y]==e+1)
    V=cp_model.CpSolver();V.parameters.max_time_in_seconds=T;V.parameters.num_workers=workers;V.parameters.random_seed=seed;st=V.Solve(M)
    if st==cp_model.INFEASIBLE: return 'NO'
    if st not in(cp_model.OPTIMAL,cp_model.FEASIBLE): return '?'
    g=[V.Value(x) for x in d];order=sorted(range(n),key=lambda u:-g[u] if c[u]==0 else g[u])
    return 'YES' if check(order,Ed,o) and order.index(0)==s else 'WRONG'
if __name__=='__main__':
    for l in sys.stdin:
        w,s,e=l.split();print(w,'n',nn(w),s,e,ask(w,int(s),int(e),float(sys.argv[2])),flush=True)
