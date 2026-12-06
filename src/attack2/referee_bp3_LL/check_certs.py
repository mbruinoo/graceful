# Referee LL: independent check of bp3/certs_dcc.jsonl.
# (i) core hypotheses (T),(B),(S),(K),(P),(O) of README Lemma 22.1, literally;
# (ii) independently: build S(J,3,M), M=2..60, labels as in Lemma 22.1, check from the tree definition.
# Also: hooked-top form of Lemma 22.22 and Theorem 20.8 Family 3/4 hubs and slots; bottom pairing = DCC.
import json, sys
from collections import defaultdict
A, q = 3, 2

def exactly(vals, lo, hi):
    return sorted(vals) == list(range(lo, hi + 1))

def hyps(J, core):
    err = []
    top, bot, same_len, co, deltas, hubdeal = [], [], [], [], [], []
    s = 0
    for (c, leaves, d) in core:
        if len(c) != A or len(leaves) != q: err.append("shape"); continue
        cc = [0] + list(c)
        for k in range(1, A + 1):
            (top if k % 2 == 1 else bot).append(cc[k])
            co.append(cc[k - 1] + cc[k])
        hub_top = (A % 2 == 1)
        for same, f in leaves:
            ftop = hub_top if same else (not hub_top)
            (top if ftop else bot).append(f)
            if same:
                s += 1; same_len.append(abs(cc[A] - f))
            else:
                co.append(cc[A] + f)
                if not f > cc[A - 1]: err.append(f"O-leaf {c} {f}")
        for k in range(3, A + 1):
            if not cc[k] > cc[k - 2]: err.append(f"O-path {c}")
        deltas.append(d); hubdeal.append(cc[A] + d)
    n = J * (A + q); T = len(top); B = n - T; K = n - s
    if len(bot) != B: err.append("count")
    if not exactly(top, 0, T - 1): err.append("T")
    if not exactly(bot, 1, B): err.append("B")
    if not exactly(same_len, 1, s): err.append("S")
    if not exactly(co, 0, K - 1): err.append("K")
    if not exactly(deltas, s + 1, s + J): err.append("P-delta")
    if not exactly(hubdeal, T, T + J - 1): err.append("P-cells")  # hub on top (A odd)
    return err, dict(T=T, B=B, s=s, K=K)

def tree_check(J, core, M):
    m = J * (A + M); R = M - q
    lab = lambda coord, top: m - coord if top else coord
    # vertices: ('c',), ('w',i,k), ('f',i,j); edges as label pairs with vertex ids
    vid = {}; edges = []
    vid[('c',)] = 0
    for i, (c, leaves, d) in enumerate(core):
        prev = ('c',)
        for k in range(1, A + 1):
            v = ('w', i, k); vid[v] = lab(c[k - 1], k % 2 == 1)
            edges.append((prev, v)); prev = v
        hub = prev
        for j, (same, f) in enumerate(leaves):
            v = ('f', i, j); vid[v] = lab(f, True if same else False)
            edges.append((hub, v))
        for t in range(R):
            v = ('f', i, q + t); vid[v] = lab(c[A - 1] + d + J * t, True)
            edges.append((hub, v))
    err = []
    labels = list(vid.values())
    if sorted(labels) != list(range(m + 1)): err.append("labels")
    if vid[('c',)] != 0: err.append("centre")
    L = [abs(vid[a] - vid[b]) for a, b in edges]
    if sorted(L) != list(range(1, m + 1)): err.append("lengths")
    # shape from the labelled edge list alone
    adj = defaultdict(set)
    for a, b in edges:
        x, y = vid[a], vid[b]; adj[x].add(y); adj[y].add(x)
    if len(edges) != m: err.append("edgecount")
    if len(adj[0]) != J: err.append("centredeg")
    seen = {0}; stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); stack.append(y)
    if len(seen) != m + 1: err.append("disconnected")
    for x in adj[0]:  # walk each stem
        p, cur = 0, x
        for k in range(1, A):
            if len(adj[cur]) != 2: err.append("stemdeg"); break
            nxt = [y for y in adj[cur] if y != p][0]; p, cur = cur, nxt
        if len(adj[cur]) != M + 1: err.append("hubdeg")
        for y in adj[cur]:
            if y != p and len(adj[y]) != 1: err.append("leafdeg")
    # growth placement: longest first, each new edge one new vertex
    E = sorted(((abs(vid[a] - vid[b]), vid[a], vid[b]) for a, b in edges), reverse=True)
    built = {E[0][1], E[0][2]}
    for l, x, y in E[1:]:
        if (x in built) == (y in built): err.append(f"growth at length {l}"); break
        built |= {x, y}
    return err

def family_top(J):
    """H' and e of Theorem 20.8, Family 3 (J=4s+3) or 4 (J=4r+2)."""
    e = {}
    if J % 4 == 3:
        k = (J - 1) // 2
        for h in range(k + 1, 2 * k + 2): e[h] = 4 * k + 3 - h
        for h in range(2 * k + 2, 3 * k + 2): e[h] = 6 * k + 4 - h
    elif J % 4 == 2:
        k = J // 2; r = (k - 1) // 2
        e[k - 1] = 2 * k + 2
        for j, h in enumerate(range(k + 1, k + r)): e[h] = 3 * k + 1 - j
        for j, h in enumerate(range(k + r, 2 * k - 1)): e[h] = 2 * k + r + 2 - j
        e[2 * k] = 2 * k + 1
        for j, h in enumerate(range(2 * k + 1, 2 * k + r)): e[h] = 4 * k - j
        e[2 * k + r] = 2 * k + r + 3
        for j, h in enumerate(range(2 * k + r + 1, 3 * k + 1)): e[h] = 4 * k + 1 - r - j
    else:
        return None
    return e

def own_dcc(J):
    """DCC pairing from the REPORT formulas; leftover cells form the end pair."""
    cells = set([1, 2] + list(range(6, 2 * J - 1)) + [2 * J])
    prs = [(1, 2), (6, 8)]
    m = 1
    while True:
        new = [(6*m+3, 6*m+4), (6*m+1, 6*m+6), (6*m+5, 6*m+8)]
        ok = [p for p in new if p[0] in cells and p[1] in cells]
        if not ok: break
        prs += ok; m += 1
    used = [x for p in prs for x in p]
    assert len(used) == len(set(used))
    left = sorted(cells - set(used))
    return prs, left

def hook_and_bottom(J, core):
    info = {}
    c1 = sorted(st[0][0] for st in core)
    info['c1'] = c1 == list(range(J))
    t = {}; bottom = {}; e = {}
    for (c, leaves, d) in core:
        hp = c[2] - (J - 1)
        t[hp] = sum(1 for same, f in leaves if same)
        bottom[hp] = sorted([c[1]] + [f for same, f in leaves if not same])
        e[hp] = d - J + hp
    info['s'] = sum(t.values()) == J
    info['tcounts'] = (t.get(J) == 0 and t.get(J + 1) == 2 and
                       all(v == 1 for h, v in t.items() if h not in (J, J + 1)))
    fam = family_top(J)
    info['family_e'] = fam == e
    # bottom parts vs B0 / DCC
    parts = sorted(tuple(v) for v in bottom.values())
    prs, left = own_dcc(J)
    expect = [tuple(p) for p in prs] + [(3, 4, 5), (2 * J - 1,)]
    if len(left) == 2: expect.append(tuple(left))
    info['dcc'] = (len(left) in (0, 2)) and sorted(expect) == parts
    info['endpair'] = left
    # pinned b - w values
    w = {hp: J - 1 - c[0] for (c, l, d) in core for hp in [c[2] - (J - 1)]}
    bw = sorted(c[1] - (J - 1 - c[0]) for (c, l, d) in core)
    info['pin'] = bw == list(range(1, J)) + [J + 1]
    return info

if __name__ == "__main__":
    path = sys.argv[1]; Mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    passed = []
    for line in open(path):
        rec = json.loads(line); J = rec['J']; core = rec['core']
        assert rec['A'] == A and rec['q'] == q and len(core) == J
        e1, par = hyps(J, core)
        e2 = {}
        for M in range(2, Mmax + 1):
            er = tree_check(J, core, M)
            if er: e2[M] = er
        hk = hook_and_bottom(J, core)
        ok = not e1 and not e2
        if ok: passed.append(J)
        print(J, par, "hyps:", e1 or "ok", "tree:", e2 or f"ok M=2..{Mmax}", "hook:", hk, flush=True)
    print("PASS", len(passed), passed)
