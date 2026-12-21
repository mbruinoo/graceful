# check_keys.py M: every (tree, vertex) on M dots (trees from networkx) has its rooted key in t2keys_M.txt
# (written by ./t2vert M). Same encoding as t2vert.cpp: "(" + sorted child strings + ")".
# Equivalently: every leaf x of every tree on M+1 dots peels alone (T1) from some graceful line.
import sys, networkx as nx
sys.setrecursionlimit(10000)
M=int(sys.argv[1]); keys=set(l.strip() for l in open(f"t2keys_{M}.txt"))
def enc(A,r,p):
    return "("+"".join(sorted(enc(A,y,r) for y in A[r] if y!=p))+")"
tot=miss=0; seen=set()
for T in nx.nonisomorphic_trees(M):
    A={v:list(T[v]) for v in T}
    for v in T:
        k=enc(A,v,-1)
        if k in seen: continue
        seen.add(k); tot+=1
        if k not in keys: miss+=1; print("MISSING", list(T.edges()), "vertex", v)
print(f"M={M}: (tree, vertex orbit) pairs {tot}, with a T2 slot in some graceful line {tot-miss}, missing {miss}; keys in file {len(keys)}")
