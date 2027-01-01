"""Referee A: build and verify every labelling made by each rule, for all small pairs."""
from trees import *

def glued(T, S):
    """edges of T v S on node names ('T',i), ('S',i), root named 0"""
    pt, ps = parents(T), parents(S)
    name = lambda w, i: 0 if i == 0 else (w, i)
    E = [(name('T', i), name('T', pt[i])) for i in range(1, len(pt))]
    E += [(name('S', i), name('S', ps[i])) for i in range(1, len(ps))]
    return E

def allT(maxm): return [t for n in range(1, maxm + 2) for t in rooted(n)]

def rule1(total):
    built = pairs = 0
    for T in allT(total):
        for S in allT(total - (size(T) - 1)):
            m, s = size(T) - 1, size(S) - 1
            ps = parents(S)
            alphas = [(a, alpha_k(ps, a)) for a in Z_list(S)]
            alphas = [(a, k) for a, k in alphas if k is not None]
            seen_nodes = set(); seen_diag = {}; cnt = 0
            for a, k in alphas:
                for b in Zk_list(T, k):
                    f = {0: 0}
                    for i in range(1, s + 1): f['S', i] = a[i] if a[i] <= k else a[i] + m
                    for i in range(1, m + 1): f['T', i] = b[i] + k
                    assert is_graceful(glued(T, S), f), (T, S, k, a, b)
                    key = tuple(sorted(f.items(), key=str)); seen_nodes.add(key)
                    diag = frozenset(frozenset((f[x], f[y])) for x, y in glued(T, S))
                    seen_diag.setdefault(diag, set()).add((k, a, b))
                    cnt += 1
            assert len(seen_nodes) == cnt, ("node labellings collide", T, S)
            # as pictures (copies not told apart): count distinct (diagram of S, diagram of T)
            pic = lambda p, x: frozenset(frozenset((x[i], x[p[i]])) for i in range(1, len(p)))
            inputs = {(k, pic(ps, a), pic(parents(T), b)) for a, k in alphas for b in Zk_list(T, k)}
            assert len(inputs) == len(seen_diag), ("pictures collide", T, S)
            # the inequality itself, against a direct count
            assert len(Z_list(glue(T, S))) >= cnt
            built += cnt; pairs += 1
    print(f"rule 1: all pairs with m+s <= {total} edges: {pairs} pairs, {built} labellings built and verified, no two alike (nodes and pictures)")

def root_leaves(par, f):
    inner = set(par[1:])
    return {f[i]: i for i in range(1, len(par)) if par[i] == 0 and i not in inner}

def exchange(W, f, q, S, g):
    """W labelled by f with root leaves on q..sq: replace them by S labelled q*g; return (edges, labels)"""
    pw, ps = parents(W), parents(S)
    s = len(ps) - 1
    lv = root_leaves(pw, f)
    gone = {lv[q * i] for i in range(1, s + 1)}
    nm = lambda i: 0 if i == 0 else ('W', i)
    E = [(nm(i), nm(pw[i])) for i in range(1, len(pw)) if i not in gone]
    F = {nm(i): f[i] for i in range(len(pw)) if i not in gone}
    for i in range(1, s + 1):
        F['S', i] = q * g[i]
        E.append((('S', i), 0 if ps[i] == 0 else ('S', ps[i])))
    return E, F

def rule2(maxw):
    built = 0
    for W in allT(maxw):
        pw = parents(W)
        for f in Z_list(W):
            lv = root_leaves(pw, f)
            for q in lv:
                s = 1
                while all(q * i in lv for i in range(1, s + 1)):
                    for S in rooted(s + 1):
                        for g in Z_list(S):
                            E, F = exchange(W, f, q, S, g)
                            assert is_graceful(E, F), (W, f, q, S, g)
                            built += 1
                    s += 1
    print(f"rule 2: all labellings of all rooted trees to {maxw} edges, every q, every S: {built} built and verified")

def add_leaves(T, f, labels):
    """T labelled f plus a leaf at the root on each of labels; returns tree as (parent list, labels)"""
    return parents(T) + [0] * len(labels), list(f) + list(labels)

def enough(maxm):
    built = 0
    for T in allT(maxm):
        for S in allT(maxm):
            m, s = size(T) - 1, size(S) - 1
            zt, zs = Z_list(T), Z_list(S)
            if not zt or not zs: continue
            lo = m * s - max(m, s)
            A, B = (T, S) if (s - 1) * m <= (m - 1) * s else (S, T)
            a, b = size(A) - 1, size(B) - 1
            base = max(0, min((s - 1) * m, (m - 1) * s))
            if m and s: assert base == max(0, lo), (m, s)
            q = a + 1
            f, g = Z_list(A)[0], Z_list(B)[0]
            for extra in (0, 1, 2, 5):
                top = b * q + a if b == 0 else b * q
                sc = {q * i for i in range(1, b + 1)}
                free = [v for v in range(a + 1, top + 1) if v not in sc]
                if m and s: assert len(free) == base, (m, s, len(free), base)
                free += list(range(max(top, a) + 1, max(top, a) + 1 + extra))
                pa, pb = parents(A), parents(B)
                E = [(0 if i == 0 else ('A', i), 0 if pa[i] == 0 else ('A', pa[i])) for i in range(1, a + 1)]
                E += [(('B', i), 0 if pb[i] == 0 else ('B', pb[i])) for i in range(1, b + 1)]
                F = {0: 0}
                for i in range(1, a + 1): F['A', i] = f[i]
                for i in range(1, b + 1): F['B', i] = q * g[i]
                for v in free: E.append((('L', v), 0)); F['L', v] = v
                assert is_graceful(E, F), (T, S, extra)
                assert len(free) == base + extra
                built += 1
    print(f"enough leaves: all T, S with at most {maxm} edges and Z >= 1, j = max(0, ms-max(m,s)) + 0,1,2,5: {built} built and verified")

def core_labellings(core, m, tries, rng):
    """labellings of core plus root leaves up to m edges: core first on random numbers, leaves take the rest"""
    p = parents(core); c = len(p) - 1
    found = []
    for _ in range(tries):
        pool = list(range(1, m + 1)); rng.shuffle(pool)
        f = [0] + [None] * c; used = set(); L = set(); steps = [0]
        def go(i):
            steps[0] += 1
            if steps[0] > 20000: return False
            if i > c: return True
            for v in pool:
                d = abs(v - f[p[i]])
                if v in used or d in L or d == 0: continue
                f[i] = v; used.add(v); L.add(d)
                # the numbers left over must be exactly the lengths left over (root leaves)
                if go(i + 1): return True
                used.discard(v); L.discard(d)
            return False
        def final():
            return set(range(1, m + 1)) - used == set(range(1, m + 1)) - L
        def go2(i):
            steps[0] += 1
            if steps[0] > 20000: return False
            if i > c: return final()
            for v in pool:
                d = abs(v - f[p[i]])
                if v in used or d in L or d == 0: continue
                f[i] = v; used.add(v); L.add(d)
                if go2(i + 1): return True
                used.discard(v); L.discard(d)
            return False
        if go2(1): found.append(tuple(f) + tuple(sorted(set(range(1, m + 1)) - used)))
    return found

def item4(maxs, bigm):
    import random
    rng = random.Random(1)
    built = cases = 0
    for c in range(0, 5):
        for core in rooted(c + 1):
            if any(x == () for x in core): continue      # root leaves come from the padding
            p = parents(core)
            for pad in range(0, bigm - c + 1):
                T = tuple(sorted(core + ((),) * pad)); m = c + pad
                e = c
                for s in range(1, maxs + 1):
                    Q = (m + s) // s
                    if not e * s < Q: continue
                    for f in core_labellings(core, m, 6, rng):
                        pw = p + [0] * (pad + s)
                        lab = list(f) + list(range(m + 1, m + s + 1))
                        inner = set(pw[1:])
                        lv = {lab[i]: i for i in range(1, len(pw)) if pw[i] == 0 and i not in inner}
                        assert len([x for x in range(1, m + s + 1) if x not in lv]) == e
                        good = [q for q in range(1, Q + 1) if all(q * i in lv for i in range(1, s + 1))]
                        assert Q - len(good) <= e * s and good, (T, s, f)
                        assert len(lv) - s == pad
                        for q in (good[0], good[-1]):
                            for S in rooted(s + 1):
                                ps = parents(S)
                                for g in Z_list(S):
                                    gone = {lv[q * i] for i in range(1, s + 1)}
                                    E = [(i, pw[i]) for i in range(1, len(pw)) if i not in gone]
                                    F = {i: lab[i] for i in range(len(pw)) if i not in gone}
                                    for i in range(1, s + 1):
                                        F['S', i] = q * g[i]; E.append((('S', i), 0 if ps[i] == 0 else ('S', ps[i])))
                                    assert is_graceful(E, F)
                                    built += 1
                        cases += 1
    print(f"item 4: s <= {maxs}, cores to 4 edges padded with root leaves to {bigm} edges: {cases} (T,s,labelling) meeting the condition, {built} built and verified")
    bad = [S for n in range(2, maxs + 2) for S in rooted(n) if not Z_list(S)]
    print("item 4: rooted S with Z(S)=0 and s <=", maxs, ":", len(bad), "e.g.", bad[:2])

def item3(maxm):
    n = 0
    for T in allT(maxm):
        if len(T) != 1: continue
        m = size(T) - 1
        R = T[0]
        pr = parents(R)
        for k in range(0, m):
            direct = len(Zk_list(T, k))
            r_on = sum(1 for f in labellings(pr, m - 1 - k, [v for v in range(m) if v != m - 1 - k],
                                             range(1, m)))
            assert direct == r_on, (T, k, direct, r_on)
        assert len(Zk_list(T, m)) == 0 or m == 0
        assert len(Zk_list(T, m - 1)) == len(Z_list(T))
        n += 1
    print(f"one limb: {n} rooted trees to {maxm} edges: Z_k = count with r on m-1-k; Z_(m-1) = Z")

def parity(maxm):
    fired = 0
    for T in allT(maxm):
        m = size(T) - 1
        if m == 0: continue
        p = parents(T)
        deg = [0] * len(p)
        for i in range(1, len(p)): deg[i] += 1; deg[p[i]] += 1
        q = deg[0]
        if all(d % 2 for d in deg[1:]):
            assert q % 2 == m % 2
            for k in range(1, m - q + 1, 2):
                if q % 2: assert not Zk_list(T, k), (T, k); fired += 1
    print(f"parity: rooted trees to {maxm} edges: {fired} (T,k) with the hypothesis, all Z_k = 0")
    m = 7
    zeros = [T for T in rooted(8) if len(T) <= m - 1 and not Zk_list(T, 1)]
    def hyp(T):
        p = parents(T); deg = [0] * len(p)
        for i in range(1, len(p)): deg[i] += 1; deg[p[i]] += 1
        return all(d % 2 for d in deg[1:]) and deg[0] % 2
    for n in (7, 8, 9):
        mm = n - 1
        z = [T for T in rooted(n) if len(T) <= mm - 1 and not Zk_list(T, 1)]
        print(f"  {n} nodes: Z_1 = 0 although k=1 fits: {len(z)} trees, parity explains {sum(1 for T in z if hyp(T))}")

def legs():
    for s in range(1, 13):
        lab = []; lo, hi = 0, s
        for i in range(s + 1):
            if i % 2 == 0: lab.append(lo); lo += 1
            else: lab.append(hi); hi -= 1
        p = [-1] + list(range(s))
        assert sorted(abs(lab[i] - lab[i - 1]) for i in range(1, s + 1)) == list(range(1, s + 1))
        assert alpha_k(p, tuple(lab)) == s // 2, s
    print("zigzag leg of s nodes, s <= 12: alpha, k = floor(s/2)")

def family_k1(maxm=12):
    for a in range(0, 5):
        for b in range(0, 5):
            # root: a leaves and h; h - g; g: b leaves
            S = tuple(sorted(((),) * a + ((tuple(sorted((((),) * b,))),)) ))
            p = parents(S)
            ks = {alpha_k(p, f) for f in Z_list(S)}
            assert 1 in ks, (a, b, ks)
    print("k=1 family (a leaves at root; h; g with b leaves), a,b <= 4: each has an alpha labelling with low {0,1}")

if __name__ == "__main__":
    import sys
    # each part is a separate command so that none runs long
    parts = {"small": lambda: (legs(), family_k1(), item3(8), parity(9), item4(4, 30), enough(4)),
             "rule1": lambda: rule1(9), "rule2": lambda: rule2(7)}
    parts[sys.argv[1]]()
