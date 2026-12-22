# two.py M KM secs : for arms L1, L2 <= M: the pairs (K1, K2), minimal, with K1,K2 <= KM, that have a line with a gap under every arc, x1 on slot 0, x2 beside the gap.
# At such a line K1 and K2 can both grow for ever (leaf at the far end; leaf beside the gap).
import sys
from multiprocessing import Pool
from ortools.sat.python import cp_model
def line(K,L,secs,s=0,t=0,extra=None,seed=0):
    r=len(K);N=[];E=[];grp=[]
    for i in range(r):
        N.append(('x',i))
        if L[i]>=0:N.append(('y',i));E.append((('x',i),('y',i)))
        if i:E.append((('x',i-1),('x',i)))
        for c,k,p in (('k',K[i],'x'),('l',max(L[i],0),'y')):
            g=[(c,i,j) for j in range(k)];N+=g;E+=[((p,i),v) for v in g];grp.append(g)
    side=lambda v:(v[1]+(v[0] in 'yk'))%2
    p=sum(side(v)==0 for v in N);n=len(N);M=cp_model.CpModel()
    P={v:M.NewIntVar(0,p-1,'') if side(v)==0 else M.NewIntVar(p,n-1,'') for v in N};M.AddAllDifferent(P.values());D=[]
    for u,v in E:
        d=M.NewIntVar(1,n-1,'');lo,hi=(u,v) if side(u)==0 else (v,u);M.Add(d==P[hi]-P[lo]);D.append(d)
    M.AddAllDifferent(D)
    if s is not None:M.Add(P[('x',0)]==s)
    if t is not None:
        e=('x',r-1);M.Add(P[e]==(p-1-t if side(e)==0 else p+t))
    for g in grp:
        for u,v in zip(g,g[1:]):M.Add(P[u]<P[v])
    if extra:extra(M,P,p,n)
    S=cp_model.CpSolver();S.parameters.max_time_in_seconds=secs;S.parameters.num_workers=1;S.parameters.random_seed=seed
    r=S.StatusName(S.Solve(M))
    if r not in('OPTIMAL','FEASIBLE'):return ('no' if r=='INFEASIBLE' else '?'),None
    pos={S.Value(P[v]):v[0]+str(v[1]+1) for v in N};return 'yes',' '.join(pos[i] for i in range(p))+' / '+' '.join(pos[i] for i in range(p,n))
def job(a):
    L1,L2,KM,secs=a;good=[];unk=[]
    for k in sorted(((i,j) for i in range(KM+1) for j in range(KM+1)),key=lambda k:(sum(k),k)):
        if any(g[0]<=k[0] and g[1]<=k[1] for g,_ in good):continue
        r,l=line(k,(L1,L2),secs)
        if r=='yes':good.append((k,l))
        elif r=='?':unk.append(k)
    return L1,L2,good,unk
if __name__=='__main__':
    M,KM,secs=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
    with Pool(4) as P:
        for L1,L2,g,u in P.imap(job,[(a,b,KM,secs) for a in range(M+1) for b in range(M+1)]):
            print(L1,L2,'least K:',' '.join(f'({k[0]},{k[1]})' for k,_ in g),' undecided' if u else '',u if u else '')
            for k,l in g: print('    ',k,l) if '-v' in sys.argv else None
