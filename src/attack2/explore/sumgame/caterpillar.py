"""Spine construction for caterpillars: walk the spine v_0..v_s; at v_i hang all its leaves, then v_{i+1},
at consecutive times (v_0 = L_0, root edge = v_0 and its first child).  Each side then receives labels
0,1,2,... in order.  Checks every caterpillar on n <= Nmax vertices with an independent verifier.
Usage: python3 caterpillar.py Nmax"""
import sys, warnings, networkx as nx
warnings.filterwarnings("ignore")
from padding import verify
def spine(T):
    H = T.copy(); H.remove_nodes_from([v for v in T if T.degree(v) == 1])
    if H.number_of_nodes() == 0: return None
    if any(d > 2 for _, d in H.degree()) or not nx.is_connected(H): return None
    ends = [v for v in H if H.degree(v) <= 1]; p = nx.shortest_path(H, ends[0], ends[-1])
    # extend by one leaf at each end so v_0 and v_s are leaves of T (any leaf neighbour)
    a = next(u for u in T[p[0]] if T.degree(u) == 1 and u not in p)
    b = next(u for u in T[p[-1]] if T.degree(u) == 1 and u not in p and u != a)
    return [a] + p + [b]
def build(T, sp):
    lab = {sp[0]: 0}; side = {sp[0]: 'L'}; edges = []; t = 0
    for i in range(len(sp) - 1):
        v = sp[i]; kids = [u for u in T[v] if u not in lab and u != sp[i + 1]] + [sp[i + 1]]
        for w in kids:
            lab[w] = t - lab[v]; side[w] = 'R' if side[v] == 'L' else 'L'; edges.append((v, w)); t += 1
    assert len(lab) == T.number_of_nodes()
    verify(edges, lab, side)
N = int(sys.argv[1])
for n in range(3, N + 1):
    c = 0
    for T in nx.nonisomorphic_trees(n):
        sp = spine(T)
        if sp is None: continue
        build(T, sp); c += 1
    print(f"n={n}: {c} caterpillars, construction verified")
