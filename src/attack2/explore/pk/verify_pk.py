# verify_pk.py -- the explicit P(k) of pk.py pushed through ../a4even/construct.py (core(J, P)) and checked
# (1) by ../a4even/treecheck.py (hypotheses of Lemma 22.1 + tree), and
# (2) by an independent tree-definition check written here from the README text of Lemma 22.1:
#     top coordinate u -> label m - u, bottom coordinate b -> label b; stem 0 - (m-u1) - b2 - (m-u3) - b4;
#     hub b4 gets its two core leaves and the dealt leaves b4 + delta + J t, t = 0..M-3.
#     Checked: labels 0..m once, lengths 1..m once, the tree is S(J,4,M) (centre 0 of degree J, legs of 4 edges,
#     each leg ends in a hub with exactly M leaf neighbours), connected, and every path leaving 0 has strictly
#     decreasing edge lengths.
# usage: python3 -B verify_pk.py KLO KHI KSTEP MLO MHI
import sys
sys.path.insert(0, '../a4even')
import construct, treecheck, pk

def mytree(J, core, M):
    m = J * (4 + M)
    edges = []
    for (c, b2, u3, b4, lv, d) in core:
        u1 = c
        path = [0, m - u1, b2, m - u3, b4]
        edges += list(zip(path, path[1:]))
        edges += [(b4, f) for f in lv]
        edges += [(b4, b4 + d + J * t) for t in range(M - 2)]
    return m, edges

def check_tree(J, M, m, edges):
    if len(edges) != m: return "edge count"
    lab = sorted(set(x for e in edges for x in e))
    if lab != list(range(m + 1)): return "labels"
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)): return "lengths"
    nb = {}
    for a, b in edges: nb.setdefault(a, []).append(b); nb.setdefault(b, []).append(a)
    if len(nb[0]) != J: return "centre degree"
    seen = {0}
    for v in nb[0]:
        prev, cur, last = 0, v, abs(v)
        seen.add(cur)
        for _ in range(3):
            nxt = [x for x in nb[cur] if x != prev]
            if len(nxt) != 1: return "leg"
            ln = abs(nxt[0] - cur)
            if ln >= last: return "decrease on leg"
            prev, cur, last = cur, nxt[0], ln
            seen.add(cur)
        lv = [x for x in nb[cur] if x != prev]
        if len(lv) != M: return "hub degree"
        for f in lv:
            if len(nb[f]) != 1: return "leaf"
            if abs(f - cur) >= last: return "decrease at leaf"
            seen.add(f)
    if len(seen) != m + 1: return "connected"
    return "ok"

if __name__ == "__main__":
    klo, khi, kst, Mlo, Mhi = map(int, sys.argv[1:6])
    n = 0; bad = []
    for k in [k for k in range(klo, khi + 1, kst) if pk.classes(k)]:
        J = 2 * k
        P = pk.pairs(k)
        if pk.check(k, P) != "ok": bad.append((k, "P")); continue
        core = construct.core(J, P)
        h = treecheck.hyp(J, core)
        if h != "ok": bad.append((k, "hyp " + h)); continue
        for M in range(Mlo, Mhi + 1):
            t1 = treecheck.tree(J, core, M)
            t2 = check_tree(J, M, *mytree(J, core, M))
            n += 1
            if t1 != "ok" or t2 != "ok": bad.append((k, M, t1, t2))
    print("k in range(%d,%d,%d), M = %d..%d: %d trees, failures: %s" % (klo, khi + 1, kst, Mlo, Mhi, n, bad[:10] if bad else "none"))
