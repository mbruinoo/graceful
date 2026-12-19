"""Sorted gaps of graceful lines. Gap g (0..n) is just before slot g. Gap g is SORTED if the brackets over it
are exactly the k longest (lengths n-k..n-1). Claim: a new leaf on dot v inserted at gap g gives a graceful line of
tree+leaf iff g is sorted (k crossing) and v ends at distance n-k from slot g after the insertion.
Usage: python3 peelgap.py M [verify]   (all trees on 3..M dots, all graceful lines; python3 -I not needed)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import networkx as nx
from leafpeel import lines
from collections import Counter

def sorted_gaps(n, lab, E):
    """dict g -> k for sorted gaps"""
    out = {}
    for g in range(n+1):
        ls = sorted(abs(lab[a]-lab[b]) for a, b in E if min(lab[a], lab[b]) < g <= max(lab[a], lab[b]))
        k = len(ls)
        if ls == list(range(n-k, n)): out[g] = k
    return out

def served_by_rule(n, lab, E, sg):
    """set of (g, v) the rule says work"""
    s = set()
    for g, k in sg.items():
        for v in range(len(lab)):
            sp = lab[v] + (lab[v] >= g)
            if abs(sp-g) == n-k: s.add((g, v))
    return s

def served_direct(n, lab, E):
    s = set()
    for g in range(n+1):
        nl = [y + (y >= g) for y in lab]
        base = {abs(nl[a]-nl[b]) for a, b in E}
        if len(base) != n-1: continue  # (cannot happen to fail by collision except via repair) still checked below
        for v in range(n):
            if abs(nl[v]-g) not in base and abs(nl[v]-g) <= n and len(base | {abs(nl[v]-g)}) == n and max(base | {abs(nl[v]-g)}) == n:
                s.add((g, v))
    return s

def trees(n):
    for T in nx.nonisomorphic_trees(n):
        adj = [list(T[v]) for v in range(n)]
        order = [0]; par = [-1]*n; seen = {0}
        for v in order:
            for w in adj[v]:
                if w not in seen: seen.add(w); par[w] = v; order.append(w)
        yield T, adj, order, par, list(T.edges())

if __name__ == "__main__":
    M = int(sys.argv[1]); verify = len(sys.argv) > 2
    for n in range(3, M+1):
        nl = dis = 0
        for T, adj, order, par, E in trees(n):
            for lab in lines(n, adj, order, par):
                nl += 1
                if verify:
                    a = served_by_rule(n, lab, E, sorted_gaps(n, lab, E)); b = served_direct(n, lab, E)
                    if a != b: dis += 1
        print(n, "lines", nl, "rule vs direct disagreements", dis, flush=True)
