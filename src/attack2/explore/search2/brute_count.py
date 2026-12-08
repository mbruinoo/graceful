# brute_count.py < trees : for each tree, the number of distinct final placements (vertex -> label) reachable from
# every edge (labels 0,1 either way) by L and D moves, straight from the definitions (try every insertion, keep graceful).
import sys
from itertools import product
def run(E):
    n=len(E)+1; adj={i:set() for i in range(n)}
    for u,v in E: adj[u].add(v); adj[v].add(u)
    def graceful(lab):
        m=len(lab)-1; d=sorted(abs(lab[u]-lab[v]) for u,v in E if u in lab and v in lab); return d==list(range(1,m+1))
    seen=set(); finals=set(); stack=[]
    for u,v in E:
        for a,b in ((u,v),(v,u)): stack.append({a:0,b:1})
    while stack:
        lab=stack.pop(); key=frozenset(lab.items())
        if key in seen: continue
        seen.add(key); m=len(lab)-1
        if m==n-1: finals.add(key); continue
        fr=[w for w in range(n) if w not in lab and any(y in lab for y in adj[w])]
        for w in fr:
            for g in range(m+2):
                t={x:z+(z>=g) for x,z in lab.items()}; t[w]=g
                if graceful(t): stack.append(t)
        if m+2<=n-1:
            for w1 in fr:
                for w2 in fr:
                    if w1==w2: continue
                    for g1 in range(m+2):
                        for g2 in range(g1,m+2):
                            t={x:z+(z>=g1)+(z>=g2) for x,z in lab.items()}; t[w1]=g1; t[w2]=g2+1
                            if graceful(t): stack.append(t)
    return len(finals)
for line in sys.stdin:
    p=line.split(); t=list(map(int,p[1:])); E=[(t[i],t[i+1]) for i in range(0,len(t),2)]
    print(p[0],"finals=%d"%run(E))
