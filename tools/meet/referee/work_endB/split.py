# Referee end_B: repair of "M-chains are heavy walks" in class A. For every two-leaf move K -> K' that makes a new end c (on u, covering x),
# with M on K and on K' (no condition if K' is the whole tree): the line K+w (inner dot w first) is graceful and satisfies M, and there
# the covered dot has strictly less demand than u. Also counts how often K+c violates M. Lines are those
# reached from edges by class A moves with M. usage: python3 split.py N
import sys, networkx as nx
from end_lib import *
n=int(sys.argv[1]); C=Counter()
for T in nx.nonisomorphic_trees(n):
    A={v:sorted(T[v]) for v in T}
    def size(c,p): return 1+sum(size(y,c) for y in A[c] if y!=p)
    def dem(at): S=set(at); return {x:sum(size(y,x) for y in A[x] if y not in S) for x in at}
    def M(at): d=dem(at); return max(d[at[0]],d[at[-1]])==max(d.values())
    seen=set(); st=[(u,v) for u in T for v in A[u] if M((u,v))]
    while st:
        at=st.pop()
        if at in seen: continue
        seen.add(at)
        for b,s,new in moves(at,A):
            if not M(b): continue
            st.append(b)
            if len(new)<2 or (b[0]==at[0] and b[-1]==at[-1]): continue
            C['pairs with a new end']+=1; left=b[0]!=at[0]; c=b[0] if left else b[-1]; x=at[0] if left else at[-1]; u=at[-1] if left else at[0]
            w=new[0] if new[1]==c else new[1]; Kw=tuple(z for z in b if z!=c); Kc=tuple(z for z in b if z!=w); d=dem(Kw)
            if not(graceful(Kw,A) and graceful(Kc,A)): C['BAD not graceful']+=1
            if not M(Kw): C['BAD K+w fails M']+=1
            if not d[x]<d[u]: C['BAD covered dot not smaller']+=1
            if not M(Kc): C['K+c fails M']+=1
print(f'n={n}',dict(C))
