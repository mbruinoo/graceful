# Theorem A and Lemma S, implemented exactly as written in REPORT.md, and checked.
#
# Lemma S (skew shapes).  Columns i = 1..alpha are row-intervals [b_i, c_i) with
#   0 <= b_1 <= ... <= b_alpha <= beta,  0 <= c_1 <= ... <= c_alpha <= beta,  b_i <= c_i.
# Put s_i = i + b_i, t_i = i + c_i (column events) and, for each row y in [0, beta),
#   x_y = y + 1 + #{i : b_i <= y},  l_y = y + 1 + #{i : c_i <= y}.
# Then rho(s_i) = t_i, rho(x_y) = l_y is a permutation of [1, alpha+beta] whose jumps are
#   {c_i - b_i} u {-w_y},  w_y = #{i : b_i <= y < c_i}.
#
# Theorem A.  If sum X = 0, every negative element of X is -1 or -2, and the positive
# elements contain 1, 2, ..., M (M = max X), then X is a jump multiset.  (By X -> -X, the
# same holds with the roles of the signs exchanged.)  Construction: Euler trail.
#
# Usage: python3 theoremA.py [Dmax_exhaustive] [n_random] [maxsize_random]
import sys, random
from collections import Counter, defaultdict


def lemma_S(b, c, beta):
    """permutation (dict) from Lemma S; returns rho as list rho[1..D]"""
    alpha = len(b)
    D = alpha + beta
    rho = [0] * (D + 1)
    for i in range(1, alpha + 1):
        s, t = i + b[i - 1], i + c[i - 1]
        rho[s] = t
    nb = 0; nc = 0
    sb = sorted(b); sc = sorted(c)
    for y in range(beta):
        while nb < alpha and sb[nb] <= y: nb += 1
        while nc < alpha and sc[nc] <= y: nc += 1
        rho[y + 1 + nb] = y + 1 + nc
    return rho


def jumps(rho):
    D = len(rho) - 1
    assert sorted(rho[1:]) == list(range(1, D + 1)), "not a permutation"
    return sorted(rho[x] - x for x in range(1, D + 1))


def euler_trail(edges, start, end):
    """Hierholzer on an undirected multigraph given as list of (u, v, label); returns list of
    vertices v_0 = start, ..., v_k = end using every edge once (assumes it exists)."""
    adj = defaultdict(list)
    used = [False] * len(edges)
    for k, (u, v, _) in enumerate(edges):
        adj[u].append((v, k)); adj[v].append((u, k))
    if start != end:  # add a virtual edge end-start, find a circuit, cut it there
        edges = edges + [(end, start, None)]
        used.append(False)
        k = len(edges) - 1
        adj[end].append((start, k)); adj[start].append((end, k))
    ptr = defaultdict(int)
    stack = [(start, None)]; circ = []
    while stack:
        v, ek = stack[-1]
        while ptr[v] < len(adj[v]) and used[adj[v][ptr[v]][1]]: ptr[v] += 1
        if ptr[v] == len(adj[v]):
            circ.append((v, ek)); stack.pop()
        else:
            w, k = adj[v][ptr[v]]; used[k] = True; stack.append((w, k))
    circ.reverse()  # list of (vertex, edge used to arrive)
    assert all(used), "graph not connected"
    verts = [v for v, _ in circ]
    eids = [e for _, e in circ[1:]]
    if start != end:
        vk = len(edges) - 1
        j = eids.index(vk)  # edge from verts[j] to verts[j+1] is the virtual one
        # circuit start..(virtual)..start ; rotate so the trail starts after the virtual edge
        vs = verts[:-1]
        es = eids
        # rotate: begin at verts[j+1] (= start), go around, end at verts[j] (= end)
        m = len(es)
        order_v = [vs[(j + 1 + t) % m] for t in range(m)]
        order_e = [es[(j + 1 + t) % m] for t in range(m - 1)]
        assert order_v[0] == start and order_v[-1] == end
        return order_v, order_e
    return verts, eids


def theorem_A(X):
    """X: list, sum 0, negatives in {-1,-2}, positives contain 1..M.  Returns rho."""
    cnt = Counter(X)
    z = cnt[0]
    P = sorted(v for v in X if v > 0)
    n1, n2 = cnt[-1], cnt[-2]
    assert all(v in (-1, -2) for v in X if v < 0)
    assert sum(X) == 0
    if not P:
        return list(range(z + 1))  # identity on z points (rho[0] unused)
    M = max(P)
    assert all(cnt[v] > 0 for v in range(1, M + 1)), "positives must contain 1..M"
    SP = sum(P)
    r = SP % 2
    # step 1: balanced splits
    edges = []          # (u, v, h)
    loops = defaultdict(list)
    for h in P:
        k = h // 2
        if h % 2: edges.append((k, k + 1, h))
        else: loops[k].append(len(edges)); edges.append((k, k, h))
    deg = Counter()
    for u, v, h in edges:
        deg[u] += 1; deg[v] += 1
    O = {v for v in deg if deg[v] % 2}
    T = {0, 1} if r else set()
    F = O ^ T
    # step 2: toggles inside each parity class
    for par in (0, 1):
        f = sorted(v for v in F if v % 2 == par)
        assert len(f) % 2 == 0
        for j in range(0, len(f), 2):
            u, v = f[j], f[j + 1]
            for k in range(u + 1, v, 2):   # convert one loop at k (value 2k) into edge (k-1, k+1)
                e = loops[k].pop()
                edges[e] = (k - 1, k + 1, 2 * k)
    # step 3: Euler trail 0 -> r
    verts, eids = euler_trail(edges, 0, r)
    heights = [edges[e][2] for e in eids]
    assert all(edges[e][2] == verts[t] + verts[t + 1] for t, e in enumerate(eids))
    alpha = len(heights)
    o = verts[1:alpha]           # overlaps o_1..o_{alpha-1}
    # step 4: reduce overlaps so that exactly n1 rows have width 1
    excess = (n1 - r) // 2
    assert (n1 - r) % 2 == 0 and excess >= 0
    for i in range(len(o)):
        d = min(o[i], excess); o[i] -= d; excess -= d
    assert excess == 0
    # step 5: Lemma S
    b = [0]
    for i in range(alpha - 1):
        b.append(b[-1] + heights[i] - o[i])
    c = [b[i] + heights[i] for i in range(alpha)]
    beta = c[-1]
    rho = lemma_S(b, c, beta)
    # append zeros as fixed points
    D = len(rho) - 1
    rho = rho + list(range(D + 1, D + 1 + z))
    return rho


def all_cases(Dmax):
    """every multiset with sum 0, negatives in {-1,-2}, positives containing 1..M, size <= Dmax"""
    out = []
    def comps(M, k):  # multisets of k values from [1,M] containing each value
        if k < M: return
        def rec(v, left, acc):
            if v > M:
                if left == 0: yield list(acc)
                return
            for e in range(1, left - (M - v) + 1):
                yield from rec(v + 1, left - e, acc + [v] * e)
        yield from rec(1, k, [])
    for D in range(1, Dmax + 1):
        for z in range(D):
            for M in range(1, D):
                for k in range(M, D - z):
                    for P in comps(M, k):
                        s = sum(P); rest = D - z - k
                        # n1 + n2 = rest, n1 + 2 n2 = s
                        n2 = s - rest; n1 = rest - n2
                        if n1 < 0 or n2 < 0: continue
                        out.append(P + [-1] * n1 + [-2] * n2 + [0] * z)
    return out


if __name__ == "__main__":
    Dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    nr = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    smax = int(sys.argv[3]) if len(sys.argv) > 3 else 400
    cases = all_cases(Dmax)
    ok = 0
    for X in cases:
        for Y in (X, [-x for x in X]):      # Theorem A and its mirror image
            if Y is X:
                rho = theorem_A(Y)
            else:  # mirror: realise -Y = X by Theorem A, invert
                r0 = theorem_A([-y for y in Y]); D = len(r0) - 1
                rho = [0] * (D + 1)
                for x in range(1, D + 1): rho[r0[x]] = x
            assert jumps(rho) == sorted(Y), (Y, rho)
            ok += 1
    print("exhaustive: %d multisets (and mirrors) with |X| <= %d: all %d constructions verified" % (len(cases), Dmax, ok))
    rnd = random.Random(1)
    ok = 0
    for _ in range(nr):
        M = rnd.randint(1, 30)
        P = list(range(1, M + 1)) + [rnd.randint(1, M) for _ in range(rnd.randint(0, smax // 4))]
        s = sum(P)
        n2 = rnd.randint(0, s // 2); n1 = s - 2 * n2
        X = P + [-1] * n1 + [-2] * n2 + [0] * rnd.randint(0, 5)
        rnd.shuffle(X)
        rho = theorem_A(X)
        assert jumps(rho) == sorted(X)
        ok += 1
    print("random: %d multisets (M <= 30, up to %d positives) verified" % (ok, smax // 4 + 30))
    # Lemma S on random column data
    ok = 0
    for _ in range(nr):
        alpha = rnd.randint(1, 30); beta = rnd.randint(0, 40)
        b = sorted(rnd.randint(0, beta) for _ in range(alpha))
        c = sorted(rnd.randint(0, beta) for _ in range(alpha))
        c = [max(ci, bi) for bi, ci in zip(b, c)]
        c = sorted(c)
        if any(ci < bi for bi, ci in zip(b, c)): continue
        rho = lemma_S(b, c, beta)
        w = [sum(1 for i in range(alpha) if b[i] <= y < c[i]) for y in range(beta)]
        assert jumps(rho) == sorted([ci - bi for bi, ci in zip(b, c)] + [-x for x in w])
        ok += 1
    print("Lemma S: %d random column data verified" % ok)
