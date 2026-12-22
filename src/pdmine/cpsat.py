#!/usr/bin/env python3
"""cpsat.py [-b B] [-t SEC] < TREES (v outermost): a P line (v on slot 0, classes under symmetries fixing v and every node with at least B leaves, default 5) in which each such node, v included, has a clean set of 1 or 2 of its own leaves.
Joins the formulas of ../pdfind/exact.py and hubsat.py.  NO refutes CP(B).  FOUND still has to pass out/cpb (an "02" pair could need a bracket of a clean set in its block).  Prints TREE x FOUND slots | NO | TIMEOUT."""
import sys,time
sys.path.insert(0,'../pdfind')
import exact,hubsat
from pdlib import parse,kids
def hubclasses(B):
    def f(par):
        K=kids(par);m=len(par);hub=[sum(not K[k] for k in K[u])>=B for u in range(m)]
        def can(u,y): return '*' if u==y else ('[%d'%u if hub[u] else '(')+''.join(sorted(can(k,y) for k in K[u]))+')'
        d={}
        for y in range(1,m):
            if not K[y]: d.setdefault(can(0,y),[]).append(y)
        return list(d.values())
    return f
def solve(s,B,sec,name='cadical153'):
    from pysat.solvers import Solver
    import threading
    exact.classes=hubclasses(B)
    n1,c1,x1,m=exact.model(s);n2,c2,x2,_=hubsat.model(s,B=B,free=True)
    sh=lambda a:a+n1 if a>0 else a-n1
    cl=c1+[[sh(a) for a in c] for c in c2]+[c for u in range(m) for p in range(m) for c in ([-x1[u][p],sh(x2[u][p])],[x1[u][p],-sh(x2[u][p])])]
    with Solver(name=name,bootstrap_with=cl) as S:
        t=threading.Timer(sec,S.interrupt);t.start();r=S.solve_limited(expect_interrupt=True);t.cancel()
        if r is None: return 'TIMEOUT',[]
        if not r: return 'NO',[]
        M=set(l for l in S.get_model() if l>0);return 'FOUND',[next(p for p in range(m) if x1[u][p] in M) for u in range(m)]
if __name__=='__main__':
    a=sys.argv;opt=lambda k,d:a[a.index(k)+1] if k in a else d
    for l in sys.stdin:
        if l.strip():
            s=l.split()[0];t=time.time();r,p=solve(s,int(opt('-b',5)),float(opt('-t',60)),'glucose4');print(s,f'{time.time()-t:.1f}s',r,*p,flush=True)
