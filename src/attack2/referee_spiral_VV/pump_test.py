"""Referee VV: test of the Pumping Lemma (REPORT.md §4) with the iteration rule made precise.

For small spiders S(L, T) we enumerate every deal whose long leg is the zigzag of its
labels with no core hole (T given by its labels; long leg = zigzag of the rest), then every
gap set G (gap g = slot between labels g and g+1, 0 <= g <= m) of size <= GMAX satisfying
(B), (C), (D) as stated in the report.  We insert, re-zigzag, verify the new deal from the
definition, then iterate ITER times with the next gap set
    G' = { phi(g) + side : g in G, g != meeting gap }  U  { new meeting gap if g* in G },
for side = 0 (gap just below the new label) and side = 1 (just above).
Everything is checked from scratch at each step (validity and hypotheses (B)-(D)).
Usage: python3 pump_test.py [LMAX] [GMAX] [ITER]
"""
import sys
from itertools import combinations, permutations


def verify(legs, m):
    labels = [0]; lengths = []
    for leg in legs:
        prev, pl = 0, None
        for y in leg:
            d = abs(y - prev)
            if pl is not None and not d < pl:
                return False
            pl = d; lengths.append(d); labels.append(y); prev = y
    return sorted(labels) == list(range(m + 1)) and sorted(lengths) == list(range(1, m + 1))


def zigzag(X):
    X = sorted(X); out = []; i, j = 0, len(X) - 1
    while i <= j:
        out.append(X[i]); i += 1
        if i <= j:
            out.append(X[j]); j -= 1
    return out


def structure(m, Tlegs):
    """returns (X, Lo, Hi, gstar, facing dict) or None if the long leg is not a no-core zigzag deal"""
    holes = sorted(y for leg in Tlegs for y in leg)
    X = [y for y in range(m + 1) if y not in set(holes)]
    N = len(X) - 1
    if N < 1:
        return None
    nlo = (N + 2) // 2
    Lo, Hi = X[:nlo], X[nlo:]
    if any(max(Lo) < h < min(Hi) for h in holes):
        return None
    if not verify([zigzag(X)[1:]] + Tlegs, m):
        return None
    hiDesc = sorted(Hi, reverse=True)
    f = {}
    for h in holes:
        if h < max(Lo):
            f[h] = hiDesc[sum(1 for x in Lo if x < h) - 1]
        else:
            f[h] = X[sum(1 for x in Hi if x > h)]
    return X, Lo, Hi, max(Lo), f


def hyps(m, Tlegs, G, st):
    X, Lo, Hi, gs, f = st
    c = lambda lo, hi: sum(1 for g in G if lo <= g < hi)   # gaps in [lo, hi)
    if sum(1 for g in G if g < gs) != sum(1 for g in G if g > gs):
        return False
    for h, fh in f.items():
        if h < gs:      # low hole
            if c(0, h) != c(fh, m + 1):
                return False
        else:
            if c(h, m + 1) != c(0, fh):
                return False
    shadow_to_hole = {abs(fh - h): h for h, fh in f.items()}
    for leg in Tlegs:
        prev, pc = 0, None
        for y in leg:
            h = shadow_to_hole[abs(y - prev)]
            ce = c(min(prev, y), max(prev, y))
            if ce != c(min(h, f[h]), max(h, f[h])):
                return False
            if pc is not None and ce > pc:
                return False
            pc = ce; prev = y
    return True


def insert(m, Tlegs, G):
    phi = lambda x: x + sum(1 for g in G if g < x)
    return m + len(G), [[phi(y) for y in leg] for leg in Tlegs], phi


def deals(L, T):
    """all deals of S(L,T) with no-core zigzag long leg, T-legs given by labels"""
    m = L + sum(T)
    out = []
    def rec(i, legs, used):
        if i == len(T):
            st = structure(m, legs)
            if st:
                out.append(([list(l) for l in legs], st))
            return
        def leg(prev, pl, k, cur):
            if k == 0:
                yield list(cur); return
            for y in range(1, m + 1):
                d = abs(y - prev)
                if y in used or (pl is not None and d >= pl):
                    continue
                used.add(y); cur.append(y)
                yield from leg(y, d, k - 1, cur)
                used.discard(y); cur.pop()
        for l in leg(0, None, T[i], []):
            rec(i + 1, legs + [l], used | set(l))
    rec(0, [], set())
    return m, out


def main():
    LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    GMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    ITER = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    stats = dict(configs=0, certs=0, step_fail=0, iter_fail=[0, 0], iter_ok=[0, 0])
    for T in [(1,), (2,), (1, 1), (2, 1), (2, 2), (3, 1), (2, 1, 1), (3, 2)]:
        for L in range(2, LMAX + 1):
            if L < max(T):
                continue
            m, ds = deals(L, T)
            for Tlegs, st in ds:
                stats['configs'] += 1
                for r in range(1, GMAX + 1):
                    for G in combinations(range(m + 1), r):
                        if not hyps(m, Tlegs, G, st):
                            continue
                        stats['certs'] += 1
                        m1, T1, phi = insert(m, Tlegs, G)
                        st1 = structure(m1, T1)
                        if st1 is None:
                            stats['step_fail'] += 1
                            print("ONE-STEP FAIL", T, L, Tlegs, G); continue
                        for side in (0, 1):
                            mm, TT, GG, stt, ok = m, Tlegs, G, st, True
                            for it in range(ITER):
                                gs = stt[3]
                                m2, T2, ph = insert(mm, TT, GG)
                                st2 = structure(m2, T2)
                                if st2 is None:
                                    ok = False; break
                                G2 = sorted({ph(g) + side for g in GG if g != gs} |
                                            ({st2[3]} if gs in GG else set()))
                                mm, TT, GG, stt = m2, T2, tuple(G2), st2
                                if it < ITER - 1 and not hyps(mm, TT, GG, stt):
                                    ok = False; break
                            stats['iter_ok' if ok else 'iter_fail'][side] += 1
                            if not ok and stats['iter_fail'][side] <= 3:
                                print("ITER FAIL side", side, T, L, Tlegs, G)
    print(stats)


if __name__ == '__main__':
    main()
