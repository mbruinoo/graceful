# pk4.py -- explicit solutions of P(k) for every k = 2 (mod 4), k >= 38 except k = 42, 50
# (in particular every k = 10 (mod 12), k >= 46).  Data exactly as ../a4even/resP.data.
# Same interface as ../pk/pk.py and ../pk2/pk2.py: table(k) -> list of (name, hubs, c), every hub h in hubs
# gets leaf c - h; classes(k); pairs(k); check(k, P).
#
# Design ("three crossings", k = 2 mod 4, u = (k+2)/4, N = 3u, m = k/2):
#   lower half: every lower hub k+a -> leaf k-a (a in [1,k-2], a != k/2+3)          lengths 2a
#               hub 2k+1 (twice) -> leaves 1 and k/2-3                               lengths 2k, 3k/2+4
#               lower hub p = 3k/2+3 goes up to leaf 7k/2+1                          length 2k-2
#   upper half, mirrored (hub 3k+1-i, leaf 3k+1+j, length i+j), "i: d" means j = i+d:
#               top block [N+1, k-2]: +1  (forced: these are the largest odd sums)
#               R(u): hubs [1,N], leaves {0} u [2,N+1] - {m}, sums {1} u odd[5,2N-1] u {k+6}:
#               a fixed d on six stretches between windows at 0, v, 2v, ..., 5v, N, with the window
#               contents below (k = 8v-2 for u = 2v, k = 8v+2 for u = 2v+1).
import sys
sys.path.insert(0, '../a4even'); import resP

def rng(a, b, step=1): return list(range(a, b + 1, step))

# window pairs: ((a, e), (a2, e2)) = hub a*v+e -> leaf a2*v+e2 in R(u); a = 6 means N+e (N = 6v or 6v+3).
DES = {
    0: dict(w=2, d=[1, 3, 3, -1, -1, 1], pairs=[
        ((0, 1), (0, 0)), ((0, 2), (0, 3)), ((1, -2), (1, -1)), ((1, -1), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (1, 4)),
        ((1, 2), (1, 5)), ((2, -2), (2, 1)), ((2, -1), (4, 0)), ((2, 0), (2, 3)), ((2, 1), (0, 2)), ((2, 2), (2, 5)),
        ((3, -2), (5, 1)), ((3, -1), (1, 2)), ((3, 0), (3, 1)), ((3, 1), (5, 2)), ((3, 2), (1, 3)), ((4, -2), (4, -3)),
        ((4, -1), (4, -2)), ((4, 0), (4, 1)), ((4, 1), (2, 2)), ((4, 2), (6, 1)), ((5, -2), (5, -3)), ((5, -1), (5, -2)),
        ((5, 0), (5, -1)), ((5, 1), (5, 0)), ((5, 2), (5, 3)), ((6, -2), (6, -1)), ((6, -1), (6, 0)), ((6, 0), (2, 4))]),
    1: dict(w=3, d=[1, -1, -3, 1, 5, 3], pairs=[
        ((0, 1), (0, 0)), ((0, 2), (0, 3)), ((0, 3), (0, 4)), ((1, -3), (1, -2)), ((1, -2), (1, -1)), ((1, -1), (1, 0)),
        ((1, 0), (1, 1)), ((1, 1), (3, -2)), ((1, 2), (3, -1)), ((1, 3), (1, 2)), ((2, -3), (2, -4)), ((2, -2), (2, -3)),
        ((2, -1), (2, -2)), ((2, 0), (4, -1)), ((2, 1), (0, 2)), ((2, 2), (4, 5)), ((2, 3), (2, 0)), ((3, -3), (3, -6)),
        ((3, -2), (3, -5)), ((3, -1), (3, -4)), ((3, 0), (3, 1)), ((3, 1), (3, 2)), ((3, 2), (3, 3)), ((3, 3), (5, 6)),
        ((4, -3), (4, 0)), ((4, -2), (2, -1)), ((4, -1), (4, 2)), ((4, 0), (4, 3)), ((4, 1), (4, 4)), ((4, 2), (4, 6)),
        ((4, 3), (4, 8)), ((5, -3), (5, 2)), ((5, -2), (3, -3)), ((5, -1), (3, 0)), ((5, 0), (5, 3)), ((5, 1), (5, 4)),
        ((5, 2), (5, 5)), ((5, 3), (3, 4)), ((6, -3), (6, 0)), ((6, -2), (6, 1)), ((6, -1), (4, 7)), ((6, 0), (4, -2))]),
}

def params(k):
    u = (k + 2)//4; r = u % 2; v = (u - r)//2
    return u, r, v

def R_pairs(k):
    """mirrored pairs (i, j) for R(u)."""
    u, r, v = params(k); N = 3*u; D = DES[r]; w = D['w']
    pos = lambda a, e: (N if a == 6 else a*v) + e
    P = [(pos(*h), pos(*l)) for h, l in D['pairs']]
    for s in range(6):
        lo = (s*v + w + 1) if s else w + 1
        hi = (N - w - 1) if s == 5 else ((s+1)*v - w - 1)
        P += [(i, i + D['d'][s]) for i in rng(lo, hi)]
    return sorted(P)

def upper_mirror(k):
    """list of (name, [i...], d) in mirrored coordinates, consecutive i with equal d merged."""
    u, r, v = params(k); N = 3*u
    P = R_pairs(k) + [(i, i+1) for i in rng(N+1, k-2)]
    out = []
    for i, j in sorted(P):
        if out and out[-1][1][-1] == i-1 and out[-1][2] == j-i: out[-1][1].append(i)
        else: out.append(['U%d' % len(out), [i], j-i])
    return [tuple(b) for b in out]

def lower(k):
    p = 3*k//2 + 3
    return [
        ('L1', [h for h in rng(k+1, 2*k-2) if h != p], 2*k),   # leaf k-a, lengths 2a (even 2..2k-4 except k+6)
        ('L2', [2*k+1], 2*k+2),                                  # leaf 1, length 2k
        ('L3', [2*k+1], 5*k//2-2),                               # leaf k/2-3, length 3k/2+4
        ('L4', [p], 5*k+4),                                      # leaf 7k/2+1, length 2k-2
    ]

def classes(k):
    return k % 4 == 2 and ((k % 8 == 6 and k >= 38) or (k % 8 == 2 and k >= 58))

def table(k):
    if not classes(k): raise ValueError("no table for k = %d" % k)
    return lower(k) + [(n, [3*k+1-i for i in I], 6*k+2+d) for n, I, d in upper_mirror(k)]

def pairs(k):
    return sorted((h, c - h) for _, hs, c in table(k) for h in hs)

def check(k, P):
    """exact check of P against resP.data(k): hubs with multiplicity, leaves, lengths each exactly once."""
    hubs, need, leaves, Ls = resP.data(k)
    from collections import Counter
    if Counter(h for h, f in P) != Counter(need): return "hubs"
    if sorted(f for h, f in P) != sorted(leaves): return "leaves"
    if sorted(abs(h - f) for h, f in P) != sorted(Ls): return "lengths"
    return "ok"

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    ks = [k for k in range(lo, hi + 1) if classes(k)]
    bad = []
    for k in ks:
        try:
            if check(k, pairs(k)) != "ok": bad.append(k)
        except Exception as e: bad.append((k, repr(e)))
    for name, cond in (('k = 6 mod 8', lambda k: k % 8 == 6), ('k = 2 mod 8', lambda k: k % 8 == 2),
                       ('k = 10 mod 12', lambda k: k % 12 == 10)):
        v = [k for k in ks if cond(k)]
        if v: print("%-14s %d values of k in [%d, %d]" % (name, len(v), v[0], v[-1]))
    print("failures:", bad[:20] if bad else "none")
    # outside the classes: which k = 2 mod 4 in range fail with the same formulas
    out = []
    for k in range(max(lo, 6), min(hi, 200) + 1):
        if k % 4 == 2 and not classes(k):
            try: res = check(k, sorted((h, c - h) for _, hs, c in lower(k) + [(n, [3*k+1-i for i in I], 6*k+2+d) for n, I, d in upper_mirror(k)] for h in hs))
            except Exception as e: res = 'exc'
            out.append((k, res))
    print("k = 2 mod 4 below the bounds (formula applied anyway):", out)
