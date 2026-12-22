# capsat.py HOLES [secs] > lines : for a hole 1,q2,...,qR with K1 = 0, finds by constraint solver an inner line of x2..xR: x2 on slot 0, a centre z on slot 1 on the same side,
# last spine node beside the gap (so its leaf number is free as well), then applies the cap rule. The solver chooses z and how many of the leaves of x2 and xR are really used.
import sys,random
from multiprocessing import Pool
from ortools.sat.python import cp_model
from conelib import *
from cap import cap
def solve(q,K,z,a,b,secs,seed=0):
    """q arms, K leaf numbers of the inner word (spine nodes 0..r-1); K[0] replaced by a, K[-1] by b; z = ('x' or 'y', i): that centre gets one leaf less here, the cap rule gives it back"""
    r=len(q);K=list(K);K[0]=a;K[-1]=b;L=list(q)
    if z[0]=='x':K[z[1]]-=1
    else:L[z[1]]-=1
    if min(K)<0 or min(L)<0:return None
    N=[];E=[];grp=[]
    for i in range(r):
        N+=[('x',i),('y',i)];E.append((('x',i),('y',i)))
        if i:E.append((('x',i-1),('x',i)))
        for c,k,p in (('k',K[i],'x'),('l',L[i],'y')):
            g=[(c,i,j) for j in range(k)];N+=g;E+=[((p,i),v) for v in g];grp.append(g)
    side=lambda v:(v[1]+(v[0] in 'yk'))%2
    A=[v for v in N if side(v)==0];p=len(A);n=len(N);M=cp_model.CpModel()
    P={v:M.NewIntVar(0,p-1,str(v)) if side(v)==0 else M.NewIntVar(p,n-1,str(v)) for v in N}
    M.AddAllDifferent(P.values());D=[]
    for u,v in E:
        d=M.NewIntVar(1,n-1,'');lo,hi=(u,v) if side(u)==0 else (v,u);M.Add(d==P[hi]-P[lo]);D.append(d)
    M.AddAllDifferent(D);M.Add(P[('x',0)]==0);M.Add(P[z[:2]]==1)
    M.Add(P[('x',r-1)]==(p-1 if side(('x',r-1))==0 else p))
    for g in grp:
        for u,v in zip(g,g[1:]):M.Add(P[u]<P[v])
    S=cp_model.CpSolver();S.parameters.max_time_in_seconds=secs;S.parameters.num_workers=1;S.parameters.random_seed=seed
    if S.Solve(M) not in (cp_model.OPTIMAL,cp_model.FEASIBLE):return None
    pos={S.Value(P[v]):v for v in N};nm=lambda v:v[0]+str(v[1]+1)
    return ' '.join(nm(pos[i]) for i in range(p))+' / '+' '.join(nm(pos[i]) for i in range(p,n))
def job(a):
    p,x,secs=a;q=p[1:];K=x[1:];r=len(q);out=[]
    zs=[('x',i) for i in range(2,r,2)]+[('y',i) for i in range(1,r,2)]
    ab=sorted(((i,j) for i in range(min(K[0],3)+1) for j in range(min(K[-1],3)+1)),key=sum)
    for i,j in ab:
        for z in zs:
            s=solve(q,K,z,i,j,secs)
            if s:
                c=cap(s,0);tok,na=parse(c);assert graceful(tok,na),c
                W=word(tok);assert list(W[1::2])==list(p),(W,p)
                out+=[show(c,p),show(cap(s,1),p)];break
        if out:break
    return p,x,out
if __name__=='__main__':
    secs=float(sys.argv[2]) if len(sys.argv)>2 else 5
    H=[]
    for l in open(sys.argv[1]):
        t=l.split();p=tuple(map(int,t[1].split(',')));x=tuple(map(int,t[2:]))
        if p[0]==1 and x[0]==0:H.append((p,x,secs))
    n=0
    with Pool(4) as P:
        for p,x,o in P.imap_unordered(job,H):
            n+=bool(o);print('no line for',p,x,file=sys.stderr) if not o else [print(l) for l in o]
    print(f'capsat: {n} of {len(H)} holes got a line',file=sys.stderr)
