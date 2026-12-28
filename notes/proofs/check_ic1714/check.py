"""Checks for notes/ic_17_14_read_27dec.md. Needs ortools (and networkx for `thm14`).
  python3 check.py lemma9   # report Lemma 9 and Lemma 10, caterpillars of at most 34 nodes
  python3 check.py ends     # report Theorem 3's lobsters: a spine end on an extreme place
  python3 check.py thm14    # report Theorem 14, trees with a perfect matching, 2..14 nodes
  python3 check.py fig9     # report Figure 9: trees of 8 nodes with a perfect matching and no alpha-labelling
"""
import sys, itertools
from solve import q

def cat(spine, I):                       # spine v1..vn, one leaf at each index in I
    E = [(i, i+1) for i in range(spine-1)]; N = spine
    for i in I: E.append((i-1, N)); N += 1
    return N, E

def lemma9():
    fam = [((),2),((4,),2),((4,5),2),((7,),2),((7,8),2),((4,5,9),2),((4,9),2),
           ((),1),((4,5),1),((4,),1),((7,),1),((7,8),1),((4,5,9),1),((4,9),1)]
    for I, b in fam:
        no, sizes = [], []
        for n in range(5, 61):
            if any(not 3 < i < n-b for i in I) or n-b <= 3: continue
            N, E = cat(n, I)
            if N > 34: continue
            sizes.append(N)
            r = q(N, E, [(2, 1), (n-b-1, 0)])     # v3 on the top place, v_(n-b) on place 0
            if r != 1: no.append((N, r))
        print(I, b, 'sizes', min(sizes), '-', max(sizes), 'none:', no, flush=True)
    for name, n, I in [('E1',8,(7,)),('E2',9,(7,)),('E3',9,(7,8)),('E4',6,(4,)),('E5',10,(4,5,9)),('E6',10,(4,9))]:
        N, E = cat(n, I); print(name, N, q(N, E, [(2, 1)]))

def ends():
    def tree(w):                         # spine x0..x(m+1); inner letters 0, L, P
        m = len(w); E = [(i, i+1) for i in range(m+1)]; N = m+2
        for i, c in enumerate(w, 1):
            if c == 'L': E.append((i, N)); N += 1
            if c == 'P': E += [(i, N), (N, N+1)]; N += 2
        return N, E
    forb = lambda w: w.startswith(('0P', 'LP', 'LLP'))
    tot, fail = 0, []
    for m in range(9):
        for t in itertools.product('0LP', repeat=m):
            w = ''.join(t); N = m+2+w.count('L')+2*w.count('P')
            if N > 22 or N < 3 or forb(w[::-1]): continue   # far end not forbidden
            N, E = tree(w); tot += 1
            if q(N, E, [(0, 1)]) != 1: fail.append(w)       # x0 on the top place
        print('inner letters', m, 'words so far', tot, 'failures', len(fail), flush=True)

def thm14():
    import networkx as nx
    def alphas(T):
        V = list(T); n = len(V); col = nx.bipartite.color(T)
        order = [V[0]] + [b for a, b in nx.bfs_edges(T, V[0])]
        par = {b: a for a, b in nx.bfs_edges(T, V[0])}
        for low in (0, 1):
            k = sum(col[v] == low for v in V); lab, us, ud = {}, set(), set()
            def rec(i):
                if i == n: yield dict(lab); return
                v = order[i]
                for t in (range(k) if col[v] == low else range(k, n)):
                    if t in us: continue
                    d = abs(t-lab[par[v]]) if i else None
                    if d in ud: continue
                    if i: ud.add(d)
                    us.add(t); lab[v] = t
                    yield from rec(i+1)
                    us.discard(t); del lab[v]
                    if i: ud.discard(d)
            yield from rec(0)
    cnt = bad = 0
    for n in range(2, 15, 2):
        for T in nx.nonisomorphic_trees(n):
            M = nx.max_weight_matching(T, maxcardinality=True)
            if 2*len(M) != n: continue
            idx = {v: i for i, e in enumerate(M) for v in e}
            C = nx.Graph(); C.add_nodes_from(range(n//2))
            C.add_edges_from((idx[a], idx[b]) for a, b in T.edges() if idx[a] != idx[b])
            col = nx.bipartite.color(C)
            rhs = abs(2*sum(col.values())-len(C)) <= 1 and (len(C) == 1 or next(alphas(C), None) is not None)
            lhs = any(all(f[a]+f[b] == n-1 for a, b in M) for f in alphas(T))
            cnt += 1; bad += lhs != rhs
        print(n, 'trees so far', cnt, 'mismatches', bad, flush=True)

def fig9():
    import networkx as nx
    none = []
    for T in nx.nonisomorphic_trees(8):
        if 2*len(nx.max_weight_matching(T, maxcardinality=True)) != 8: continue
        r = q(8, list(T.edges()), [])
        assert r != -1
        if r == 0: none.append(sorted(d for _, d in T.degree()))
    print('no alpha-labelling:', len(none), 'tree(s), degrees', none)

{'fig9': fig9, 'lemma9': lemma9, 'ends': ends, 'thm14': thm14}[sys.argv[1]]()
