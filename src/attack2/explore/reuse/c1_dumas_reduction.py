# C1. Dumas, "Almost all trees are graceful", p.4, proof of Lemma 3.1 (the reduction), and the table (3.1) start.
#  Condition (*) at root o: >= 2 non-leaf neighbours, or 1 non-leaf neighbour and >= 2 leaf neighbours.
#  If (*) fails and o is not a star centre: o has one non-leaf neighbour u and at most one leaf neighbour.
#  U = branch at u (T minus o and its leaf neighbour), s = |U|.
#  Claim: u carries 0 in U  =>  o carries 0 in T  (labels: u=0..., o=s, complement i -> s-i, leaf at o gets s+1).
# Also: (a) the converse, (b) (*) roots that cannot carry 0, (c) (*) roots that carry 0 but have no table-(3.1) start.
# usage: python3 c1_dumas_reduction.py ZTAB.pkl NMAX
import sys, pickle
import networkx as nx
from common import ahu, adjacency, is_graceful

D = pickle.load(open(sys.argv[1], 'rb')); Z, S3 = D['Z'], D['S3']
NMAX = int(sys.argv[2])

def carry0(adj, r):
    return ahu(adj, r) in Z[len(adj) - 1]

for n in range(3, NMAX + 1):
    c = dict(nonstar_fail=0, leaf=0, deg2=0, imp_ok=0, imp_bad=0, built_ok=0, conv_bad=0,
             star=0, star_bad=0, starroot=0, starroot_no0=0, starroot_no31=0)
    conv_ex = None; no31_ex = None
    seen = set()                      # count vertex ORBITS: one per rooted form
    for T in nx.nonisomorphic_trees(n):
        adj = [list(T.neighbors(v)) for v in range(n)]
        deg = [len(a) for a in adj]
        for o in range(n):
            key = ahu(adj, o)
            if key in seen: continue
            seen.add(key)
            nl = [w for w in adj[o] if deg[w] >= 2]; lf = [w for w in adj[o] if deg[w] == 1]
            star = len(nl) >= 2 or (len(nl) == 1 and len(lf) >= 2)
            if star:
                c['starroot'] += 1
                if not carry0(adj, o):
                    c['starroot_no0'] += 1
                elif n >= 8 and ahu(adj, o) not in S3[n - 1]:
                    c['starroot_no31'] += 1
                    if no31_ex is None: no31_ex = (sorted(T.edges()), o)
                continue
            if not nl:
                c['star'] += 1
                if not carry0(adj, o): c['star_bad'] += 1
                continue
            c['nonstar_fail'] += 1
            u = nl[0]
            assert len(nl) == 1 and len(lf) <= 1
            c['leaf' if not lf else 'deg2'] += 1
            drop = {o} | set(lf)
            keep = [v for v in range(n) if v not in drop]; idx = {v: i for i, v in enumerate(keep)}
            Uadj = [[idx[w] for w in adj[v] if w not in drop] for v in keep]
            s = len(keep)
            cu, co = carry0(Uadj, idx[u]), carry0(adj, o)
            if cu:
                if co: c['imp_ok'] += 1
                else: c['imp_bad'] += 1; print('IMPLICATION FAILS', n, sorted(T.edges()), o)
                # explicit construction from a witness labelling of (U, u)
                W = Z[s - 1][ahu(Uadj, idx[u])]
                E = [(s - b, s - a) for a, b in W] + [(0, s)]    # o = s, then complement: o -> 0, u -> s
                if lf: E.append((0, s + 1))
                ok = is_graceful(E, n) and ahu(adjacency(E, n), 0) == ahu(adj, o)
                c['built_ok' if ok else 'BUILD_FAIL'] = c.get('built_ok' if ok else 'BUILD_FAIL', 0) + 1
            elif co:
                c['conv_bad'] += 1
                c['conv_bad_' + ('deg2' if lf else 'leaf')] = c.get('conv_bad_' + ('deg2' if lf else 'leaf'), 0) + 1
                if conv_ex is None: conv_ex = (sorted(T.edges()), o, u, 'leaf-nbr' if lf else 'leaf')
    print(f'n={n} orbits={len(seen)}', c)
    if conv_ex: print('   converse fails, first example: edges', conv_ex[0], 'o =', conv_ex[1], 'u =', conv_ex[2], conv_ex[3])
    if no31_ex: print('   (*) root carries 0 but no table-(3.1) start, first:', no31_ex)
