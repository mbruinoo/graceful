# Does F(beta,s,k), k even, have ANY buildable placement with c at 0?  Exhaustive over graceful labellings with c=0.
import sys
from check import *
def tree(beta,s,k):
    E=[];n=1
    for _ in range(beta): E.append((0,n)); n+=1
    for _ in range(k):
        a=n;n+=1;E.append((0,a))
        for _ in range(s): E.append((a,n)); n+=1
    return E,n
def run(beta,s,k):
    T,n=tree(beta,s,k); m=n-1
    # order vertices BFS so each new vertex has labelled parent
    par={}
    for a,b in T: par[b]=a
    order=list(range(1,n))
    lab={0:0}; used={0}; usedlen=set(); cnt=0; found=[0,0]  # graceful count, buildable count
    sys.setrecursionlimit(10000)
    def rec(i):
        if i==len(order):
            E=[(lab[a],lab[b]) for a,b in T]; found[0]+=1
            if buildable_search(E): found[1]+=1
            return found[1]>0
        v=order[i]; a=lab[par[v]]
        for x in range(1,n):
            if x in used: continue
            l=abs(x-a)
            if l in usedlen: continue
            used.add(x); usedlen.add(l); lab[v]=x
            if rec(i+1): return True
            used.discard(x); usedlen.discard(l); del lab[v]
        return False
    r=rec(0)
    return r,found
for (beta,s,k) in [tuple(map(int,a.split(","))) for a in sys.argv[1:]]:
    print((beta,s,k),'n=',1+beta+k+s*k,run(beta,s,k),flush=True)
