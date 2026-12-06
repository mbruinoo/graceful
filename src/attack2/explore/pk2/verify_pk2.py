# verify_pk2.py -- (1) exact P(k) check of pk2.pairs against resP.data; (2) pairs -> construct.core(2k, P) ->
# treecheck.hyp / treecheck.tree (../a4even) and an independent check written here from the definition:
# the labelled tree has labels 0..m once and edge lengths 1..m once (graceful), is S(J,4,M) with centre 0
# (centre of degree J; each component after deleting 0 is a 4-vertex path from the centre's neighbour to a hub,
# the hub carrying exactly M further leaves), and edge lengths strictly decrease along every path leaving 0.
# usage: python3 -B verify_pk2.py KLO KHI KSTEP M1 M2 ...
import sys
sys.path.insert(0, '../a4even')
import construct, treecheck, pk2

def edges_of(J, core, M):
    m = J * (4 + M); E = []
    for (c, b2, u3, b4, lv, d) in core:
        path = [0, m - c, b2, m - u3, b4]
        E += list(zip(path, path[1:])) + [(b4, f) for f in lv] + [(b4, b4 + d + J*t) for t in range(M - 2)]
    return m, E

def tree_ok(J, M, m, E):
    if len(E) != m: return "edge count"
    V = sorted(set(x for e in E for x in e))
    if V != list(range(m + 1)): return "labels"
    if sorted(abs(a - b) for a, b in E) != list(range(1, m + 1)): return "lengths"
    adj = {v: [] for v in V}
    for a, b in E: adj[a].append(b); adj[b].append(a)
    if len(adj[0]) != J: return "centre"
    seen = {0}
    for v in adj[0]:
        prev, cur, path = 0, v, [abs(v)]
        seen.add(v)
        for step in range(3):
            nx = [x for x in adj[cur] if x != prev]
            if len(nx) != 1: return "leg shape"
            path.append(abs(nx[0] - cur)); prev, cur = cur, nx[0]; seen.add(cur)
        lv = [x for x in adj[cur] if x != prev]
        if len(lv) != M or any(len(adj[f]) != 1 for f in lv): return "hub"
        seen.update(lv)
        if any(path[s] <= path[s+1] for s in range(3)) or any(abs(f - cur) >= path[3] for f in lv): return "decrease"
    return "ok" if len(seen) == m + 1 else "connected"

if __name__ == "__main__":
    klo, khi, kst = map(int, sys.argv[1:4]); Ms = list(map(int, sys.argv[4:]))
    n = 0; bad = []; ks = [k for k in range(klo, khi + 1, kst) if pk2.classes(k)]
    for k in ks:
        J = 2*k; P = pk2.pairs(k)
        if pk2.check(k, P) != "ok": bad.append((k, "P")); continue
        core = construct.core(J, P)
        h = treecheck.hyp(J, core)
        if h != "ok": bad.append((k, "hyp " + h)); continue
        for M in Ms:
            t1 = treecheck.tree(J, core, M); t2 = tree_ok(J, M, *edges_of(J, core, M)); n += 1
            if t1 != "ok" or t2 != "ok": bad.append((k, M, t1, t2))
    print("%d values of k in [%d, %d], M in %s: %d trees, failures: %s" % (len(ks), ks[0], ks[-1], Ms, n, bad[:10] if bad else "none"))
