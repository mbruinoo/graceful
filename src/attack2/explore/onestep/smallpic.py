# Pictures for the smallest case: DH(2,1) (= spider S(3,1,1)) on 6 vertices, leaf added at the middle v.
import itertools, networkx as nx
def placements(m):
    for pos in itertools.product(*[range(1, m - k + 1) for k in range(1, m)]):
        G = nx.Graph(); G.add_nodes_from(range(1, m + 1)); G.add_edges_from((pos[k-1], pos[k-1]+k) for k in range(1, m))
        if nx.is_tree(G): yield pos, G
def draw(pos):
    m = len(pos) + 1; out = []
    for k in range(m - 1, 0, -1):
        a = pos[k-1]; b = a + k; row = ""
        for i in range(1, m + 1):
            row += ("|" if i in (a, b) else ".") + ("__" if a <= i < b else "  ")
        out.append(f"{k:3d}  " + row.rstrip())
    out.append("     " + "".join(f"{i:<3d}" for i in range(1, m + 1)))
    return "\n".join(out)
T = nx.Graph([(0,1),(0,2),(0,3),(3,4),(4,5)])  # c1=0 with leaves 1,2 ; v=3 ; c2=4 with leaf 5
T2 = T.copy(); T2.add_edge(3, 6)
P6 = list(placements(6)); P7 = list(placements(7))
Ts = [p for p, G in P6 if nx.is_isomorphic(G, T)]
Qs = [p for p, G in P7 if nx.is_isomorphic(G, T2)]
print(len(Ts), "labellings of T;", len(Qs), "of T+leaf at v")
def R(P, Q): return min(sum(Q[k] != P[k] + s for k in range(len(P))) for s in (0, 1))
def E(P, Q):
    n = len(P) + 1; qe = {frozenset((Q[k], Q[k]+k+1)) for k in range(n)}; best = (99, 0)
    for x in range(1, n + 2):
        f = lambda a: a + 1 if a >= x else a
        best = min(best, (sum(frozenset((f(P[k]), f(P[k]+k+1))) not in qe for k in range(n - 1)), x))
    return best
for P in Ts:
    G = [G for p, G in P6 if p == P][0]
    print("P", P, " R-best", min(R(P, Q) for Q in Qs), " E-best", min(E(P, Q) for Q in Qs))
P = Ts[0]; Q = min(Qs, key=lambda Q: R(P, Q)); print(draw(P)); print(draw(Q))
Q = min(Qs, key=lambda Q: E(P, Q)); print("E", E(P, Q)); print(draw(Q))
