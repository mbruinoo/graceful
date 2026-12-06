# check.py -- two independent checks for A = 4 core data.
#  hyp(J, core): the hypotheses T, B, S, K, P, O of Lemma 22.1 (README §22), for any number s of same-side leaves.
#  tree(J, core, M): build the labelled tree S(J,4,M) from the core (Lemma 22.1's recipe) and check the tree
#     definition directly: labels 0..m once, lengths 1..m once, shape S(J,4,M) (centre 0 of degree J, J paths of
#     4 edges, each hub with M leaves), and lengths strictly decreasing along every root-to-leaf path from label 0.
# core = list of (path=[c1,c2,c3,c4], leaves=[(same_side, coord), ...], delta).

def hyp(J, core, A=4):
    hub_top = (A % 2 == 1)
    top, bot, small, co, dl, slots = [], [], [], [], [], []
    for path, leaves, d in core:
        c = [0] + list(path)
        for k in range(1, A + 1):
            (top if k % 2 == 1 else bot).append(c[k]); co.append(c[k - 1] + c[k])
        for k in range(3, A + 1):
            if not c[k] > c[k - 2]: return "O(path)"
        h = c[A]
        for same, x in leaves:
            ontop = hub_top if same else (not hub_top)
            (top if ontop else bot).append(x)
            if same: small.append(abs(h - x))
            else:
                co.append(h + x)
                if not x > c[A - 1]: return "O(leaf)"
        dl.append(d); slots.append(h + d)
    T, B, s = len(top), len(bot), len(small)
    K = len(co)
    if sorted(top) != list(range(T)): return "T"
    if sorted(bot) != list(range(1, B + 1)): return "B"
    if sorted(small) != list(range(1, s + 1)): return "S"
    if sorted(co) != list(range(K)): return "K"
    if sorted(dl) != list(range(s + 1, s + J + 1)): return "P(delta)"
    lo = T if hub_top else B + 1
    if sorted(slots) != list(range(lo, lo + J)): return "P(slots)"
    return "ok"

def build_tree(J, core, M, A=4):
    """Labelled tree from Lemma 22.1: returns (m, edges as (parent_label, child_label)), root label 0."""
    q = len(core[0][1]); R = M - q
    m = J * (A + M)
    hub_top = (A % 2 == 1)
    lab = lambda x, ontop: m - x if ontop else x
    edges = []
    for path, leaves, d in core:
        prev = 0
        for k in range(1, A + 1):
            cur = lab(path[k - 1], k % 2 == 1); edges.append((prev, cur)); prev = cur
        h = path[-1]
        for same, x in leaves:
            ontop = hub_top if same else (not hub_top)
            edges.append((prev, lab(x, ontop)))
        for t in range(R):
            edges.append((prev, lab(h + d + J * t, hub_top)))
    return m, edges

def tree(J, core, M, A=4):
    m, edges = build_tree(J, core, M, A)
    if len(edges) != m: return "edge count"
    labels = [0] + [c for _, c in edges]
    if sorted(labels) != list(range(m + 1)): return "labels"
    lengths = [abs(p - c) for p, c in edges]
    if sorted(lengths) != list(range(1, m + 1)): return "lengths"
    ch = {}
    for p, c in edges: ch.setdefault(p, []).append(c)
    # shape: root 0 has J children; each is the start of a path of A edges whose last vertex has M leaf children
    if len(ch.get(0, [])) != J: return "shape(root)"
    for w1 in ch[0]:
        cur, prevlen = w1, abs(w1 - 0)
        for k in range(2, A + 1):
            kids = ch.get(cur, [])
            if len(kids) != 1: return "shape(path)"
            nxt = kids[0]; L = abs(nxt - cur)
            if not L < prevlen: return "decrease(path)"
            cur, prevlen = nxt, L
        kids = ch.get(cur, [])
        if len(kids) != M: return "shape(hub)"
        for f in kids:
            if ch.get(f): return "shape(leaf)"
            if not abs(f - cur) < prevlen: return "decrease(leaf)"
    return "ok"
