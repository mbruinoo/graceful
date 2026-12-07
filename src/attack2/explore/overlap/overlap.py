# Where the families of trees known to be graceful overlap.  One row per tree on n vertices, one column per family.
# Columns (status Classical unless said; attributions recalled from memory, not re-checked):
#  A caterpillar (Rosa 1967)            B diameter <= 5 (Hrnciar-Haviar 2001)    C symmetrical tree (Bermond-Sotteau 1976)
#  D spider with <= 4 legs (Huang-Kotzig-Rosa 1982)   E olive tree (Pastel-Raynaud 1978)   F firecracker (Chen-Lu-Yeh 1997)
#  G banana tree (Sethuraman-Jesintha 2009)           H covered by Theorem F of README section 15 (Proved, this repo)
import sys, networkx as nx
from collections import Counter
sys.path.insert(0, '../coverage')
def caterpillar(T):
    S = T.subgraph([x for x in T if T.degree(x) > 1]); return S.number_of_nodes() == 0 or max(dict(S.degree()).values()) <= 2
def symmetrical(T):
    for r in T:
        depth = nx.single_source_shortest_path_length(T, r); lev = {}
        for v, d in depth.items(): lev.setdefault(d, set()).add(T.degree(v) - (v != r))
        if all(len(s) == 1 for s in lev.values()): return True
    return False
def legs(T):
    big = [v for v in T if T.degree(v) >= 3]
    if len(big) > 1: return None
    if not big: return [T.number_of_nodes() - 1]
    c = big[0]; R = T.copy(); R.remove_node(c); return sorted(len(k) for k in nx.connected_components(R))
def star_centre(T, c, away):  # every neighbour of c except `away` is a leaf, and there is at least one
    others = [u for u in T[c] if u != away]; return len(others) >= 1 and all(T.degree(u) == 1 for u in others)
def firecracker(T):
    for path in ([v for v in T if T.degree(v) in (2, 3)],):
        P = set()
        for v in T:
            cs = [c for c in T[v] if star_centre(T, c, v) and T.degree(c) >= 2]
            if len(cs) >= 1: P.add(v)
        for sub in [P]:
            if not sub: continue
            H = T.subgraph(sub)
            if not nx.is_connected(H) or max(dict(H.degree()).values(), default=0) > 2: continue
            ok = True; seen = set(sub)
            for v in sub:
                off = [c for c in T[v] if c not in sub]
                if len(off) != 1 or not star_centre(T, off[0], v): ok = False; break
                seen.add(off[0]); seen.update(u for u in T[off[0]] if u != v)
            if ok and len(seen) == T.number_of_nodes(): return True
    return False
def banana(T):
    for v in T:
        if T.degree(v) < 2: continue
        ok = True; seen = {v}
        for u in T[v]:
            if T.degree(u) != 2: ok = False; break
            c = [w for w in T[u] if w != v][0]
            if not star_centre(T, c, u): ok = False; break
            seen.update([u, c]); seen.update(w for w in T[c] if w != u)
        if ok and len(seen) == T.number_of_nodes(): return True
    return False
if __name__ == "__main__":
    from cover import covered
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); rows = open(sys.argv[3], 'w') if len(sys.argv) > 3 else None
    for n in range(lo, hi + 1):
        sig = Counter(); tot = 0
        for T in nx.nonisomorphic_trees(n):
            tot += 1; L = legs(T)
            bits = [caterpillar(T), nx.diameter(T) <= 5, symmetrical(T), L is not None and len(L) <= 4,
                    L is not None and L == list(range(1, len(L) + 1)), firecracker(T), banana(T), covered(T)]
            s = ''.join(c if b else '.' for c, b in zip('ABCDEFGH', bits)); sig[s] += 1
            if rows:
                par = dict(nx.bfs_predecessors(T, nx.center(T)[0])); order = list(nx.bfs_tree(T, nx.center(T)[0])); idx = {v: i for i, v in enumerate(order)}
                rows.write(f"{n} {s} {' '.join(str(idx[par[v]]) for v in order[1:])}\n")
        print(f"n={n}: trees {tot}; in no family {sig['........']} ({100*sig['........']/tot:.1f}%)")
        for s, c in sorted(sig.items(), key=lambda x: -x[1]): print(f"   {s}  {c}")
        sys.stdout.flush()
