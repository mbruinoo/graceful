# round.py k r a [T] [perm]: a closed round for k open comb arms (one leaf on each spine node), a of them ending low, k-a high.
# ring = r spine nodes with their leaves for every arm; the depths of the k open ends are the same set before and after.
import sys
from ortools.sat.python import cp_model
def solve(k,r,a,T=50,same=False,DM=None,seed=1,fix=None,w=4):
    L=k*r; m=2*L; M=cp_model.CpModel(); DM=DM or L
    D=[M.NewIntVar(0,DM-1,f'D{i}') for i in range(k)] if fix is None else fix
    side=[0]*a+[1]*(k-a); d={0:[],1:[]}; S={};B={};Len=[]
    for i in range(k):
        s=side[i]; prev=None
        for j in range(r):
            s^=1
            q=M.NewIntVar(1,L,f'q{i}_{j}'); b=M.NewIntVar(1,L,f'b{i}_{j}'); S[i,j]=q;B[i,j]=b; d[s].append(q); d[s^1].append(b)
            x=M.NewIntVar(1,m,''); M.Add(x==q+b-1); Len.append(x)
            x=M.NewIntVar(1,m,''); M.Add(x==(q+prev-1 if j else D[i]+L+q)); Len.append(x); prev=q
    for s in (0,1): M.AddAllDifferent(d[s])
    M.AddAllDifferent(Len)
    for s in (0,1):
        I=[i for i in range(k) if side[i]==s]
        if fix is None and len(I)>1: M.AddAllDifferent([D[i] for i in I])
        J=I if r%2==0 else [i for i in range(k) if side[i]!=s]
        if r%2 and len(J)!=len(I): J=I=[] ; raise SystemExit('r odd needs a=k-a')
        if same:
            for i in I: M.Add(S[i,r-1]==D[i]+1)
            continue
        X={}
        for i in I:
            for j in J: X[i,j]=M.NewBoolVar(''); M.Add(S[j,r-1]==D[i]+1).OnlyEnforceIf(X[i,j])
        for i in I: M.AddExactlyOne([X[i,j] for j in J])
        for j in J: M.AddExactlyOne([X[i,j] for i in I])
    if fix is None: 
        mx=M.NewIntVar(0,DM,''); M.AddMaxEquality(mx,D)
    V=cp_model.CpSolver(); V.parameters.max_time_in_seconds=T; V.parameters.num_workers=w; V.parameters.random_seed=seed
    st=V.Solve(M)
    if st not in (cp_model.OPTIMAL,cp_model.FEASIBLE): return V.StatusName(st)
    g=V.Value
    return [g(x) if fix is None else x for x in D],side,{x:g(S[x]) for x in S},{x:g(B[x]) for x in B}
def show(R,k,r):
    D,side,S,B=R; L=k*r; print('depths',[('lo' if side[i]==0 else 'hi',D[i]) for i in range(k)],'->',[S[i,r-1]-1 for i in range(k)])
    row={0:['.']*L,1:['.']*L}
    for i in range(k):
        s=side[i]
        for j in range(r):
            s^=1; row[s][S[i,j]-1]=f'{chr(65+i)}{j+1}'; row[s^1][B[i,j]-1]=f'{chr(97+i)}{j+1}'
    print(' '.join(row[0][::-1]),'|',' '.join(row[1]))
if __name__=='__main__':
    k,r,a=map(int,sys.argv[1:4]); T=float(sys.argv[4]) if len(sys.argv)>4 else 50
    R=solve(k,r,a,T,same='same' in sys.argv,w=1); print('k',k,'r',r,'low',a,'ring',2*k*r,R if isinstance(R,str) else ''); 
    if not isinstance(R,str): show(R,k,r)
