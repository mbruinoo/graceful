#!/usr/bin/env python3
"""Exact search (CP-SAT, one thread): trees with exactly three or four piles of at least 2 leaves on a small rest, v any node that is no leaf.
Can v carry 0?   usage: three_piles.py seconds seed"""
import random, sys, time, collections
from ortools.sat.python import cp_model
import networkx as nx
rng = random.Random(int(sys.argv[2])); end = time.time()+float(sys.argv[1]); C = collections.Counter(); seen = set(); Ns = []
while time.time() < end:
    r = rng.randrange(3, 8); E = [(rng.randrange(i), i) for i in range(1, r)]; ps = rng.sample(range(r), min(r, rng.choice((3, 3, 4)))); n = r; size = {}
    N = rng.randrange(r-1+2*len(ps), 25); extra = N-(r-1)-2*len(ps)
    for p in ps: size[p] = 2
    for _ in range(extra): size[rng.choice(ps)] += 1
    piles = {}
    for p in ps: piles[p] = list(range(n, n+size[p])); E += [(p, x) for x in piles[p]]; n += size[p]
    G = nx.Graph(E); inner = [x for x in G if G.degree(x) > 1]; v = rng.choice(inner)
    nx.set_node_attributes(G, {x: str(int(x == v)) for x in G}, 'c'); h = nx.weisfeiler_lehman_graph_hash(G, node_attr='c', iterations=6)
    if h in seen: continue
    seen.add(h); m = cp_model.CpModel(); f = [m.NewIntVar(0, N, '') for _ in range(n)]; L = []; m.AddAllDifferent(f)
    for a, b in E: l = m.NewIntVar(1, N, ''); m.AddAbsEquality(l, f[a]-f[b]); L.append(l)
    m.AddAllDifferent(L); m.Add(f[v] == 0)
    for P in piles.values(): [m.Add(f[a] < f[b]) for a, b in zip(P, P[1:])]
    s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 60; z = s.StatusName(s.Solve(m)); z = 'yes' if z in ('OPTIMAL', 'FEASIBLE') else z
    C[z] += 1; Ns.append(N)
    if z != 'yes': print(z, 'v =', v, 'N =', N, E[:r-1], size, flush=True)
print('three_piles.py:', dict(C), 'N from', min(Ns), 'to', max(Ns))
