import sys, networkx as nx
def fam_A(T):
    S = T.subgraph([x for x in T if T.degree(x) > 1]); return S.number_of_nodes() == 0 or max(dict(S.degree()).values()) <= 2
def fam_C(T):
    for r in T:
        depth = nx.single_source_shortest_path_length(T, r); lev = {}
        for v, d in depth.items(): lev.setdefault(d, set()).add(T.degree(v) - (v != r))
        if all(len(s) == 1 for s in lev.values()): return True
    return False
def arms(T):
    big = [v for v in T if T.degree(v) >= 3]
    if len(big) > 1: return None
    if not big: return [T.number_of_nodes() - 1]
    c = big[0]; R = T.copy(); R.remove_node(c); return sorted(len(k) for k in nx.connected_components(R))
def helper(T, c, away):
    others = [u for u in T[c] if u != away]; return len(others) >= 1 and all(T.degree(u) == 1 for u in others)
def fam_F(T):
    for path in ([v for v in T if T.degree(v) in (2, 3)],):
        P = set()
        for v in T:
            cs = [c for c in T[v] if helper(T, c, v) and T.degree(c) >= 2]
            if len(cs) >= 1: P.add(v)
        for sub in [P]:
            if not sub: continue
            H = T.subgraph(sub)
            if not nx.is_connected(H) or max(dict(H.degree()).values(), default=0) > 2: continue
            ok = True; seen = set(sub)
            for v in sub:
                off = [c for c in T[v] if c not in sub]
                if len(off) != 1 or not helper(T, off[0], v): ok = False; break
                seen.add(off[0]); seen.update(u for u in T[off[0]] if u != v)
            if ok and len(seen) == T.number_of_nodes(): return True
    return False
def fam_G(T):
    for v in T:
        if T.degree(v) < 2: continue
        ok = True; seen = {v}
        for u in T[v]:
            if T.degree(u) != 2: ok = False; break
            c = [w for w in T[u] if w != v][0]
            if not helper(T, c, u): ok = False; break
            seen.update([u, c]); seen.update(w for w in T[c] if w != u)
        if ok and len(seen) == T.number_of_nodes(): return True
    return False
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for n in range(lo, hi + 1):
        for T in nx.nonisomorphic_trees(n):
            L = arms(T)
            bits = [fam_A(T), nx.diameter(T) <= 5, fam_C(T), L is not None and len(L) <= 4,
                    L is not None and L == list(range(1, len(L) + 1)), fam_F(T), fam_G(T)]
            order = list(nx.bfs_tree(T, nx.center(T)[0])); idx = {v: i for i, v in enumerate(order)}
            par = {t: s for s, t in nx.bfs_edges(T, nx.center(T)[0])}
            print(n, ''.join(c if b else '.' for c, b in zip('ABCDEFG', bits)), ' '.join(str(idx[par[v]]) for v in order[1:]))
