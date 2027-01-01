#!/usr/bin/env python3
"""One big pile.  A core is a tree with two marked nodes: v (to carry 0) and p (to which b more
leaves are hung).  For each b: is there a graceful labelling with v on 0?  Exact (CP-SAT); each
solution is checked again by plain arithmetic.

  python3 pile.py SIZE BMIN BMAX [LIMIT]   all cores with SIZE nodes, v != p, v not a leaf of the core
A core is given as (parent list, v, p).  Leaves of the core at p are not listed (they belong to the pile).
Prints every core that fails for some b in BMIN..BMAX, with the list of failing b; cores D(a,b) are marked."""
import sys, networkx as nx
from ortools.sat.python import cp_model

def solve(edges, v, p, b, limit=60.0):
    """edges on nodes 0..s-1; returns labelling dict core node->number, None (impossible) or 'unknown'."""
    s = len(edges) + 1; N = s - 1 + b
    m = cp_model.CpModel()
    x = [[m.NewBoolVar('') for _ in range(N+1)] for _ in range(s)]      # node i has number a
    for i in range(s): m.AddExactlyOne(x[i])
    m.Add(x[v][0] == 1)
    use = [[x[i][a] for i in range(s)] for a in range(N+1)]
    pay = [[] for _ in range(N+1)]
    val = [sum(a*x[i][a] for a in range(N+1)) for i in range(s)]
    for (i, j) in edges:
        L = [m.NewBoolVar('') for _ in range(N+1)]
        m.Add(L[0] == 0); m.AddExactlyOne(L)
        for a in range(N+1):
            for c in range(N+1):
                if a != c: m.AddBoolOr([x[i][a].Not(), x[j][c].Not(), L[abs(a-c)]])
                else: m.AddBoolOr([x[i][a].Not(), x[j][c].Not()])
        for l in range(1, N+1): pay[l].append(L[l])
    z = [m.NewBoolVar('') for _ in range(N+1)]                          # a leaf of the pile has number a
    for a in range(N+1): m.AddExactlyOne(use[a] + [z[a]])
    for P in range(N+1):                                                # with p on P the pile pays |P-a|
        for l in range(1, N+1):
            t = [z[a] for a in (P-l, P+l) if 0 <= a <= N]
            m.Add(sum(t) + sum(pay[l]) == 1).OnlyEnforceIf(x[p][P])
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = limit
    r = sv.Solve(m)
    if r == cp_model.INFEASIBLE: return None
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return 'unknown'
    f = {i: next(a for a in range(N+1) if sv.Value(x[i][a])) for i in range(s)}
    rest = [a for a in range(N+1) if a not in f.values()]
    ls = sorted([abs(f[i]-f[j]) for i, j in edges] + [abs(f[p]-a) for a in rest])
    assert f[v] == 0 and len(rest) == b and ls == list(range(1, N+1))
    return f

def cores(s):
    """all (edges, v, p): v not a leaf, no leaf next to v, no leaf next to p (they go to the pile)."""
    for T in nx.nonisomorphic_trees(s):
        seen = []
        for v in T:
            for p in T:
                if p == v or T.degree(v) < 2: continue
                if any(T.degree(u) == 1 for u in T[v] if u != p): continue
                if any(T.degree(u) == 1 for u in T[p]): continue
                H = T.copy(); nx.set_node_attributes(H, 0, 'c'); H.nodes[v]['c'] = 1; H.nodes[p]['c'] = 2
                if any(nx.is_isomorphic(H, G, node_match=lambda a, b: a['c'] == b['c']) for G in seen): continue
                seen.append(H); yield list(T.edges()), v, p

def is_D(edges, v, p):
    G = nx.Graph(edges)
    return G.degree(v) == 2 and p in G[v] and G.degree(p) == 1 and all(G.degree(u) == 1 for c in G[v] if c != p for u in G[c] if u != v)

def show(edges, v, p):
    G = nx.Graph(edges)
    def rec(u, w):
        t = ''.join(sorted((rec(c, u) for c in G[u] if c != w), key=lambda q: (len(q), q)))
        return '(' + ('P' if u == p else '') + t + ')'
    return rec(v, None)

if __name__ == '__main__':
    s, b0, b1 = map(int, sys.argv[1:4]); lim = float(sys.argv[4]) if len(sys.argv) > 4 else 60
    tot = bad = 0
    for e, v, p in cores(s):
        tot += 1; F = []; U = []
        for b in range(b0, b1+1):
            r = solve(e, v, p, b, lim)
            if r is None: F.append(b)
            elif r == 'unknown': U.append(b)
        if F or U:
            bad += 1; print(show(e, v, p), 'D(a,b)' if is_D(e, v, p) else 'OTHER', 'fails', F, 'unknown', U, flush=True)
    print(f'size {s}: {tot} cores, pile {b0}..{b1}, {bad} with a failure or unknown', flush=True)
