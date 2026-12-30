# all non-isomorphic trees on n nodes, one parent list per line (node i>0 has parent p[i]<i)
import sys
def canon(adj):
    n=len(adj); deg=[len(a) for a in adj]; leaves=[v for v in range(n) if deg[v]<=1]; rem=n
    while rem>2:
        rem-=len(leaves); new=[]
        for v in leaves:
            for u in adj[v]:
                deg[u]-=1
                if deg[u]==1: new.append(u)
        leaves=new
    def code(v,p): return '('+''.join(sorted(code(u,v) for u in adj[v] if u!=p))+')'
    return min(code(c,-1) for c in leaves)
def trees(n):
    level=[[-1]]
    for k in range(2,n+1):
        seen=set(); nxt=[]
        for t in level:
            for v in range(k-1):
                s=t+[v]; adj=[[] for _ in range(k)]
                for i in range(1,k): adj[i].append(s[i]); adj[s[i]].append(i)
                c=canon(adj)
                if c not in seen: seen.add(c); nxt.append(s)
        level=nxt
    return level
if __name__=='__main__':
    for t in trees(int(sys.argv[1])): print(' '.join(map(str,t[1:])))
