"""Lemma 1, exhaustively on small lines, no restriction on v, p or D: every graceful line of a tree on m <= M nodes (any node on 0), every
clean leaf y, every clean set D not containing y / containing y: after doubling D the line is graceful, slot 0 keeps its node, y and all clean sets stay clean."""
from base import *
import sys
M=int(sys.argv[1])
from collections import Counter
C=Counter()
def lines(m):
    def rec(d,E,comp):
        if d==0: yield list(E); return
        for a in range(m-d):
            b=a+d
            if comp[a]==comp[b]: continue
            c2=[comp[a] if c==comp[b] else c for c in comp]
            yield from rec(d-1,E+[(a,b)],c2)
    yield from rec(m-1,[],list(range(m)))
for m in range(3,M+1):
    for E in lines(m):
        pos={i:i for i in range(m)}; deg=Counter(x for e in E for x in e); lf=[x for x in range(m) if deg[x]==1]
        cs=[D for k in range(1,len(lf)+1) for D in itertools.combinations(lf,k) if clean(pos,E,set(D))]
        ys=[D[0] for D in cs if len(D)==1]; C['lines',m]+=1
        for D in cs:
            q,F=double(pos,E,set(D),'c'); assert is_line(q,F)
            if deg[0]>1: assert q[0]==0
            C['doublings',m]+=1
            r,G=remove(q,F,{('c',d) for d in D}); assert r==pos and sorted(G)==sorted(E)
            for Z in cs: assert clean(q,F,set(Z)),(E,D,Z)
            assert clean(q,F,{('c',d) for d in D})
            par={a:b for e in E for a,b in (e,e[::-1])}
            for y in ys:
                a,b=remove(q,F,{y}); assert is_line(a,b); C['ready kept',m]+=1
                if y in D: C['y in D',m]+=1
                p=par[y]
                if any(par[d]==p for d in D if d!=y): C['D on p',m]+=1
                if any(par[d]==0 for d in D): C['D on slot-0 node',m]+=1
                if any(abs(d-y)==1 for d in D): C['D next to y',m]+=1
for k in ('lines','doublings','ready kept','y in D','D on p','D on slot-0 node','D next to y'): print(k,[C[k,m] for m in range(3,M+1)])
