# least.py : are the bounds of the pair rule least? and what about unequal numbers of arms, and a leaves-only node in the middle? exact (constraint solver)
import sys,itertools
from multiprocessing import Pool
from ortools.sat.python import cp_model
from math import gcd
from functools import reduce
def solve(sp,secs):
    """a line with a gap under every arc, first spine node on slot 0, last one beside the gap. sp = list of (K, arms)"""
    N=[];E=[];grp=[];sd={};pr=None
    def node(v,s,p=None):
        N.append(v);sd[v]=s
        if p:E.append((p,v))
        return v
    for i,(K,A) in enumerate(sp):
        x=node(('x',i),i%2,pr);pr=x;grp.append([node(('k',i,j),1-i%2,x) for j in range(K)]);last=None
        for j,a in enumerate(A):
            y=node(('y',i,j),1-i%2,x);grp.append([node(('l',i,j,q),i%2,y) for q in range(a)])
            if last and last[1]==a:grp.append([last[0],y])
            last=(y,a)
    p=sum(s==0 for s in sd.values());n=len(N);M=cp_model.CpModel()
    P={v:M.NewIntVar(0,p-1,'') if sd[v]==0 else M.NewIntVar(p,n-1,'') for v in N};M.AddAllDifferent(P.values());D=[]
    for u,v in E:
        d=M.NewIntVar(1,n-1,'');lo,hi=(u,v) if sd[u]==0 else (v,u);M.Add(d==P[hi]-P[lo]);D.append(d)
    M.AddAllDifferent(D);M.Add(P[('x',0)]==0);e=('x',len(sp)-1);M.Add(P[e]==(p-1 if sd[e]==0 else p))
    for g in grp:
        for u,v in zip(g,g[1:]):M.Add(P[u]<P[v])
    S=cp_model.CpSolver();S.parameters.max_time_in_seconds=secs;S.parameters.num_workers=1
    r=S.StatusName(S.Solve(M));return {'OPTIMAL':'yes','FEASIBLE':'yes','INFEASIBLE':'no'}.get(r,'?')
def job(a):return a,solve(a[1],a[2])
def least(name,mk,KM,secs,items,P):
    """for each item: minimal (K1,K2) among 0..KM"""
    J=[((it,k),mk(it,k),secs) for it in items for k in itertools.product(range(KM+1),repeat=2)];R={}
    for (t,_,_),r in P.imap_unordered(job,J,4):R.setdefault(t[0],{})[t[1]]=r
    for it in items:
        y=[k for k,r in R[it].items() if r=='yes'];q=[k for k,r in R[it].items() if r=='?']
        mn=[k for k in y if not any(j!=k and j[0]<=k[0] and j[1]<=k[1] for j in y)]
        print(name,it,'least:',sorted(mn),('undecided '+str(q)) if q else '',flush=True)
if __name__=='__main__':
    w=sys.argv[1]
    with Pool(4) as P:
        if w=='two':  # two arms on each
            it=[(A,B) for A in itertools.combinations_with_replacement(range(1,4),2) for B in itertools.combinations_with_replacement(range(1,4),2) if A<=B]
            least('2+2 arms',lambda t,k:[(k[0],t[0]),(k[1],t[1])],4,2,it,P)
        if w=='uneq':
            it=[(A,B) for A in ((1,),(2,),(3,)) for B in itertools.combinations_with_replacement(range(1,4),2)]
            least('1+2 arms',lambda t,k:[(k[0],t[0]),(k[1],t[1])],4,2,it,P)
        if w=='mid':
            it=[(a,b,c) for a in (1,2,3) for c in (1,2,3) if a<=c for b in range(5)]
            least('arm, b leaves, arm',lambda t,k:[(k[0],(t[0],)),(t[1],()),(k[1],(t[2],))],3,2.5,it,P)
