"""Fresh-reader check of fixed_rules_B.md: Theorem B left-over sizes (all rules) and C (3).
Does not use Lemma 1: compatibility of two edges is read off the list of all graceful trees.
Run: python3 check.py   (one process, standard library)."""
from itertools import product, combinations

def graceful_trees(n):
    """All graceful trees on 0..n-1, each a list of pairs, lengths 1..n-1."""
    for starts in product(*[range(n - l) for l in range(1, n)]):
        par = list(range(n))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        es = []
        for l, a in enumerate(starts, 1):
            x, y = find(a), find(a + l)
            if x == y: break
            par[x] = y; es.append((a, a + l))
        else:
            yield es

def rules(m, s):
    """All injective phi: 0..m-1 -> 0..m+s-1 keeping lengths distinct in every graceful tree."""
    N = m + s
    pid = {p: k for k, p in enumerate(combinations(range(m), 2))}
    together = [0] * len(pid)
    for t in graceful_trees(m):
        mask = 0
        for e in t: mask |= 1 << pid[e]
        for e in t: together[pid[e]] |= mask & ~(1 << pid[e])
    out, phi = [], []
    def go(used):                      # used: new length -> bitmask of old pairs
        x = len(phi)
        if x == m:
            out.append(tuple(phi)); return
        for v in range(N):
            if v in phi: continue
            u = dict(used)
            for y in range(x):
                d, k = abs(v - phi[y]), pid[(y, x)]
                if u.get(d, 0) & together[k]: break
                u[d] = u.get(d, 0) | 1 << k
            else:
                phi.append(v); go(u); phi.pop()
    go({})
    return out, pid, together

def shift_or_mirror(f):
    return len({f[x] - x for x in range(len(f))}) == 1 or len({f[x] + x for x in range(len(f))}) == 1

def theorem_b():
    for s, m in [(0, 3), (0, 4), (0, 5), (1, 6), (1, 7), (2, 9)]:
        out, pid, tog = rules(m, s)
        bad = [f for f in out if not shift_or_mirror(f)]
        print(f"B s={s} m={m}: {len(out)} rules pass, {len(bad)} not shift/mirror, expected {2*(s+1)} pass")
        assert not bad and len(out) == 2 * (s + 1)
    # the witness pairs named in the text do lie together in a graceful tree
    for m, f, P, Q in [(9, (2,1,0,5,6,7,8,9,10), (2,3), (0,5))] + [(m, (1,0)+tuple(range(3,m+1)), (1,2), (0,3)) for m in (6,7)]:
        _, pid, tog = rules_cache[m]
        assert tog[pid[P]] >> pid[Q] & 1 and abs(f[P[0]]-f[P[1]]) == abs(f[Q[0]]-f[Q[1]])
    # the link description for m = 6..10: incompatible pairs of different lengths
    for m in range(6, 11):
        _, pid, tog = rules_cache.get(m) or rules_cache.setdefault(m, together_only(m))
        L = m - 1
        got = {frozenset((p, q)) for p, q in combinations(pid, 2)
               if p[1]-p[0] != q[1]-q[0] and not tog[pid[p]] >> pid[q] & 1}
        chain = [(1,L), (0,1), (1,L-1), (L-1,L), (0,L-1)]
        want = {frozenset(z) for z in zip(chain, chain[1:])}
        want |= {frozenset(((0,e),(e,L))) for e in range(2, L-1) if 2*e != L}
        assert got == want, (m, got ^ want)
    print("witness pairs and link graph (m = 6..10): as written")

def together_only(m):
    pid = {p: k for k, p in enumerate(combinations(range(m), 2))}
    tog = [0] * len(pid)
    for t in graceful_trees(m):
        mask = 0
        for e in t: mask |= 1 << pid[e]
        for e in t: tog[pid[e]] |= mask & ~(1 << pid[e])
    return None, pid, tog

rules_cache = {m: together_only(m) for m in (6, 7, 9)}

def theorem_c3():
    for N in range(2, 11):
        seen = 0
        for t in graceful_trees(N):
            for m in range(N // 2 + 1, N):          # s = N - m < m
                inner = [e for e in t if e[1] < m]  # T' sits on 0..m-1, v on 0
                if len(inner) != m - 1 or sorted(b - a for a, b in inner) != list(range(1, m)):
                    continue                        # a forest with m-1 edges on m nodes is a tree
                seen += 1
                assert all(a == 0 for a, b in t if b >= m), (N, m, t)
        print(f"C(3) N={N}: {seen} (tree, T') cases, every new edge at v")

theorem_b()
theorem_c3()
