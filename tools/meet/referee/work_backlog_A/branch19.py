"""branch19.py: Prop. 5, by placing the TREE (not degrees): node by node with the set of sums used. Then the three printed labellings."""
import re, os
par = {}; nid = 1; A = [0]; B = []
kids = {0: []}
def add(p, L):
    global nid
    v = nid; nid += 1; par[v] = p; L.append(v); return v
for _ in range(2):
    a = add(0, B); add(a, A); d = add(a, A)
    for _ in range(2):
        c = add(d, B); add(c, A); add(c, A)
n = nid; assert (n, len(A), len(B)) == (19, 13, 6)
# order: all B with r, d, d' first, then leaves
heavy = [v for v in range(n) if v not in A or v == 0 or sum(par.get(w) == v for w in par) > 0]; leaves = [v for v in range(n) if v not in heavy]
from functools import lru_cache
def D(t):
    pos = {0: t}; cnt = 0
    def leavesfit(used, sums):
        need = [pos[par[l]] for l in leaves]; free = [i for i in range(13) if not used >> i & 1]
        # each centre at place q needs 1 or 2 of the free places; sums must be the remaining ones: go through the missing sums from below
        cap = {}
        for q in need: cap[q] = cap.get(q, 0) + 1
        miss = [s for s in range(18) if not sums >> s & 1]
        def rec(i, fr):
            if i == len(miss): return 1
            r = 0
            for q in cap:
                if cap[q] and miss[i] - q in fr: cap[q] -= 1; r += rec(i + 1, fr - {miss[i] - q}); cap[q] += 1
            return r
        return rec(0, frozenset(free))
    def go(i, ua, ub, sums):
        nonlocal cnt
        if i == len(heavy): cnt += leavesfit(ua, sums); return
        v = heavy[i]
        for p in range(13 if v in A else 6):
            if (ua if v in A else ub) >> p & 1: continue
            s = p + pos[par[v]]
            if sums >> s & 1: continue
            pos[v] = p; go(i + 1, ua | (v in A) << p, ub | (v not in A) << p, sums | 1 << s); del pos[v]
    go(1, 1 << t, 0, 0); return cnt
heavy.sort(); sym = 2 * 2 * 2      # swap the halves, swap the two c at each d (leaves on a c are not named)
print("lines with r on place t, up to symmetry:", {t: D(t) / sym for t in range(13)})
bal = [t for t in range(13) if any(t + 2 * (p + q) == 30 and len({t, p, q}) == 3 for p in range(13) for q in range(13))]; print("balance allows", bal)
txt = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../notes/note_root_positions/note.md")).read()
import networkx as nx
T = nx.Graph([(v, par[v]) for v in par]); nx.set_node_attributes(T, {v: v == 0 for v in T}, "r")
for r, l in re.findall(r"\* r = (\d+): (.*?)(?: ∎.*)?\n", txt):
    E = [tuple(map(int, e)) for e in re.findall(r"(\d+)\D(\d+)", l)]; G = nx.Graph(E); nx.set_node_attributes(G, {v: v == int(r) for v in G}, "r")
    low = min(max(e) for e in E) - 1
    print("printed labelling r =", r, ": edges by label", [abs(a - b) for a, b in E] == list(range(1, 19)), "same rooted tree", nx.is_isomorphic(T, G, node_match=lambda x, y: x == y), "gap", all((a <= low) != (b <= low) for a, b in E), "class of r", low + 1)
