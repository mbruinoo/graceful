# 0 on the end of a bare leg of a nodes at v  <->  0 on v without the leg;  and the w=0 reduction, by plain search over all trees
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from trees import *
def cnt(g, fix):
    n=len(g); o=[0]; 
    for v in o: o+= [u for u in g[v] if u not in o]
    par={u:[w for w in g[u] if w in o[:o.index(u)]] for u in o}; f={}
    def rec(i,num,ln):
        if i==n: return 1
        v=o[i]; t=0
        for x in ([fix[v]] if v in fix else range(n)):
            if num>>x&1 or (v not in fix and x in fix.values()): continue
            if par[v]:
                l=abs(x-f[par[v][0]])
                if ln>>l&1: continue
            else: l=0
            f[v]=x; t+=rec(i+1,num|1<<x,ln|(1<<l if l else 0))
        return t
    return rec(0,0,0)
T=all_trees(8); c=0
for m in range(2,8):
    for s in T[m]:
        for v in range(m):
            z=cnt(tree(s),{v:0})
            for a in range(1,9-m):
                g=[list(x) for x in tree(s)]; p=v
                for _ in range(a): g.append([p]); g[p].append(len(g)-1); p=len(g)-1
                assert cnt(g,{p:0})==z; c+=1
print("end-of-leg lemma ok",c)
