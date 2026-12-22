"""Brute force for grow.cpp: all lines reachable from the root alone by inserting a leaf at any place where the
result is again a line (checked directly).  Prints the root slots reached."""
import sys
sys.path.insert(0,'.')
from brk import parse
def lines_reach(nm):
    par,dep=parse(nm);n=len(par);col=[d%2 for d in dep]
    adj=[[] for _ in range(n)]
    for v in range(1,n): adj[v].append(par[v]);adj[par[v]].append(v)
    def ok(pos):
        E=[(v,par[v]) for v in pos if v and par[v] in pos]
        s=sorted(pos[a]+pos[b] for a,b in E)
        return s==list(range(len(pos)-1))
    start=((0,0),)
    seen={start}; frontier=[start]; full=set()
    while frontier:
        nf=[]
        for st in frontier:
            pos=dict(st)
            if len(pos)==n: full.add(pos[0]); continue
            for v in range(n):
                if v in pos: continue
                nb=[w for w in adj[v] if w in pos]
                if len(nb)!=1: continue
                X=col[v]; fx=sum(1 for w in pos if col[w]==X)
                for k in range(fx+1):
                    q={w:(p+1 if col[w]==X and p>=k else p) for w,p in pos.items()}; q[v]=k
                    if ok(q):
                        key=tuple(sorted(q.items()))
                        if key not in seen: seen.add(key); nf.append(key)
        frontier=nf
    return full
if __name__=='__main__':
    for nm in sys.argv[1:]: print(nm,sorted(lines_reach(nm)))
