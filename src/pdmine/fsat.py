#!/usr/bin/env python3
"""fsat.py [-b B] [-t SEC] < TREES (nested brackets, v outermost): graceful line with v on slot 0 in which, for EVERY type of branch at v (more than one node) with at least B (default 4) copies, one or two copies form an F-set
(condition F, WRITEUP: inner brackets in pairs of lengths l, l+1; nodes of D strictly under a bracket = number of shorter D-brackets, one less for the longer of a pair).  Prints TREE time FOUND slots | NO | TIMEOUT.
Leaves on v are left out (they can always go outside)."""
import sys,time,threading
sys.path.insert(0,'../pdfind')
import hubsat
from pdlib import parse,kids,eds,codes
def model(s,B=4):
    n,cl,x,m=hubsat.model(s,plain=True);n=[n];par=parse(s);K=kids(par);C=codes(par);ed=eds(par);eid={b:i for i,(a,b) in enumerate(ed)}
    def V(): n[0]+=1;return n[0]
    # recover E variables by rebuilding the numbering of hubsat.model: x (m*m), S (sum m-L), then E in order
    base=m*m+sum(m-L for L in range(1,m));E=[[0]+[base+i*(m-1)+L for L in range(1,m)] for i in range(len(ed))]
    sb=m*m;S={}
    for L in range(1,m): S[L]=[sb+t+1 for t in range(m-L)];sb+=m-L
    lt={}
    for L in S:
        lt[L]=[V() for _ in range(m-L+1)];cl.append([-lt[L][0]]);cl.append([lt[L][m-L]])
        for t in range(m-L): cl+=[[-lt[L][t],lt[L][t+1]],[-S[L][t],lt[L][t+1]],[-S[L][t],-lt[L][t]],[-lt[L][t+1],lt[L][t],S[L][t]]]
    typ={}
    for u in K[0]: typ.setdefault(C[u],[]).append(u)
    def sub(u):
        r=[u]
        for y in K[u]: r+=sub(y)
        return r
    def nodes(u):    # same order for equal codes
        r=[u]
        for y in sorted(K[u],key=lambda y:C[y]): r+=nodes(y)
        return r
    for c,us in typ.items():
        us=sorted(us)
        # equal branches: tops in order of slot is not imposed (the F-set is taken to be the first one or two)
        if c=='()' or len(us)<B: continue
        a,b=nodes(us[0]),nodes(us[1]);two=V();D=a+b;k=len(D);top={us[0],us[1]};in2=set(b)
        ov={}
        for y in D:
            ov[y]=[0]+[V() for _ in range(1,m)]
            for p in range(m):
                for L in range(1,m):
                    hi=lt[L][min(p,m-L)];lo=lt[L][max(0,min(p-L+1,m-L))];g=[-two] if y in in2 else []
                    cl+=[g+[-x[y][p],-ov[y][L],hi],g+[-x[y][p],-ov[y][L],-lo],g+[-x[y][p],ov[y][L],-hi,lo]]
            if y in in2: cl+=[[two,-ov[y][L]] for L in range(1,m)]
        outer={};inner={}
        for L in range(1,m):
            outer[L]=V();inner[L]=V()
            for y in D:
                q=outer[L] if y in top else inner[L];g=[-two] if y in in2 else [];cl.append(g+[-E[eid[y]][L],q])
            cl.append([-outer[L]]+[E[eid[y]][L] for y in D if y in top]);cl.append([-inner[L]]+[E[eid[y]][L] for y in D if y not in top])
            if us[1] in D: cl.append([two,-E[eid[us[1]]][L],-outer[L]])
            for y in b:
                if y not in top: cl.append([two,-E[eid[y]][L],-inner[L]])
        up={}
        for L in range(1,m):
            up[L]=V()
            if L==1: cl.append([-up[1]]);continue
            cl+=[[-up[L],inner[L]],[-up[L],inner[L-1]],[-up[L],-up[L-1]],[up[L],-inner[L],-inner[L-1],up[L-1]]]
        for L in range(1,m): cl.append([-inner[L],up[L]]+([inner[L+1]] if L+1<m else []))
        # r[L][j]: at least j D-brackets shorter than L;   c[L][j]: at least j nodes of D under the bracket of length L
        r={1:[None]+[V() for _ in range(k)]};cl+=[[-z] for z in r[1][1:]]
        for L in range(2,m):
            r[L]=[None]+[V() for _ in range(k)];d=V();cl+=[[-d,outer[L-1],inner[L-1]],[d,-outer[L-1]],[d,-inner[L-1]]]
            for j in range(1,k+1):
                cl.append([-r[L-1][j],r[L][j]]);cl.append([-r[L][j],r[L-1][j],d])
                if j>1: cl.append([-r[L][j],r[L-1][j],r[L-1][j-1]]);cl.append([-d,-r[L-1][j-1],r[L][j]])
                else: cl.append([-d,r[L][1]])
            if k: cl.append([-d,-r[L-1][k]])
        for L in range(1,m):
            prev=None
            for i,y in enumerate(D):          # sequential counter, exact
                cur=[None]+[V() for _ in range(k)];o=ov[y][L]
                for j in range(1,k+1):
                    pj=prev[j] if prev else None;pj1=(prev[j-1] if prev and j>1 else None)
                    if prev: cl.append([-pj,cur[j]])
                    if j==1: cl.append([-o,cur[1]])
                    elif prev: cl.append([-o,-pj1,cur[j]])
                    cl.append([-cur[j],o]+([pj] if prev else []))
                    if j>1: cl.append([-cur[j]]+([pj,pj1] if prev else []))
                prev=cur
            for j in range(1,k+1):
                cl+=[[up[L],-prev[j],r[L][j]],[up[L],prev[j],-r[L][j]]]
                if j<k: cl+=[[-up[L],-prev[j],r[L][j+1]],[-up[L],prev[j],-r[L][j+1]]]
                else: cl.append([-up[L],-prev[k]])
    return n[0],cl,x,m
if __name__=='__main__':
    from pysat.solvers import Solver
    a=sys.argv;opt=lambda k,d:a[a.index(k)+1] if k in a else d
    for l in sys.stdin:
        if not l.strip(): continue
        s=l.split()[0];t0=time.time();nv,cl,x,m=model(s,int(opt('-b',4)))
        with Solver(name='glucose4',bootstrap_with=cl) as S:
            t=threading.Timer(float(opt('-t',60)),S.interrupt);t.start();r=S.solve_limited(expect_interrupt=True);t.cancel();p=[]
            if r: M=set(q for q in S.get_model() if q>0);p=[next(q for q in range(m) if x[u][q] in M) for u in range(m)]
        print(s,f'{time.time()-t0:.2f}s','TIMEOUT' if r is None else 'FOUND' if r else 'NO',*p,flush=True)
