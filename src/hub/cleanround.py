# like round.py, but every leaf must come off alone (rule T1), so that it can be cloned any number of times.  cleanround.py k r a T
import sys
from ortools.sat.python import cp_model
from round import show
def solve(k,r,a,T=50,w=1,closed=True):
    L=k*r;m=2*L;M=cp_model.CpModel();side=[0]*a+[1]*(k-a);d={0:[],1:[]};S={};B={};br=[]  # br: (low dist,high dist,len,leaf side or None)
    D=[M.NewIntVar(0,k-1,'') for i in range(k)]
    def V(lo,hi):return M.NewIntVar(lo,hi,'')
    for i in range(k):
        s=side[i];prev=None
        for j in range(r):
            s^=1;q=V(1,L);b=V(1,L);S[i,j]=q;B[i,j]=b;d[s].append(q);d[s^1].append(b)
            x=V(1,m);M.Add(x==q+b-1);br.append(((q,b) if s==0 else (b,q),x,s^1))
            x=V(1,m)
            if j:M.Add(x==q+prev-1);e=(q,prev) if s==0 else (prev,q)
            else:M.Add(x==D[i]+L+q);o=D[i]+L+1;e=(q,o) if s==0 else (o,q)
            br.append((e,x,None));prev=q
    for s in(0,1):M.AddAllDifferent(d[s])
    M.AddAllDifferent([b[1] for b in br])
    for s in(0,1):
        I=[i for i in range(k) if side[i]==s]
        if I:
            M.AddAllDifferent([D[i] for i in I])
            for i in I:M.Add(D[i]<len(I))
            J=I if r%2==0 else [i for i in range(k) if side[i]!=s]
            for j in J:M.Add(S[j,r-1]<=len(J))
    for y,(ey,ly,sy) in enumerate(br):
        if sy is None:continue
        for b,(eb,lb,_) in enumerate(br):
            if b==y:continue
            z=M.NewBoolVar('');M.Add(lb>ly).OnlyEnforceIf(z);M.Add(lb<ly).OnlyEnforceIf(z.Not());M.Add(eb[sy]>ey[sy]).OnlyEnforceIf(z);M.Add(eb[sy]<=ey[sy]).OnlyEnforceIf(z.Not())
    X=cp_model.CpSolver();X.parameters.max_time_in_seconds=T;X.parameters.num_workers=w
    st=X.Solve(M)
    if st not in(cp_model.OPTIMAL,cp_model.FEASIBLE):return X.StatusName(st)
    g=X.Value;return [g(x) for x in D],side,{x:g(S[x]) for x in S},{x:g(B[x]) for x in B}
if __name__=='__main__':
    k,r,a=map(int,sys.argv[1:4]);R=solve(k,r,a,float(sys.argv[4]));print('clean k',k,'r',r,'low',a,'ring',2*k*r,R if isinstance(R,str) else '')
    if not isinstance(R,str):show(R,k,r)
