"""Independent checker for sum-game labellings printed by `PRINT=1 sumfast n` (lines starting SOL).
Checks from scratch: tree is a tree on n vertices; labels nonnegative; adjacent vertices on opposite
sides; labels distinct within each side; edge sums are exactly 0..n-2; growth: adding edges in order of
sum, the first edge has both labels 0 and every later edge has exactly one endpoint already present;
if a forced last leaf is given, its edge has sum n-2.  Also checks the trees are pairwise non-isomorphic
(networkx) and counts them.   Usage: python3 check.py n < file"""
import sys, warnings, networkx as nx
warnings.filterwarnings("ignore")
n = int(sys.argv[1]); seen = []; cnt = 0; hashes = {}
for line in sys.stdin:
    if not line.startswith('SOL'): continue
    head, labs = line.split('|'); parts = head.split()
    forced = int(parts[1]); E = [tuple(map(int, e.split('-'))) for e in parts[2:]]
    L = labs.split(); side = [x[0] for x in L]; lab = [int(x[1:]) for x in L]
    G = nx.Graph(E); assert G.number_of_nodes() == n and nx.is_tree(G)
    for u, v in E: assert side[u] != side[v]
    for s in 'LR':
        ls = [lab[v] for v in range(n) if side[v] == s]; assert len(ls) == len(set(ls)) and min(ls) >= 0
    sums = sorted((lab[u] + lab[v], u, v) for u, v in E)
    assert [s for s, _, _ in sums] == list(range(n - 1))
    _, a, b = sums[0]; assert lab[a] == 0 and lab[b] == 0; pres = {a, b}
    for _, u, v in sums[1:]:
        assert (u in pres) + (v in pres) == 1; pres |= {u, v}
    if forced >= 0: assert sums[-1][1] == forced or sums[-1][2] == forced
    if forced < 0:
        h = nx.weisfeiler_lehman_graph_hash(G)
        for H in hashes.get(h, []): assert not nx.is_isomorphic(G, H)
        hashes.setdefault(h, []).append(G)
    cnt += 1
print(f"n={n}: {cnt} labellings verified")
