"""SAT test: does a branch have a line with the root on slot t (optionally with a corner leaf: a leaf, not the
root, at an end of the edge of sum 0 or of sum n-2)?  Variables x[v,p]: node v on place p of its side.
Every found line is checked from the definition.  Needs python-sat (pip install python-sat)."""
import sys,itertools,time
sys.path.insert(0,'.')
from brk import parse
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical153,Glucose4
import threading
def solve(nm,t,corner=False,timeout=None,mark=None):
    par,dep=parse(nm); n=len(par); side=[d%2 for d in dep]
    S=[[v for v in range(n) if side[v]==c] for c in (0,1)]; sz=[len(S[0]),len(S[1])]
    deg=[0]*n
    for v in range(1,n): deg[v]+=1; deg[par[v]]+=1
    pool=IDPool(); X=lambda v,p: pool.id(('x',v,p)); Y=lambda e,s: pool.id(('y',e,s))
    cls=[]
    for c in (0,1):
        for v in S[c]:
            lits=[X(v,p) for p in range(sz[c])]
            cls+=CardEnc.equals(lits,1,vpool=pool,encoding=EncType.seqcounter).clauses
        for p in range(sz[c]):
            lits=[X(v,p) for v in S[c]]
            cls+=CardEnc.equals(lits,1,vpool=pool,encoding=EncType.seqcounter).clauses
    cls.append([X(0,t)])
    if mark is not None:
        u,end=mark; cls.append([X(u,0 if end==0 else sz[side[u]]-1)])
    E=list(range(1,n))   # edge v-par[v]
    for v in E:
        a,b=(v,par[v]) if side[v]==0 else (par[v],v)
        for s in range(n-1):
            terms=[]
            for i in range(max(0,s-sz[1]+1),min(sz[0]-1,s)+1):
                j=s-i
                # x[a,i] and x[b,j] -> y[v,s]
                cls.append([-X(a,i),-X(b,j),Y(v,s)])
                terms.append((i,j))
            # y[v,s] -> some term: y -> x[a,i] for some i with partner; encode y -> OR_i x[a,i] and y and x[a,i] -> x[b,s-i]
            cls.append([-Y(v,s)]+[X(a,i) for i,j in terms])
            for i,j in terms: cls.append([-Y(v,s),-X(a,i),X(b,j)])
            for i in range(sz[0]):
                if not any(i==ii for ii,_ in terms): cls.append([-Y(v,s),-X(a,i)])
    for s in range(n-1):
        cls+=CardEnc.atmost([Y(v,s) for v in E],1,vpool=pool,encoding=EncType.seqcounter).clauses
    if corner:
        good=[v for v in E if (deg[v]==1) or (deg[par[v]]==1 and par[v]!=0)]
        cls.append([Y(v,0) for v in good]+[Y(v,n-2) for v in good])
    with Glucose4(bootstrap_with=cls) as sol:
        if timeout:
            tm=threading.Timer(timeout,lambda: sol.interrupt()); tm.start()
            ok=sol.solve_limited(expect_interrupt=True); tm.cancel()
            if ok is None: return 'timeout'
        else: ok=sol.solve()
        if not ok: return None
        m=set(l for l in sol.get_model() if l>0)
        pos=[None]*n
        for v in range(n):
            for p in range(sz[side[v]]):
                if X(v,p) in m: pos[v]=p
        sums=sorted(pos[v]+pos[par[v]] for v in E)
        assert sums==list(range(n-1)) and pos[0]==t
        for c in (0,1): assert sorted(pos[v] for v in S[c])==list(range(sz[c]))
        if corner:
            assert any((pos[v]+pos[par[v]] in (0,n-2)) and ((deg[v]==1) or (deg[par[v]]==1 and par[v]!=0)) for v in E)
        return pos
if __name__=='__main__':
    nm=sys.argv[1]
    for t in map(int,sys.argv[2:]):
        t0=time.time(); r=solve(nm,t); r2=solve(nm,t,True)
        print(t, 'line' if r else 'none', 'corner-leaf line' if r2 else 'no corner-leaf line', '%.1fs'%(time.time()-t0))
