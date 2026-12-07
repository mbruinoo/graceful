# Stuck placements (no removable leaf, no removable 2-leg) and bracket jumps. For every stuck tree placement on n
# vertices: can ONE jump (one bracket moved along its rail, still a tree) make it free?  Two versions:
#   any  = the tree shape may change;   same = the jumped placement must be the same tree shape (a relabelling move).
import sys, itertools, networkx as nx
from networkx.algorithms.graph_hashing import weisfeiler_lehman_graph_hash as wl
def tree(E, n):
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in E:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        par[ra] = rb
    return True
def free(E, n):
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    def good(dele):
        mp = {}; k = 0
        for x in range(n):
            if x not in dele: mp[x] = k; k += 1
        L = [abs(mp[a] - mp[b]) for a, b in E if a in mp and b in mp]; return len(set(L)) == len(L)
    for v in range(n):
        if len(adj[v]) == 1:
            w = adj[v][0]
            if good({v}) or (len(adj[w]) == 2 and n > 3 and good({v, w})): return True
    return False
def shape(E): return wl(nx.Graph(E), iterations=6)
for n in range(6, int(sys.argv[1]) + 1):
    m = n - 1; stuck = any1 = same1 = tot = 0
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = [(pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1)]
        if not tree(E, n): continue
        tot += 1
        if free(E, n): continue
        stuck += 1; a1 = s1 = False; sh = None
        for d in range(1, m + 1):
            for a in range(n - d):
                if a == pos[d - 1]: continue
                F = E[:d - 1] + [(a, a + d)] + E[d:]
                if not tree(F, n) or not free(F, n): continue
                a1 = True
                if sh is None: sh = shape(E)
                if shape(F) == sh: s1 = True; break
            if s1: break
        any1 += a1; same1 += s1
    print(f"n={n}: placements {tot}; stuck {stuck} ({100*stuck/tot:.1f}%); freed by one jump {any1} ({100*any1/max(stuck,1):.1f}% of stuck); freed by one jump keeping the tree shape {same1} ({100*same1/max(stuck,1):.1f}%)", flush=True)
