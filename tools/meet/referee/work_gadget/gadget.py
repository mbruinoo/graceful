#!/usr/bin/env python3
"""Section 4 of constant_B_30dec.md run alone, checked from the definition on gadget paths v-u1-m-u2-w."""
import itertools, random, sys
from collections import Counter

class G:
    def __init__(s, mods):
        s.mods = mods
        s.el = list(itertools.product(*[range(m) for m in mods])); s.k = len(s.el); s.zero = s.el[0]
    def add(s, a, b): return tuple((x+y) % m for x, y, m in zip(a, b, s.mods))
    def neg(s, a): return tuple(-x % m for x, m in zip(a, s.mods))
    def sub(s, a, b): return s.add(a, s.neg(b))
    def mul(s, n, a): return tuple(n*x % m for x, m in zip(a, s.mods))
    def tot(s, seq):
        r = s.zero
        for a in seq: r = s.add(r, a)
        return r
    def wsum(s, C): return s.tot(s.mul(n, a) for a, n in C.items())

def hall(g, d, rng):
    """permutations p1,p2 (dicts on G) with p2-p1=d, sum d = 0 (Hall's chain)."""
    assert g.tot(d.values()) == g.zero
    idx = g.el[:]; slack = idx[-1]
    cur = {i: g.zero for i in idx}
    a = {i: i for i in idx}            # b = a - cur
    for r in idx[:-1]:
        x = g.sub(d[r], cur[r])
        if x == g.zero: continue
        cur[slack] = g.sub(cur[slack], x); cur[r] = d[r]
        del a[r]; del a[slack]
        byb = {g.sub(a[i], cur[i]): i for i in a}
        freeA = [e for e in g.el if e not in set(a.values())]
        j = r; u = rng.choice(freeA)
        for step in range(10*g.k*g.k + 10):
            b = g.sub(u, cur[j])
            if b not in byb:
                a[j] = u; byb[b] = j; break
            i = byb[b]; old = a.pop(i)
            a[j] = u; byb[b] = j
            freeA = [e for e in g.el if e not in set(a.values())]
            u = [e for e in freeA if e != old][0]; j = i
        else: raise RuntimeError("chain did not stop")
        ua = [e for e in g.el if e not in set(a.values())]
        ub = [e for e in g.el if e not in byb]
        assert len(ua) == 1 and len(ub) == 1 and g.sub(ua[0], ub[0]) == cur[slack]
        a[slack] = ua[0]
    p2 = dict(a); p1 = {i: g.sub(a[i], d[i]) for i in idx}
    assert len(set(p1.values())) == g.k == len(set(p2.values()))
    return p1, p2

def two_coeff(g):  # the doubles and the square roots
    roots = {}
    for e in g.el: roots.setdefault(g.add(e, e), []).append(e)
    return roots

def instance(g, sums, rng, per_z=14):
    """random wanted counts for the free nodes, with Theta=0; per_z unused gadgets for every z."""
    k = g.k; q = 2*per_z*k                  # free nodes
    roots = two_coeff(g)
    def spread(total):
        C = Counter({e: total//k for e in g.el})
        for _ in range(total % k): C[rng.choice(g.el)] += 1
        for _ in range(rng.randrange(1, 20*k)):
            a, b = rng.choice(g.el), rng.choice(g.el)
            if C[a] > total//k - 8: C[a] -= 1; C[b] += 1
        return C
    # A must survive moves of 60, B of 20: pad the pool
    q_all = max(q, 200*k)
    per = (q_all + 2*k - 1)//(2*k); q_all = 2*per*k
    A = spread(q_all); B = spread(2*q_all)
    zsum = g.zero                            # sum of patterns: each z occurs 2*per times
    for z in g.el: zsum = g.add(zsum, g.mul(2*per, z))
    s = g.wsum(B)
    if s not in roots:                       # move one unit of B to make sum in 2G
        t = rng.choice(list(roots)); a = rng.choice(g.el); B[a] -= 1; B[g.add(a, g.sub(t, s))] += 1
        s = g.wsum(B)
    half = rng.choice(roots[s])              # sum yA -(+) sum z = half
    want = g.add(half, zsum) if not sums else g.sub(half, zsum)
    delta = g.sub(want, g.wsum(A)); a = rng.choice(g.el); A[a] -= 1; A[g.add(a, delta)] += 1
    assert g.wsum(A) == want
    return A, B, per

def run(g, sums, rng, control=None):
    A, B, per = instance(g, sums, rng)
    k = g.k
    pool = {z: per for z in g.el}
    used = []                                  # (z, labels v,u1,m,u2,w)
    def use(z, h, l1, l2):
        assert pool[z] > 0; pool[z] -= 1
        if not sums: m, y1, y2 = g.add(z, h), g.add(z, l1), g.add(z, l2)
        else:        m, y1, y2 = g.sub(z, h), g.sub(l1, z), g.sub(l2, z)
        used.append((z, (z, y1, m, y2, z)))
    O = [l for l in g.el if B[l] % 2]
    assert len(O) % 2 == 0
    rng.shuffle(O); D, D2 = O[:len(O)//2], O[len(O)//2:]
    if control == "badsplit" and O: D, D2 = O, []
    Fl = [e for e in g.el if e not in set(O)] + D + D + ([] if D2 else [])
    Fl = (Fl + g.el)[:k]; rng.shuffle(Fl)
    F = dict(zip(g.el, Fl))
    s0 = g.tot(g.sub(F[x], x) for x in g.el)
    roots = two_coeff(g)
    if s0 not in roots: return "s0 not a double"
    e = rng.choice(roots[s0]); g0 = rng.choice(g.el)
    d = {x: g.sub(F[x], x) for x in g.el}; d[g0] = g.sub(d[g0], s0)
    p1, p2 = hall(g, d, rng)
    roles = [Counter() for _ in range(4)]
    for x in g.el:
        h = g.sub(p1[x], p2[x]); l1, l2 = p1[x], x
        def vals(z):
            if not sums: return (g.add(z, l1), g.add(z, l2), z, g.add(z, h))
            return (g.sub(l1, z), g.sub(l2, z), z, g.sub(z, h))
        ok = [z for z in g.el if all(roles[i][v] < 9 for i, v in enumerate(vals(z)))]
        assert ok
        z = rng.choice(ok)
        for i, v in enumerate(vals(z)): roles[i][v] += 1
        use(z, h, l1, l2)
    use(rng.choice(g.el), e, F[g0], g.sub(F[g0], e))
    if control != "no_minus_e":
        l = rng.choice(g.el); use(rng.choice(g.el), g.neg(e), l, l)
    def remaining():
        Ar, Br = Counter(A), Counter(B)
        for z, (v, u1, m, u2, w) in used:
            for top, bot in ((u1, v), (u1, m), (u2, m), (u2, w)):
                Br[g.add(top, bot) if sums else g.sub(top, bot)] -= 1
            Ar[u1] -= 1; Ar[u2] -= 1; Ar[m] -= 1; Ar[z] += 1
        zs = g.zero
        for z in g.el: zs = g.add(zs, g.mul(2*pool[z], z))
        return Ar, Br, zs
    Ar, Br, zs = remaining()
    if any(Br[l] % 2 for l in g.el): return "odd length left"
    def tau(Ar, Br, zs):
        Bh = Counter({l: Br[l]//2 for l in g.el})
        x = g.add(g.wsum(Ar), zs) if sums else g.sub(g.wsum(Ar), zs)
        return g.sub(x, g.wsum(Bh))
    t = tau(Ar, Br, zs)
    if g.add(t, t) != g.zero: return "2tau != 0"
    if control != "no_last":
        l = rng.choice(g.el); use(rng.choice(g.el), t, l, g.sub(l, t))
    Ar, Br, zs = remaining()
    nI = 2*sum(pool.values())
    if any(Br[l] % 2 for l in g.el): return "odd length at end"
    if any(Ar[x] < 0 or Br[x] < 0 for x in g.el): return "negative count"
    if sum(Ar.values()) != nI or sum(Br.values()) != 2*nI: return "totals"
    if tau(Ar, Br, zs) != g.zero: return "tau != 0"
    if any(abs(A[x]-Ar[x]) > 60 or abs(B[x]-Br[x]) > 20 or per-pool[x] > 12 for x in g.el): return "bounds"
    return "ok:" + ("tau" if t != g.zero else "0") + (",s0" if s0 != g.zero else "") + (",odd" if O else "")

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    groups = [(2,), (2,2), (2,2,2), (2,)*5, (2,)*7, (2,4), (2,2,4), (4,4), (2,8), (3,), (6,), (8,), (9,), (16,), (3,3), (5,5), (4,8), (2,2,2,3)]
    if len(sys.argv) > 2: groups = [tuple(map(int, a.split("x"))) for a in sys.argv[2:]]
    trials = 200
    total = Counter()
    for mods in groups:
        g = G(mods)
        for sums in (False, True):
            for control in (None, "badsplit", "no_minus_e", "no_last"):
                n = trials if g.k <= 16 else (60 if g.k <= 36 else 15)
                res = Counter()
                for _ in range(n):
                    try: r = run(g, sums, rng, control)
                    except AssertionError as ex: r = "assert"
                    res[r] += 1
                bad = sum(v for r, v in res.items() if not r.startswith("ok"))
                flags = Counter()
                for r, v in res.items():
                    for f in r[3:].split(",") if r.startswith("ok") else []: flags[f] += v
                print("x".join(map(str, mods)), "sums" if sums else "diff", control or "PROOF", f"fail {bad}/{n}",
                      dict((r, v) for r, v in res.items() if not r.startswith("ok")) or "", f"tau!=0:{flags['tau']} s0!=0:{flags['s0']}" if control is None else "", flush=True)
                total[(control or "PROOF", "runs")] += n; total[(control or "PROOF", "fail")] += bad
    print(dict(total))
