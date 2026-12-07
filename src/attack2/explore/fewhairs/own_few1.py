"""Few hairs: T a tree on m edges, v a vertex, add k < 2m+1 legs of length 2 at v.
Question: is there a graceful labelling of the big tree (v = 0, n = m + 2k edges) in which the old tree
'keeps its shape': squeezing out the 2k new labels (order kept) leaves a graceful labelling of T?
I.e. a graceful labelling g of T with g(v) = 0, stretched open at 2k holes H, the new legs landing in H.
Output per (m, k): how many (T, v) work; where the holes sit (as fractions of the rail)."""
import itertools, sys, collections
import networkx as nx
M = int(sys.argv[1]); KMAX = int(sys.argv[2])
def gracefuls(T, v, m):
    nodes = [x for x in T.nodes if x != v]; E = list(T.edges); out = []
    for perm in itertools.permutations(range(1, m+1)):
        g = dict(zip(nodes, perm)); g[v] = 0
        if len({abs(g[a]-g[b]) for a, b in E}) == m: out.append(g)
    return out
def legs(H, R):
    """pair up holes H into legs 0-a-b with lengths a and |a-b| filling R exactly"""
    H = sorted(H); R = set(R)
    def rec(Hs, Rs, acc):
        if not Hs: return acc
        for a in Hs:
            if a not in Rs: continue
            for b in Hs:
                d = abs(a-b)
                if b == a or d == a or d not in Rs: continue
                r = rec(Hs - {a, b}, Rs - {a, d}, acc + [(a, b)])
                if r is not None: return r
            
        return None
    return rec(frozenset(H), frozenset(R), [])
for m in range(2, M+1):
    for k in range(1, KMAX+1):
        if k >= 2*m+1: continue
        n = m + 2*k; tot = ok = nog = 0; frac = collections.Counter(); nsol = 0; ex = []; fails = []
        for T in nx.nonisomorphic_trees(m+1):
            seen = set()
            for v in T.nodes:
                key = (T.degree(v), tuple(sorted(nx.single_source_shortest_path_length(T, v).values())), tuple(sorted(T.degree(u) for u in T[v])))
                if key in seen: continue      # crude symmetry reduction (may keep a few duplicates out)
                seen.add(key)
                G = gracefuls(T, v, m)
                if not G: nog += 1; continue
                tot += 1; found = False
                for H in [tuple(range(p, p+2*k)) for p in range(1, n-2*k+2)]:
                    Hs = set(H); keep = [x for x in range(n+1) if x not in Hs]   # keep[i] = stretched position of old label i
                    for g in G:
                        D = {abs(keep[g[a]]-keep[g[b]]) for a, b in T.edges}
                        if len(D) < m: continue
                        R = set(range(1, n+1)) - D
                        L = legs(Hs, R)
                        if L is not None:
                            nsol += 1; found = True
                            for h in H: frac[round(h/n, 2)] += 1
                            if len(ex) < 2: ex.append((sorted(T.edges), v, g, H, L))
                ok += found
                if not found: fails.append((sorted(T.edges), v))
        print(f"m={m} k={k} n={n}: (tree,vertex) pairs with 0 possible at v: {tot} (not possible: {nog}); ONE-PLACE stretch works for {ok}; solutions {nsol}")
        if nsol:
            bins = collections.Counter()
            pos = collections.Counter()
            for f, c in frac.items(): bins[min(int(f*10), 9)] += c
            print("   holes by tenth of the rail:", [bins[i] for i in range(10)])
        if fails: print("   fails:", fails[:4])
        sys.stdout.flush()
