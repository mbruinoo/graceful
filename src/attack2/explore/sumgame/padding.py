"""Padding construction (Proposition in the report): for any tree T and any edge xy, attach new leaves
to x and y (as needed) so that the result has a sum-game labelling with root edge xy.
Rule: take T's other edges in any growth order (here BFS from xy).  For the next edge (v, w), v present:
if t - l(v) is free on w's side s, place it at time t; otherwise hang a padding leaf at time t on the
root vertex lying on side s (label 0), so the padding leaf gets label t on the other side (always free:
every label present at time t is at most t-1), and try again.  Padding never uses a label on side s, so
after finitely many paddings t - l(v) exceeds every used label of side s and the edge is placed.  Every output is checked by an independent verifier.
Usage: python3 padding.py Nmax"""
import sys, warnings, networkx as nx
warnings.filterwarnings("ignore")
def verify(edges, lab, side):
    q = len(edges)
    for u, v in edges: assert side[u] != side[v]
    for s in 'LR':
        ls = [lab[v] for v in lab if side[v] == s]; assert len(ls) == len(set(ls)) and min(ls) >= 0
    S = sorted((lab[u] + lab[v], u, v) for u, v in edges); assert [s for s, _, _ in S] == list(range(q))
    _, a, b = S[0]; assert lab[a] == lab[b] == 0; pres = {a, b}
    for _, u, v in S[1:]: assert (u in pres) + (v in pres) == 1; pres |= {u, v}
def pad(T, x, y):
    lab = {x: 0, y: 0}; side = {x: 'L', y: 'R'}; used = {'L': {0}, 'R': {0}}; edges = [(x, y)]; t = 1; npad = 0
    order = []
    # BFS over the tree from the root edge
    seen = {x, y}; frontier = [x, y]
    while frontier:
        nf = []
        for v in frontier:
            for w in T[v]:
                if w not in seen: seen.add(w); order.append((v, w)); nf.append(w)
        frontier = nf
    for v, w in order:
        s = 'R' if side[v] == 'L' else 'L'
        while (t - lab[v]) in used[s]:
            # pad on the root vertex of the side opposite to s: the new leaf is on side s' != s
            r = y if s == 'R' else x          # pad leaf joins the root vertex on side s, so it lands on the other side
            p = ('pad', npad); npad += 1
            ps = 'R' if side[r] == 'L' else 'L'
            assert ps != s and t not in used[ps]
            lab[p] = t; side[p] = ps; used[ps].add(t); edges.append((r, p)); t += 1
        lab[w] = t - lab[v]; side[w] = s; used[s].add(lab[w]); edges.append((v, w)); t += 1
    verify(edges, lab, side)
    return npad
if __name__ != "__main__": N = 0
else: N = int(sys.argv[1])
for n in range(3, N + 1):
    worst = 0; tot = 0; cases = 0
    for T in nx.nonisomorphic_trees(n):
        for x, y in T.edges():
            for a, b in ((x, y), (y, x)):
                k = pad(T, a, b); worst = max(worst, k); tot += k; cases += 1
    print(f"n={n}: {cases} (tree, oriented root edge) cases, all padded and verified; padding leaves max {worst}, mean {tot/cases:.2f}")
