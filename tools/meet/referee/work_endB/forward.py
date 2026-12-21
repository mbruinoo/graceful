# Referee end_B: the literal form of the fixed-end lemma, forwards, tree by tree, labelled dots. usage: python3 forward.py N
# For each tree on N dots, class X and dot v: lines (of all subtrees of T) with v on slot 0 reachable from an edge, against those
# reachable from an edge v-y while v stays on slot 0.
import sys, networkx as nx
from end_lib import *
n=int(sys.argv[1]); bad=0; tot=Counter()
for T in nx.nonisomorphic_trees(n):
    A={v:sorted(T[v]) for v in T}; F={}; F0={}; lay={(u,v) for u in T for v in A[u]}
    for e in lay: F[e]=set('TNBA'); F0[e]=set('TNBA')
    by=[set() for _ in range(n+1)]; by[2]=lay
    for m in range(2,n+1):
        for at in by[m]:
            if F[at]!=F0.get(at,set()): bad+=1
            for X in F[at]: tot[X]+=1
            for b,s,_ in moves(at,A):
                if not s&F[at]: continue
                by[len(b)].add(b); F.setdefault(b,set()).update(s&F[at])
                if b[0]==at[0]: F0.setdefault(b,set()).update(s&F0.get(at,set()))
print(f'n={n}: lines with a chosen end dot {dict(tot)}, free != fixed: {bad}')
