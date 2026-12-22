#!/usr/bin/env python3
"""exact.py [-t SEC] [-cnf PREFIX] [-solver NAME] < TREES: decides P(T,v) for each tree (nested brackets, v outermost) by SAT.
Prints "TREE FOUND slots" or "TREE NO" (the formula is unsatisfiable: no line exists) or "TREE TIMEOUT", with the time.
-sorted: only pairs whose removal keeps the order of the brackets.  -alone: no pairs at all, every class needs a leaf that comes off alone (group size 1).  -cnf writes the formula, so that an outside solver can give a proof.
Variables: x[u,p] node u on slot p;  S[L,s] the bracket of length L starts on slot s;  E[e,L] edge e has length L;
over[y,L] the bracket of length L passes over leaf y;  alone[y], pair[y,z].
Rule used (argued in WRITEUP): the rest after taking off y (and z) has no repeated length iff no two brackets whose lengths differ by 1 or 2 become equal."""
import sys,time,threading
from itertools import combinations
from pdlib import *
def model(s,sorted_only=False,alone_only=False):
    par=parse(s);m=len(par);K=kids(par);n=[0];cl=[]
    def V(): n[0]+=1;return n[0]
    x=[[V() for p in range(m)] for u in range(m)]
    S={L:[V() for s_ in range(m-L)] for L in range(1,m)}
    ed=eds(par);E=[[0]+[V() for L in range(1,m)] for _ in ed]
    def amo(v):                      # at most one, ladder
        if len(v)<=5: cl.extend([-a,-b] for a,b in combinations(v,2));return
        p=None
        for i,a in enumerate(v):
            q=V();cl.append([-a,q])
            if p: cl.append([-p,q]);cl.append([-p,-a])
            p=q
    def one(v): cl.append(list(v));amo(v)
    for u in range(m): one(x[u])
    for p in range(m): one([x[u][p] for u in range(m)])
    for L in S: one(S[L]);one([E[i][L] for i in range(len(ed))])
    for i in range(len(ed)): one(E[i][1:])
    for i,(a,b) in enumerate(ed):
        for L in range(1,m):
            for q in range(m):
                sup=[S[L][t] for t in {q,q-L} if 0<=t<m-L]
                # node of an edge of length L is on an end of that bracket; its mate is on the other end
                for w,o in ((a,b),(b,a)):
                    cl.append([-E[i][L],-x[w][q]]+sup)
                    if 0<=q-L: cl.append([-E[i][L],-x[w][q],-S[L][q-L],x[o][q-L]])
                    if q+L<m: cl.append([-E[i][L],-x[w][q],-S[L][q],x[o][q+L]])
                    cl.append([-E[i][L],-x[w][q]]+[x[o][t] for t in (q-L,q+L) if 0<=t<m])
    cl.append([x[0][0]])
    leaves=[i for i in range(1,m) if not K[i]]
    lt={}                            # lt[L][s]: the bracket of length L starts before slot s
    for L in S:
        lt[L]=[V() for _ in range(m-L+1)]
        cl.append([-lt[L][0]]);cl.append([lt[L][m-L]])
        for t in range(m-L):
            cl.append([-lt[L][t],lt[L][t+1]]);cl.append([-S[L][t],lt[L][t+1]]);cl.append([-S[L][t],-lt[L][t]]);cl.append([-lt[L][t+1],lt[L][t],S[L][t]])
    eid={b:i for i,(a,b) in enumerate(ed)}
    ov={}
    for y in leaves:
        ov[y]=[0]+[V() for L in range(1,m)]
        for p in range(m):
            for L in range(1,m):     # over iff p-L < start < p
                hi=lt[L][min(p,m-L)];lo=lt[L][max(0,min(p-L+1,m-L))]
                cl.append([-x[y][p],-ov[y][L],hi]);cl.append([-x[y][p],-ov[y][L],-lo]);cl.append([-x[y][p],ov[y][L],-hi,lo])
    alone={};pair={}
    for y in leaves:
        A=alone[y]=V();viol=[]
        for L in range(1,m-1):
            sk=[E[eid[y]][L],E[eid[y]][L+1]]
            cl.append([-A,ov[y][L],-ov[y][L+1]]+sk)
            w=V();viol.append(w);cl+= [[-w,-ov[y][L]],[-w,ov[y][L+1]],[-w,-sk[0]],[-w,-sk[1]]]
        cl.append([A]+viol)
    for y,z in combinations(leaves,2):
        P=pair[y,z]=V();cl.append([-P,-alone[y]]);cl.append([-P,-alone[z]])
        Ey,Ez=E[eid[y]],E[eid[z]];a,b=ov[y],ov[z]
        for L in range(1,m):
            if L+1<m:
                sk=[-P,Ey[L],Ey[L+1],Ez[L],Ez[L+1]];M=L+1
                cl.append(sk+[a[L],b[L],-a[M],b[M]]);cl.append(sk+[a[L],b[L],a[M],-b[M]])
                cl.append(sk+[-a[L],b[L],-a[M],-b[M]]);
                if sorted_only: cl.append(sk+[a[L],b[L],-a[M],-b[M]])     # forbids the block 02 (lengths L, L+1 change places)
                cl.append(sk+[a[L],-b[L],-a[M],-b[M]])
            if L+2<m:
                M=L+2;cl.append([-P,Ey[L],Ey[M],Ez[L],Ez[M],a[L],b[L],-a[M],-b[M]])
    for c in classes(par):
        cl.append([alone[y] for y in c]+([] if alone_only else [q for (y,z),q in pair.items() if y in c or z in c]))
    return n[0],cl,x,m
def solve(s,sec=0,name='cadical153',sorted_only=False,alone_only=False):
    from pysat.solvers import Solver
    nv,cl,x,m=model(s,sorted_only,alone_only)
    with Solver(name=name,bootstrap_with=cl) as S:
        if sec and name[:4]!='cadi':
            t=threading.Timer(sec,S.interrupt);t.start();r=S.solve_limited(expect_interrupt=True);t.cancel()
        else: r=S.solve()
        if r is None: return 'TIMEOUT',None
        if not r: return 'NO',None
        M=set(l for l in S.get_model() if l>0)
        return 'FOUND',[next(p for p in range(m) if x[u][p] in M) for u in range(m)]
if __name__=='__main__':
    a=sys.argv;opt=lambda k,d:a[a.index(k)+1] if k in a else d
    for l in sys.stdin:
        if not l.strip(): continue
        s=l.split()[0];t=time.time()
        if '-cnf' in a:
            nv,cl,_,_=model(s,'-sorted' in a);open(opt('-cnf','x')+'.cnf','w').write(f'p cnf {nv} {len(cl)}\n'+'\n'.join(' '.join(map(str,c))+' 0' for c in cl)+'\n')
        r,p=solve(s,float(opt('-t',0)),opt('-solver','cadical153'),'-sorted' in a,'-alone' in a)
        print(s,f'{time.time()-t:.2f}s',r,*(p or []),flush=True)
