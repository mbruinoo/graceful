# Describe the exceptions printed by `onestep rot N` (reads its output on stdin).
import sys, re, networkx as nx
m = None
for line in sys.stdin:
    h = re.match(r"m=(\d+)", line)
    if h: m = int(h.group(1)); continue
    if "bad vertices" not in line: continue
    es = re.findall(r"(\d+)-(\d+)", line.split("bad vertices")[0])
    T = nx.Graph(); T.add_edges_from((int(a), int(b)) for a, b in es)
    vs = [int(x) for x in line.split(":")[-1].split()]
    v = vs[0]
    kind = "leaf" if T.degree(v) == 1 else f"internal deg {T.degree(v)}"
    extra = ""
    if T.degree(v) == 2:
        a, b = list(T.neighbors(v))
        H = T.copy(); H.remove_node(v)
        ca = H.subgraph(nx.node_connected_component(H, a)); cb = H.subgraph(nx.node_connected_component(H, b))
        def sh(C, r):
            if all(C.degree(u) <= 1 or u == r for u in C) and all(nx.shortest_path_length(C, r, u) <= 1 for u in C):
                return f"hub with {C.number_of_nodes()-1} leaves"
            return f"subtree on {C.number_of_nodes()} vertices: " + str(sorted(nx.relabel_nodes(C, {u: i for i, u in enumerate(C)}).edges()))
        extra = f"  sides: [{sh(ca,a)}] -- v -- [{sh(cb,b)}]"
    print(f"n={m} {kind}{extra}")
