# Describe the trees listed in u<n>_unbuildable.txt / u<n>_nofree.txt (lines starting "S ... edges a-b ...").
# Usage: python3 describe.py u12_unbuildable.txt
import sys, networkx as nx
def branches(G, c, avoid=None):
    out = []
    for w in G[c]:
        if w == avoid: continue
        H = G.copy(); H.remove_edge(c, w); comp = nx.node_connected_component(H, w)
        sub = G.subgraph(comp); out.append((len(comp), nx.eccentricity(sub, w)))
    return sorted(out, reverse=True)
for line in open(sys.argv[1]):
    if not line.startswith("S "): continue
    E = [tuple(map(int, x.split("-"))) for x in line.split("edges")[1].split()]
    G = nx.Graph(E); n = G.number_of_nodes()
    deg = sorted((d for _, d in G.degree()), reverse=True)
    spine = [v for v in G if G.degree(v) > 1]; cat = nx.is_connected(G.subgraph(spine)) and max(dict(G.subgraph(spine).degree()).values(), default=0) <= 2
    C = nx.center(G)
    if len(C) == 1: desc = f"centre {C[0]} (deg {G.degree(C[0])}), branches (size, depth) {branches(G, C[0])}"
    else: desc = f"bicentre; sides (size, depth) {branches(G, C[0], C[1])} | {branches(G, C[1], C[0])}"
    print(f"n={n} diam={nx.diameter(G)} leaves={deg.count(1)} degs={deg} caterpillar={cat} {desc}")
    print("   edges", " ".join(f"{a}-{b}" for a, b in E))
# skeleton: branch vertices (deg >= 3) with the lengths of the bare paths between them / to leaves
def skeleton(G):
    B = [v for v in G if G.degree(v) >= 3]; out = []
    for b in B:
        legs = []; links = []
        for w in G[b]:
            prev, cur, L = b, w, 1
            while G.degree(cur) == 2:
                nxt = [x for x in G[cur] if x != prev][0]; prev, cur, L = cur, nxt, L + 1
            (legs if G.degree(cur) == 1 else links).append(L if G.degree(cur) == 1 else (L, cur))
        out.append((b, sorted(legs, reverse=True), links))
    return out
if len(sys.argv) > 2:
    for line in open(sys.argv[1]):
        if not line.startswith("S "): continue
        E = [tuple(map(int, x.split("-"))) for x in line.split("edges")[1].split()]
        G = nx.Graph(E); sk = skeleton(G)
        print("  ".join(f"[vertex {b}: legs {l} links {k}]" for b, l, k in sk))
