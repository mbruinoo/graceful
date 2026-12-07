"""Legs of length 2 hung from a vertex with ANY label. T on m edges, u a vertex, g any graceful
labelling of T; open one gap of w = 2k cells at position p (old labels >= p move up w); hang k legs
u - a - b with a, b in the gap. Does it work for some (g, p)?  Also split by whether u can carry 0."""
import itertools, sys, collections
import networkx as nx
def legs_from(x, H, R):
    def rec(Hs, Rs):
        if not Hs: return True
        for a in Hs:
            d1 = abs(a-x)
            if d1 not in Rs: continue
            for b in Hs:
                d = abs(a-b)
                if b == a or d == d1 or d not in Rs: continue
                if rec(Hs - {a, b}, Rs - {d1, d}): return True
        return False
    return rec(frozenset(H), frozenset(R))
M = int(sys.argv[1])
for m in range(2, M+1):
    trees = list(nx.nonisomorphic_trees(m+1)); allg = []
    for T in trees:
        E = list(T.edges); G = []
        for perm in itertools.permutations(range(m+1)):
            if perm[0] > m - perm[0] and False: continue
            if len({abs(perm[a]-perm[b]) for a, b in E}) == m: G.append(perm)
        allg.append(G)
    for k in (1, 2, 3, 4):
        w = 2*k; n = m+w; pairs = okpairs = 0; non0 = non0ok = 0; bylabel = collections.Counter(); fails = []
        for T, G in zip(trees, allg):
            E = list(T.edges)
            for u in T.nodes:
                pairs += 1; can0 = any(g[u] in (0, m) for g in G); non0 += (not can0)
                hit = False; labs = set()
                for g in G:
                    for p in range(1, m+1):
                        s = [x if x < p else x+w for x in g]
                        D = {abs(s[a]-s[b]) for a, b in E}
                        if len(D) < m: continue
                        if legs_from(s[u], range(p, p+w), set(range(1, n+1))-D):
                            hit = True; labs.add(g[u]); break
                okpairs += hit
                if not can0: non0ok += hit
                if not hit and len(fails) < 3: fails.append((sorted(E), u))
                for l in labs: bylabel[l] += 1
        print(f"m={m} k={k}: (tree,vertex) pairs {pairs}; some gap works: {okpairs}; vertices that cannot carry 0: {non0}, of those working: {non0ok}")
        print("    pairs working with the vertex at old label L:", [bylabel[l] for l in range(m+1)])
        if fails: print("    fails:", fails)
        sys.stdout.flush()
