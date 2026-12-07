# Describe trees given as "a-b a-b ..." lines (from `onestep ... MISSED=1` output) in words.
import sys, re, networkx as nx
def describe(T):
    br = [u for u in T if T.degree(u) >= 3]
    if not br: return f"path P{T.number_of_nodes()}"
    if len(br) == 1:
        c = br[0]; H = T.copy(); H.remove_node(c)
        legs = sorted((len(C) for C in nx.connected_components(H)), reverse=True)
        return "spider S(" + ",".join(map(str, legs)) + ")"
    # general: for each branch vertex, list pendant paths; and the branch skeleton
    parts = []
    for b in br:
        H = T.copy(); H.remove_node(b)
        arms = []
        for C in nx.connected_components(H):
            if all(T.degree(u) <= 2 for u in C): arms.append(str(len(C)))
        parts.append(f"deg{T.degree(b)}[arms {','.join(sorted(arms, reverse=True))}]")
    sk = T.subgraph(br); d = nx.shortest_path_length(T, br[0], br[1]) if len(br) == 2 else None
    s = " ; ".join(parts)
    if d is not None: s += f" ; branch vertices at distance {d}"
    diam = nx.diameter(T)
    return s + f" ; diameter {diam}"
for line in sys.stdin:
    es = re.findall(r"(\d+)-(\d+)", line)
    if not es: continue
    T = nx.Graph(); T.add_edges_from((int(a), int(b)) for a, b in es)
    print(f"n={T.number_of_nodes()}: {describe(T)}   [{line.strip()}]")
