# Referee JJ: Lemma I, glue lemma, Proposition L3 (jumps2/REPORT.md), from the text alone.
import itertools, sys, random
from collections import Counter
from jj_lib import *

def all_jm(D):
    """set of sorted jump tuples over all permutations of [1,D] (brute force)."""
    S = set()
    for perm in itertools.permutations(range(1, D + 1)):
        S.add(tuple(sorted(perm[i] - (i + 1) for i in range(D))))
    return S

def nonnesting(Fam):
    return not any(l1 < l2 and r2 < r1 for (l1, r1) in Fam for (l2, r2) in Fam)

def lemmaI_perm(Fam, alpha):
    """Proof of Lemma I: sort, b_c=#{r<=c}, c_c=#{l<=c}, Lemma 21.11 permutation."""
    Fs = sorted(Fam)
    b = [sum(1 for (l, r) in Fs if r <= c) for c in range(alpha)]
    cc = [sum(1 for (l, r) in Fs if l <= c) for c in range(alpha)]
    return skew_perm_beta(b, cc, len(Fs))

def lemmaI_X(Fam, alpha):
    h = [sum(1 for (l, r) in Fam if l <= c < r) for c in range(alpha)]
    return sorted(h + [-(r - l) for (l, r) in Fam])

def families(alpha, k):
    ivs = [(l, r) for l in range(alpha) for r in range(l + 1, alpha + 1)]
    return itertools.combinations_with_replacement(ivs, k)

if __name__ == "__main__":
    BF = {D: all_jm(D) for D in range(1, 10)}
    print("brute-force jump-multiset sets built for D<=9:", {D: len(BF[D]) for D in BF})
    # Lemma I forward
    n_fam = n_nn = 0; realised_I = Counter()
    for alpha in range(1, 7):
        for k in range(0, 7):
            for Fam in families(alpha, k):
                n_fam += 1
                if not nonnesting(Fam): continue
                n_nn += 1
                X = lemmaI_X(Fam, alpha)
                assert jumps(lemmaI_perm(Fam, alpha)) == X, (Fam, alpha)
                if alpha + k <= 9:
                    assert tuple(X) in BF[alpha + k]
                    realised_I[tuple(X)] += 1
    print(f"Lemma I: {n_nn} non-nesting families (of {n_fam}) with alpha<=6, |F|<=6: Lemma 21.11 permutation has jumps exactly {{h_c}} u {{-(r-l)}}; those of size<=9 also in brute-force set")
    # sharpness: a nesting family can fail
    bad = 0
    for alpha in range(1, 5):
        for k in range(1, 5):
            for Fam in families(alpha, k):
                if not nonnesting(Fam) and alpha + k <= 9 and tuple(lemmaI_X(Fam, alpha)) not in BF[alpha + k]: bad += 1
    print(f"  (nesting families whose multiset is NOT a jump multiset, alpha,k<=4: {bad}; no small nesting family fails, so this range gives no sharpness information; none is claimed)")
    # Lemma I converse: all Lemma 21.11 shapes, alpha<=5, beta<=5
    n_sh = n_empty = 0; realised_S = set()
    for alpha in range(1, 6):
        for beta in range(0, 6):
            for b in itertools.combinations_with_replacement(range(beta + 1), alpha):
                for c in itertools.combinations_with_replacement(range(beta + 1), alpha):
                    if any(b[i] > c[i] for i in range(alpha)): continue
                    n_sh += 1
                    rows = [(sum(1 for v in c if v <= y), sum(1 for v in b if v <= y)) for y in range(beta)]
                    # rows as columns [#{c<=y}, #{b<=y})
                    for y, (l, r) in enumerate(rows):
                        assert r - l == sum(1 for i in range(alpha) if b[i] <= y < c[i])
                    X = sorted([c[i] - b[i] for i in range(alpha)] + [-(r - l) for (l, r) in rows])
                    assert jumps(skew_perm_beta(list(b), list(c), beta)) == X
                    assert nonnesting(rows)
                    if any(l == r for (l, r) in rows): n_empty += 1; continue
                    assert lemmaI_X(rows, alpha) == X
                    if alpha + beta <= 9 and 0 not in X: realised_S.add(tuple(X))
    print(f"Lemma I converse: {n_sh} Lemma 21.11 shapes, alpha,beta<=5: rows are non-nesting column intervals; {n_empty} shapes have an empty row (empty interval, outside Lemma I's 'nonempty' hypothesis; jump 0)")
    zfI = {X for X in realised_I if 0 not in X and len(X) <= 9}
    # compare zero-free sets for alpha<=5, |F|<=5 region only (realised_S has alpha,beta<=5)
    zfI5 = set()
    for alpha in range(1, 6):
        for k in range(0, 6):
            for Fam in families(alpha, k):
                if nonnesting(Fam):
                    X = lemmaI_X(Fam, alpha)
                    if 0 not in X and len(X) <= 9: zfI5.add(tuple(X))
    print(f"  zero-free multisets (size<=9, alpha,beta<=5) from shapes = from non-nesting families: {zfI5 == realised_S} ({len(realised_S)})")
    # Glue lemma: random pairs
    random.seed(7); ng = 0
    while ng < 3000:
        a1, a2 = random.randint(1, 6), random.randint(1, 6)
        def rnd(alpha):
            ivs = [(l, r) for l in range(alpha) for r in range(l + 1, alpha + 1)]
            for _ in range(100):
                Fam = [random.choice(ivs) for _ in range(random.randint(0, 6))]
                if nonnesting(Fam): return Fam
            return []
        F1, F2 = rnd(a1), rnd(a2)
        G = F1 + [(l + a1 - 1, r + a1 - 1) for (l, r) in F2]
        assert nonnesting(G)
        al = a1 + a2 - 1
        h1 = [sum(1 for (l, r) in F1 if l <= c < r) for c in range(a1)]
        h2 = [sum(1 for (l, r) in F2 if l <= c < r) for c in range(a2)]
        Y, Z = Counter(lemmaI_X(F1, a1)), Counter(lemmaI_X(F2, a2))
        pred = Y - Counter([h1[-1]]) + (Z - Counter([h2[0]])) + Counter([h1[-1] + h2[0]])
        # careful: Counter subtraction drops non-positive; use explicit lists
        Yl = lemmaI_X(F1, a1); Yl.remove(h1[-1]); Zl = lemmaI_X(F2, a2); Zl.remove(h2[0])
        pred = sorted(Yl + Zl + [h1[-1] + h2[0]])
        assert jumps(lemmaI_perm(G, al)) == pred
        ng += 1
    print(f"glue lemma: {ng} random glued pairs: union non-nesting, permutation jumps = (Y-a) u (Z-b) u (a+b)")
