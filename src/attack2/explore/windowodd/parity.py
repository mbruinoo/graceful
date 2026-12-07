import sys
sys.path.insert(0,'../window')
from core import model, check
from ortools.sat.python import cp_model
def par(m,k,T=20,r=2,res=None):
    M,e,o=model(m,k)
    if res is None: res=(m+1)%r
    for x in o:
        if x%r==res: M.Add(o[x]==1)
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=T; S.parameters.num_workers=1
    st=S.Solve(M)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        legs=sorted((v+s*d,v) for (v,d,s),var in e.items() if S.Value(var)); assert check(m,k,legs); return legs
    return 'inf' if st==cp_model.INFEASIBLE else '?'
if __name__=='__main__':
    for m in range(1,int(sys.argv[1])+1):
        row=''
        for k in range(2*m+1,6*m+5):
            r=par(m,k,10)
            row+= '#' if isinstance(r,list) else ('.' if r=='inf' else '?')
        print(m,'k from',2*m+1,row,flush=True)
