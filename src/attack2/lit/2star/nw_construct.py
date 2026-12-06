"""Nowakowski--Whitehead (Discrete Math. 233 (2001) 183-191), Lemma 5 + Tables 2-9 + the small cases of Section 3,
re-typed from the paper, and tested against the definitions used in this notebook.

For n = 6s+1 (k = 3s legs) and n = 6s-3 (k = 3s-2 legs) the paper builds a set B of outer labels (1-based labels
1..n, centre r = 1), splits B into triples with sum n+3 (plus the special pair (4s-1, 2s) when n = 6s-3), and turns
each triple into legs in one of two ways (Lemma 5), giving 2^s (resp. 2^(s-1)) ordered graceful labellings (ogl).
Lemma 2 then gives labellings of the spider with one more leg and f(r) = 2.

For every labelling produced we check, straight from the definitions:
  graceful (labels 0..m once, lengths 1..m once), OGL (every vertex local max or min),
  GROWTH (longest edge first, each later edge meets the used vertices in exactly one vertex),
  and whether the centre sits at label 0 (so that the growth placement is a "deal", README section 13).

Usage: python3 nw_construct.py [smax] [maxorient]
  all 2^s orientations are tested while 2^s <= maxorient, otherwise maxorient random ones (default 4096).
"""
import itertools, random, sys


def rows_6s1(s):
    """Triples B_i (1-based) for n = 6s+1. Tables 2-5, small cases s = 1, 2, 5."""
    n = 6 * s + 1
    if s == 1:
        return [(2, 3, 5)]
    if s == 2:
        return [(2, 4, 10), (3, 6, 7)]
    if s == 5:
        return [(x, y, n + 2 - z) for (x, y, z) in [(3, 13, 15), (5, 12, 16), (4, 6, 9), (2, 10, 11), (7, 8, 14)]]
    k, r = divmod(s, 4)
    T = []
    def rng(lo, hi):
        return range(lo, hi + 1)
    if r == 0:   # Table 2
        T += [(3 + 2*i, 10*k - i, 14*k + 1 - i) for i in rng(0, 2*k - 1)]
        T += [(2, 5*k + 1, 19*k + 1)]
        if k >= 3: T += [(4 + 2*i, 6*k - i, 18*k - i) for i in rng(0, k - 3)]
        if k >= 2: T += [(2*k, 6*k + 1, 16*k + 3)]
        if k >= 2: T += [(2*k + 2 + 2*i, 5*k - i, 17*k + 2 - i) for i in rng(0, k - 2)]
        T += [(4*k, 6*k + 2, 14*k + 2)]
    elif r == 1:  # Table 3 (k >= 2)
        T += [(3 + 2*i, 10*k + 3 - i, 14*k + 4 - i) for i in rng(0, 2*k - 1)]
        T += [(2, 5*k + 3, 19*k + 5)]
        if k >= 3: T += [(4 + 2*i, 6*k + 2 - i, 18*k + 4 - i) for i in rng(0, k - 3)]
        T += [(2*k, 6*k + 4, 16*k + 6)]
        T += [(2*k + 2 + 2*i, 5*k + 2 - i, 17*k + 6 - i) for i in rng(0, k - 1)]
        T += [(4*k + 2, 6*k + 3, 14*k + 5)]
    elif r == 2:  # Table 4 (k >= 1)
        T += [(3 + 2*i, 10*k + 6 - i, 14*k + 7 - i) for i in rng(0, 2*k - 1)]
        T += [(2, 5*k + 3, 19*k + 11)]
        if k >= 2: T += [(4 + 2*i, 6*k + 3 - i, 18*k + 9 - i) for i in rng(0, k - 2)]
        T += [(2*k + 2, 6*k + 5, 16*k + 9)]
        T += [(2*k + 4 + 2*i, 5*k + 2 - i, 17*k + 10 - i) for i in rng(0, k - 1)]
        T += [(6*k + 4, 8*k + 5, 10*k + 7)]
    else:         # Table 5 (k >= 0)
        T += [(2 + 2*i, 10*k + 8 - i, 14*k + 12 - i) for i in rng(0, 2*k)]
        if k >= 1: T += [(3 + 2*i, 6*k + 5 - i, 18*k + 14 - i) for i in rng(0, k - 1)]
        T += [(2*k + 3, 4*k + 4, 18*k + 15)]
        if k >= 1: T += [(2*k + 5 + 2*i, 5*k + 4 - i, 17*k + 13 - i) for i in rng(0, k - 1)]
        T += [(5*k + 5, 7*k + 7, 12*k + 10)]
    return T


def rows_6sm3(s):
    """Triples for n = 6s-3 (s-1 triples; the pair (4s-1, 2s) is added separately). Tables 6-9, small s = 1, 3."""
    if s == 1:
        return []
    if s == 3:
        return [(2, 4, 12), (3, 7, 8)]
    k, r = divmod(s, 4)
    T = []
    def rng(lo, hi):
        return range(lo, hi + 1)
    if r == 0:   # Table 6
        T += [(3 + 2*i, 10*k - 1 - i, 14*k - 2 - i) for i in rng(0, 2*k - 2)]
        T += [(2, 5*k, 19*k - 2)]
        if k >= 3: T += [(4 + 2*i, 6*k - 1 - i, 18*k - 3 - i) for i in rng(0, k - 3)]
        if k >= 2: T += [(2*k, 6*k, 16*k)]
        if k >= 2: T += [(2*k + 2 + 2*i, 5*k - 1 - i, 17*k - 1 - i) for i in rng(0, k - 2)]
        T += [(4*k, 6*k + 1, 14*k - 1)]
    elif r == 1:  # Table 7
        T += [(3 + 2*i, 10*k + 2 - i, 14*k + 1 - i) for i in rng(0, 2*k - 2)]
        T += [(2, 5*k + 1, 19*k + 3)]
        if k >= 2: T += [(4 + 2*i, 6*k + 1 - i, 18*k + 1 - i) for i in rng(0, k - 2)]
        T += [(2*k + 2, 6*k + 2, 16*k + 2)]
        if k >= 2: T += [(2*k + 4 + 2*i, 5*k - i, 17*k + 2 - i) for i in rng(0, k - 2)]
        T += [(4*k + 1, 6*k + 3, 14*k + 2)]
    elif r == 2:  # Table 8
        T += [(3 + 2*i, 10*k + 4 - i, 14*k + 5 - i) for i in rng(0, 2*k - 1)]
        T += [(2, 5*k + 2, 19*k + 8)]
        if k >= 2: T += [(4 + 2*i, 6*k + 2 - i, 18*k + 6 - i) for i in rng(0, k - 2)]
        T += [(2*k + 2, 4*k + 2, 18*k + 8)]
        if k >= 2: T += [(2*k + 4 + 2*i, 5*k + 1 - i, 17*k + 7 - i) for i in rng(0, k - 2)]
        T += [(6*k + 4, 8*k + 3, 10*k + 5)]
    else:         # Table 9
        T += [(3 + 2*i, 10*k + 7 - i, 14*k + 8 - i) for i in rng(0, 2*k - 1)]
        T += [(2, 5*k + 2, 19*k + 14)]
        T += [(4 + 2*i, 6*k + 3 - i, 18*k + 11 - i) for i in rng(0, k - 1)]
        T += [(2*k + 4, 6*k + 4, 16*k + 10)]
        if k >= 2: T += [(2*k + 6 + 2*i, 5*k + 1 - i, 17*k + 11 - i) for i in rng(0, k - 2)]
        T += [(6*k + 5, 8*k + 5, 10*k + 8)]
    return T


def legs_from(n, triples, orient, extra=()):
    """Lemma 5: legs as (f(u), f(v)) in 1-based labels, centre f(r) = 1."""
    legs = list(extra)
    for (b1, b2, b3), o in zip(triples, orient):
        a = lambda b: n + 2 - b
        if o == 0:
            legs += [(a(b1), b2), (a(b2), b3), (a(b3), b1)]
        else:
            legs += [(a(b1), b3), (a(b2), b1), (a(b3), b2)]
    return legs


def check(centre, legs):
    """centre label and legs [(inner, outer), ...] in 0-based labels. Returns (graceful, OGL, growth, centre_at_0)."""
    m = 2 * len(legs)
    labs = [centre] + [x for l in legs for x in l]
    edges = [(centre, u) for u, v in legs] + [(u, v) for u, v in legs]
    lens = sorted(abs(a - b) for a, b in edges)
    graceful = sorted(labs) == list(range(m + 1)) and lens == list(range(1, m + 1))
    nb = {x: [] for x in labs}
    for a, b in edges:
        nb[a].append(b); nb[b].append(a)
    ogl = all(all(y > x for y in nb[x]) or all(y < x for y in nb[x]) for x in labs)
    es = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
    used = set(es[0]); growth = True
    for a, b in es[1:]:
        if (a in used) + (b in used) != 1:
            growth = False; break
        used |= {a, b}
    return graceful, ogl, growth, centre == 0


def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    maxo = int(sys.argv[2]) if len(sys.argv) > 2 else 4096
    rnd = random.Random(1)
    print("family   s   n   legs  orientations-tested  graceful  OGL  growth  centre0 | Lemma 2 (f(r)=2): graceful OGL growth centre0")
    bad = 0
    for fam in ("6s+1", "6s-3"):
        for s in range(1, smax + 1):
            if fam == "6s+1":
                n = 6*s + 1; T = rows_6s1(s); extra = ()
            else:
                n = 6*s - 3; T = rows_6sm3(s); extra = ((4*s - 1, 2*s),)
            if fam == "6s-3" and s == 2:     # no self-complementary bipartition; the paper lists two pairings
                cands = [[(7, 2), (4, 3), (8, 6), (9, 5)], [(4, 2), (8, 3), (7, 6), (9, 5)]]
            else:
                t = len(T)
                if 2**t <= maxo:
                    orients = list(itertools.product((0, 1), repeat=t))
                else:
                    seen = set()                      # maxo distinct random orientations
                    while len(seen) < maxo:
                        seen.add(tuple(rnd.randint(0, 1) for _ in range(t)))
                    orients = sorted(seen)
                cands = [legs_from(n, T, o, extra) for o in orients]
            stats = [0, 0, 0, 0]; stats2 = [0, 0, 0, 0]; distinct = set()
            for legs in cands:
                L0 = [(u - 1, v - 1) for u, v in legs]               # 0-based, centre 0
                r = check(0, L0)
                for j in range(4): stats[j] += r[j]
                distinct.add(frozenset(L0))
                # Lemma 2: g = f + 1, new leg u = n+2, v = 1 (1-based); 0-based: centre 1, new leg (n+1, 0)
                L2 = [(u, v) for u, v in legs] + [(n + 1, 0)]
                r2 = check(1, L2)
                for j in range(4): stats2[j] += r2[j]
            N = len(cands)
            ok = stats[:3] == [N, N, N] and len(distinct) == N
            bad += not ok
            print(f"{fam:6s} {s:3d} {n:4d} {(n-1)//2:5d} {N:10d}{'' if len(distinct)==N else ' (dup!)'}  {stats[0]:8d} {stats[1]:6d} {stats[2]:6d} {stats[3]:6d}"
                  f" | {stats2[0]:6d} {stats2[1]:6d} {stats2[2]:6d} {stats2[3]:6d}")
    print("rows failing (not all graceful+OGL+growth, or repeated labellings):", bad)


if __name__ == "__main__":
    main()
