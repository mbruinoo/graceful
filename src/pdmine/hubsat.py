#!/usr/bin/env python3
"""hubsat.py [-free] [-b B] [-t SEC] [-solver NAME] [-plain] < TREES (nested brackets, v outermost): is there a graceful line, v on slot 0 (-free: v anywhere), in which every node other than v (-free: every node)
with at least B leaves (default 3) has a clean set of 1 or 2 of its own leaves?  Prints TREE time FOUND slots | NO | TIMEOUT.   -plain: graceful only.
Clean (README 29): every bracket passes over exactly as many leaves of the set as it has shorter brackets of the set.  Leaves of one node are interchangeable, so the set may be taken to be the first leaf, or the first two with the first one's bracket longer."""
import sys,time,threading
from itertools import combinations
sys.path.insert(0,'../pdfind')
from pdlib import parse,kids,eds
def model(s,B=3,free=False,plain=False):
    par=parse(s);m=len(par);K=kids(par);n=[0];cl=[]
    def V(): n[0]+=1;return n[0]
    x=[[V() for p in range(m)] for u in range(m)];S={L:[V() for _ in range(m-L)] for L in range(1,m)};ed=eds(par);E=[[0]+[V() for L in range(1,m)] for _ in ed]
    def one(v):
        cl.append(list(v))
        if len(v)<=5: cl.extend([-a,-b] for a,b in combinations(v,2));return
        p=None
        for a in v:
            q=V();cl.append([-a,q])
            if p: cl.append([-p,q]);cl.append([-p,-a])
            p=q
    for u in range(m): one(x[u])
    for p in range(m): one([x[u][p] for u in range(m)])
    for L in S: one(S[L]);one([E[i][L] for i in range(len(ed))])
    for i in range(len(ed)): one(E[i][1:])
    for i,(a,b) in enumerate(ed):
        for L in range(1,m):
            for q in range(m):
                sup=[S[L][t] for t in {q,q-L} if 0<=t<m-L]
                for w,o in ((a,b),(b,a)):
                    cl.append([-E[i][L],-x[w][q]]+sup)
                    if 0<=q-L: cl.append([-E[i][L],-x[w][q],-S[L][q-L],x[o][q-L]])
                    if q+L<m: cl.append([-E[i][L],-x[w][q],-S[L][q],x[o][q+L]])
                    cl.append([-E[i][L],-x[w][q]]+[x[o][t] for t in (q-L,q+L) if 0<=t<m])
    if not free: cl.append([x[0][0]])
    lt={}
    for L in S:
        lt[L]=[V() for _ in range(m-L+1)];cl.append([-lt[L][0]]);cl.append([lt[L][m-L]])
        for t in range(m-L): cl+=[[-lt[L][t],lt[L][t+1]],[-S[L][t],lt[L][t+1]],[-S[L][t],-lt[L][t]],[-lt[L][t+1],lt[L][t],S[L][t]]]
    eid={b:i for i,(a,b) in enumerate(ed)}
    # leaves hanging on w (the root v is a leaf of its child if it has degree 1; not used as a hub leaf when pinned)
    for w in range(m):
        lv=[y for y in K[w] if not K[y]]
        if plain or len(lv)<B or (w==0 and not free): 
            if not (free and len(K[0])==1 and w==K[0][0] and len(lv)+1>=B and not plain): continue
        a,b=(lv+[lv[0]])[:2];ov={};le={}
        for y in (a,b):
            ov[y]=[0]+[V() for L in range(1,m)];le[y]=[0]+[V() for L in range(1,m)]     # le[y][L]: bracket of y is shorter than L
            cl.append([-le[y][1]])
            for L in range(1,m-1): cl+=[[-le[y][L],le[y][L+1]],[-E[eid[y]][L],le[y][L+1]],[-E[eid[y]][L],-le[y][L]],[-le[y][L+1],le[y][L],E[eid[y]][L]]]
            for p in range(m):
                for L in range(1,m):
                    hi=lt[L][min(p,m-L)];lo=lt[L][max(0,min(p-L+1,m-L))]
                    cl+=[[-x[y][p],-ov[y][L],hi],[-x[y][p],-ov[y][L],-lo],[-x[y][p],ov[y][L],-hi,lo]]
        s1,s2=V(),V();cl.append([s1,s2])
        for L in range(1,m):
            cl+=[[-s1,-ov[a][L],le[a][L]],[-s1,ov[a][L],-le[a][L]]]
            # s2: b shorter than a; both over iff le[a]; none over iff not le[b]
            cl+=[[-s2,-le[a][L],le[b][L]],[-s2,-le[a][L],ov[a][L]],[-s2,-le[a][L],ov[b][L]],[-s2,le[b][L],-ov[a][L]],[-s2,le[b][L],-ov[b][L]],[-s2,-le[b][L],ov[a][L],ov[b][L]],[-s2,le[a][L],-ov[a][L],-ov[b][L]]]
        for p,q in zip(lv[2:],lv[3:]):            # the other leaves of w in order of slot
            for i in range(m): cl.append([-x[q][i]]+[x[p][j] for j in range(i)])
    return n[0],cl,x,m
def solve(s,sec,name,**k):
    from pysat.solvers import Solver
    nv,cl,x,m=model(s,**k)
    with Solver(name=name,bootstrap_with=cl) as S:
        t=threading.Timer(sec,S.interrupt);t.start();r=S.solve_limited(expect_interrupt=True);t.cancel()
        if r is None: return 'TIMEOUT',None
        if not r: return 'NO',None
        M=set(l for l in S.get_model() if l>0)
        return 'FOUND',[next(p for p in range(m) if x[u][p] in M) for u in range(m)]
if __name__=='__main__':
    a=sys.argv;opt=lambda k,d:a[a.index(k)+1] if k in a else d
    for l in sys.stdin:
        if not l.strip(): continue
        s=l.split()[0];t=time.time();r,p=solve(s,float(opt('-t',60)),opt('-solver','glucose4'),B=int(opt('-b',3)),free='-free' in a,plain='-plain' in a)
        print(s,f'{time.time()-t:.2f}s',r,*(p or []),flush=True)
