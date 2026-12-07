"""Referee AU: independent rebuild of the constructions in
src/attack2/explore/mixed23/REPORT.md, written from the statements only.

Usage: python3 check.py MMAX_M TMAX MMAX_B MMAX_SMALL
  MMAX_M     : Theorem M for every m <= MMAX_M, every split
  TMAX       : A1 for every m <= MMAX_M, 1 <= t <= TMAX
  MMAX_B     : Theorem B / ladder line for every m <= MMAX_B
  MMAX_SMALL : Lemma D over ALL realizable partitions, and the split scan,
               for m <= MMAX_SMALL; also my own CP search for h <= MMAX_SMALL
CP(h,s) solutions for large h come from the cited, refereed construction
src/attack2/explore/cpsum/cpsum.py (README section 15, 'the whole band');
every solution is re-checked here against the README definition of CP(h,s).
"""
import sys, itertools, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "explore", "cpsum"))
from cpsum import solve as cited_cp  # cited ingredient (Proved in README)

# ---------------------------------------------------------------- checker
def check_block(legs, m):
    """Definition (README s.15): legs hang from a centre labelled 0; labels used
    are exactly m+1..m+N, lengths exactly m+1..m+N, each once; lengths strictly
    decrease outward on every leg."""
    labels, lengths = [], []
    for leg in legs:
        prev, prevlen = 0, None
        for x in leg:
            L = abs(x - prev)
            if prevlen is not None and not L < prevlen:
                return False, ("not decreasing", leg)
            labels.append(x); lengths.append(L)
            prev, prevlen = x, L
    N = len(labels)
    want = list(range(m + 1, m + N + 1))
    if sorted(labels) != want: return False, "labels"
    if sorted(lengths) != want: return False, "lengths"
    return True, None

def shape(legs):
    return (sum(1 for l in legs if len(l) == 2), sum(1 for l in legs if len(l) == 3),
            sum(1 for l in legs if len(l) not in (2, 3)))

# ---------------------------------------------------------------- CP(h,s)
def is_cp(h, s, sig):
    n = 2 * h + 1 - s; c = n + 1
    if sorted(sig.keys()) != list(range(1, n + 1)): return False
    if sorted(sig.values()) != list(range(1, n + 1)): return False
    comb = set(range(c - s + 1, c + s, 2))
    target = set(range(c - h, c + h + 1)) - comb
    sums = [i + sig[i] for i in sig]
    return len(set(sums)) == n and set(sums) == target

def own_cp(h, s):
    """my own backtracking solver for CP(h,s)"""
    n = 2 * h + 1 - s; c = n + 1
    target = set(range(c - h, c + h + 1)) - set(range(c - s + 1, c + s, 2))
    sig = {}; used = set(); usedsum = set()
    def rec(i):
        if i > n: return True
        for v in range(1, n + 1):
            if v in used: continue
            t = i + v
            if t in target and t not in usedsum:
                sig[i] = v; used.add(v); usedsum.add(t)
                if rec(i + 1): return True
                del sig[i]; used.discard(v); usedsum.discard(t)
        return False
    return dict(sig) if rec(1) else None

CPCACHE = {}
def cp(h, s, own=False):
    key = (h, s, own)
    if key not in CPCACHE:
        sig = own_cp(h, s) if own else cited_cp(h, s)
        assert sig is not None and is_cp(h, s, sig), ("CP fails", h, s)
        CPCACHE[key] = sig
    return CPCACHE[key]

# ---------------------------------------------------------------- displacement sets
def comb(s):          # C_s = {s-1, s-3, ..., -(s-1)}
    return set(range(-(s - 1), s, 2))

def reversal(s):      # v -> s-1-v on [0, s-1]
    return [s - 1 - v for v in range(s)]

def chi_from_cp(h, s, own=False):   # chi(v) = n - sigma(v+1)
    n = 2 * h + 1 - s; sig = cp(h, s, own)
    return [n - sig[v + 1] for v in range(n)]

def disp(perm):
    return set(perm[v] - v for v in range(len(perm)))

# ---------------------------------------------------------------- Lemma D
def lemma_D(m, phi, psi):
    b, a = len(phi), len(psi)
    assert a + b == 2 * m + 1
    assert sorted(phi) == list(range(b)) and sorted(psi) == list(range(a))
    D3, D2 = disp(phi), disp(psi)
    assert len(D3) == b and len(D2) == a and D3 | D2 == set(range(-m, m + 1))
    legs = [(5*m+3+phi[v], 2*m+1+phi[v]-v, 3*m+2+phi[v]) for v in range(b)]
    legs += [(3*m+2+b+psi[v], 2*m+1+psi[v]-v) for v in range(a)]
    return legs

def theorem_M(m, a, b, own=False):
    assert a + b == 2 * m + 1
    if m == 0:
        return [(2, 1)] if a == 1 else [(3, 1, 2)]
    if b <= a:
        phi = reversal(b); psi = chi_from_cp(m, b, own)
        assert disp(phi) == comb(b) and disp(psi) == set(range(-m, m+1)) - comb(b)
    else:
        psi = reversal(a); phi = chi_from_cp(m, a, own)
        assert disp(psi) == comb(a) and disp(phi) == set(range(-m, m+1)) - comb(a)
    return lemma_D(m, phi, psi)

# ---------------------------------------------------------------- family O (README Thm 15.2)
def family_O(m, t):
    legs = []
    for i in range(1, m + 1): legs.append((6*m+3+5*t-i, m+t+i, 4*m+2+3*t-i))
    for i in range(1, m + t): legs.append((7*m+2+6*t-i, 2*m+2+2*t+i, 5*m+1+4*t-i))
    for j in range(1, t + 1): legs.append((5*m+4*t+1+j, 2*m+2*t+2-j, m+j))
    legs.append((7*m+6*t+2, 2*m+2*t+2, 5*m+4*t+1))
    legs.append((7*m+6*t+3, 2*m+t+1, 5*m+5*t+2))
    return legs

# ---------------------------------------------------------------- moves
def top_cut(legs, m):
    """Lemma T: the 3-leg at the top label H with H-x2 = x3 and x3 > |x3-x2|."""
    H = max(max(l) for l in legs)
    out, done = [], False
    for l in legs:
        if not done and len(l) == 3 and l[0] == H:
            x1, x2, x3 = l
            assert x1 - x2 == x3 and x3 > abs(x3 - x2), "Lemma T hypotheses fail"
            out.append((x3, x2)); done = True
        else:
            out.append(l)
    assert done
    return out

def top_lift(legs, S, pi):
    """Top lift on 2-legs S (indices) with bijection pi (dict index->index)."""
    H = max(max(l) for l in legs)
    news = sorted(legs[l][1] + legs[pi[l]][0] for l in S)
    assert news == list(range(H + 1, H + len(S) + 1))
    out = list(legs)
    for l in S:
        y, x2 = legs[l]; yp = legs[pi[l]][0]
        assert yp > abs(y - x2)
        out[l] = (x2 + yp, x2, y)
    return out

def bottom_extend(legs, mu):
    """a leg ending at label 2*mu gets new last vertex mu; offset mu -> mu-1"""
    assert mu >= 1
    hits = [i for i, l in enumerate(legs) if l[-1] == 2 * mu]
    assert len(hits) == 1, ("no unique leg ending at 2mu", mu, hits)
    i = hits[0]; l = legs[i]
    prevlen = abs(l[-1] - (l[-2] if len(l) > 1 else 0))
    assert prevlen >= mu + 1
    out = list(legs); out[i] = l + (mu,)
    return out, len(l)

# ---------------------------------------------------------------- Theorem B
def theorem_B(m, j, a, b, own=False):
    mu = m + j; a0, b0 = a + j, b - j
    assert a0 + b0 == 2 * mu + 1 and b0 >= 0 and a0 >= 0
    if b0 == 0:
        psi = chi_from_cp(mu, 0, own); phi = []
    elif b0 % 2 == 1 and b0 <= mu + 1:
        phi = reversal(b0); psi = chi_from_cp(mu, b0, own)
    elif b0 % 2 == 1:
        assert a0 <= mu - 1 and a0 % 2 == 0
        psi = reversal(a0); phi = chi_from_cp(mu, a0, own)
    else:
        raise ValueError("even b0 not covered")
    D2 = disp(psi)
    Oj = set(-(2*r+1) for r in range(j))
    if not Oj <= D2: return None
    legs = lemma_D(mu, phi, psi)
    off = mu
    for r in range(j):
        legs, oldlen = bottom_extend(legs, off)
        assert oldlen == 2, "extended a non-2-leg"
        off -= 1
    assert off == m
    return legs

def ladder(mu):   # topblock2 REPORT B2, k = 2mu+2 legs of length 2 at offset mu
    legs = [(3*mu+2+2*j, mu+j) for j in range(1, mu+2)]
    legs += [(3*mu+3+2*j, 2*mu+2+j) for j in range(1, mu+1)]
    legs.append((2*mu+2, 3*mu+3))
    return legs

def ladder_line(m, j):
    mu = m + j
    legs = ladder(mu); off = mu
    for r in range(j):
        i = mu - 2*r; assert i >= 1
        assert legs[i-1] == (3*mu+2+2*i, mu+i) and mu + i == 2*off
        legs, oldlen = bottom_extend(legs, off); assert oldlen == 2
        off -= 1
    return legs

# ---------------------------------------------------------------- splits
def splits(legs, m):
    """T (m < T < m+N) such that every non-centre edge has length > T iff
    exactly one end is > T (then everything above T can be shifted)."""
    N = sum(len(l) for l in legs); res = []
    for T in range(m + 1, m + N):
        ok = True
        for l in legs:
            for u, v in zip(l, l[1:]):
                if (abs(u - v) > T) != ((u > T) != (v > T)): ok = False; break
            if not ok: break
        if ok: res.append(T)
    return res

# ---------------------------------------------------------------- main
def main():
    MM, TM, MB, MS = (int(x) for x in sys.argv[1:5])
    fails = []
    # Lemma D over all realizable partitions, small m
    nD = 0
    for m in range(0, MS + 1):
        W = list(range(-m, m + 1))
        for b in range(0, 2*m + 2):
            a = 2*m + 1 - b
            dsets3 = {}
            for p in itertools.permutations(range(b)):
                d = frozenset(disp(list(p)))
                if len(d) == b and d <= set(W): dsets3.setdefault(d, list(p))
            dsets2 = {}
            for p in itertools.permutations(range(a)):
                d = frozenset(disp(list(p)))
                if len(d) == a and d <= set(W): dsets2.setdefault(d, list(p))
            for d3, p3 in dsets3.items():
                d2 = frozenset(set(W) - d3)
                if d2 in dsets2:
                    legs = lemma_D(m, p3, dsets2[d2]); nD += 1
                    ok, why = check_block(legs, m)
                    if not ok or shape(legs) != (a, b, 0): fails.append(("D", m, b, why))
    print(f"Lemma D, every realizable partition, m <= {MS}: {nD} blocks, fails so far {len(fails)}")
    # own CP solver vs cited, small h
    nown = 0
    for h in range(1, MS + 1):
        for s in range(0, h + 2):
            cp(h, s, own=True); nown += 1
    print(f"own CP(h,s) search solved all h <= {MS}, 0 <= s <= h+1: {nown}")
    # Theorem M
    nM = 0
    for m in range(0, MM + 1):
        for a in range(0, 2*m + 2):
            b = 2*m + 1 - a
            for own in ([False, True] if (m <= MS and m >= 1) else [False]):
                legs = theorem_M(m, a, b, own); nM += 1
                ok, why = check_block(legs, m)
                if not ok or shape(legs) != (a, b, 0): fails.append(("M", m, a, b, why))
    print(f"Theorem M, m <= {MM}, all splits (both CP sources for m <= {MS}): {nM}, fails {len(fails)}")
    # Family O and A1
    nO = nA = 0
    for m in range(0, MM + 1):
        for t in range(1, TM + 1):
            O = family_O(m, t); nO += 1
            ok, why = check_block(O, m)
            if not ok or shape(O) != (0, 2*m+1+2*t, 0): fails.append(("O", m, t, why)); continue
            A = top_cut(O, m); nA += 1
            ok, why = check_block(A, m)
            if not ok or shape(A) != (1, 2*m+2*t, 0): fails.append(("A1", m, t, why))
            if m <= 20 and t <= 20:   # lift undoes the cut
                idx = [i for i, l in enumerate(A) if len(l) == 2][0]
                B = top_lift(A, [idx], {idx: idx})
                if sorted(B) != sorted(O): fails.append(("lift", m, t))
    print(f"family O and A1 (top cut), m <= {MM}, 1 <= t <= {TM}: O {nO}, A1 {nA}, fails {len(fails)}")
    # Theorem B and ladder line
    nB = nL = nBnone = 0; covered = {}
    for m in range(0, MB + 1):
        for j in range(1, m + 2):
            k = 2*m + 1 + 2*j
            for a in range(0, k + 1):
                b = k - a
                claimed = (a >= j and b >= j + 1 and (a - j) % 2 == 0) or (a, b) == (2*m+1+j, j)
                if not claimed:
                    continue
                for own in ([False, True] if m + j <= MS else [False]):
                    legs = theorem_B(m, j, a, b, own)
                    if legs is None: fails.append(("B-none", m, j, a, b)); continue
                    nB += 1
                    ok, why = check_block(legs, m)
                    if not ok or shape(legs) != (a, b, 0): fails.append(("B", m, j, a, b, why))
                covered.setdefault((m, k), set()).add(a)
            legs = ladder(m + j); ok, _ = check_block(legs, m + j)
            if not ok: fails.append(("ladder", m + j))
            legs = ladder_line(m, j); nL += 1
            ok, why = check_block(legs, m)
            if not ok or shape(legs) != (2*m+2+j, j, 0): fails.append(("L", m, j, why))
    print(f"Theorem B, m <= {MB}, 1 <= j <= m+1, every claimed split: {nB}; ladder line {nL}; fails {len(fails)}")
    # fraction of splits covered for each odd k
    fr = []
    for (m, k), S in covered.items():
        fr.append((len(S) / (k + 1), m, k))
    fr.sort()
    print("smallest covered fraction of splits (fraction, m, k):", [(round(f, 3), m, k) for f, m, k in fr[:3]],
          " largest:", [(round(f, 3), m, k) for f, m, k in fr[-3:]])
    # does the construction give anything for a < j in the b0 <= mu+1 case? (statement exactness)
    extra = 0
    for m in range(0, min(MB, 30) + 1):
        for j in range(1, m + 2):
            k = 2*m + 1 + 2*j
            for a in range(0, k + 1):
                b = k - a; b0 = b - j
                if b0 >= 1 and b0 % 2 == 1 and a < j:
                    if b0 <= m + j + 1: extra += 1
    print("splits with b0 odd, b0 <= mu+1 and a < j (would be uncovered by the stated condition):", extra)
    # splits of Theorem M and A1 blocks
    withsplit = 0; nchk = 0
    for m in range(0, MS + 3):
        for a in range(0, 2*m + 2):
            legs = theorem_M(m, a, 2*m+1-a); nchk += 1
            if splits(legs, m): withsplit += 1; print("  split in M", m, a, splits(legs, m))
        for t in range(1, 8):
            legs = top_cut(family_O(m, t), m); nchk += 1
            if splits(legs, m): withsplit += 1; print("  split in A1", m, t, splits(legs, m))
    print(f"split scan (m <= {MS+2}): {nchk} blocks, {withsplit} with a split strictly inside")
    # examples quoted in the report
    ex = {
        "M m=2 (2,3)": ([(15,7,10),(14,5,9),(13,3,8),(12,6),(11,4)], 2),
        "A1 m=t=1": ([(13,3,8),(14,7,9),(11,5,2),(15,6,10),(12,4)], 1),
        "B m=2 j=1 (1,6)": ([(22,10,15),(21,7,14),(20,9,13),(19,4,12),(18,5,11),(17,8),(16,6,3)], 2),
    }
    for name, (legs, m) in ex.items():
        print("example", name, check_block(legs, m)[0], shape(legs))
    print("A1 m=t=1 as built:", sorted(top_cut(family_O(1, 1), 1)))
    # coin bound on the report's exception list and its neighbours
    def coin_ok(m, a, b):
        k = a + b; N = 2*a + 3*b
        return 2*m*(N - k) <= (k - 1)*(N - k) + a*b
    exc = {3: [(0,6),(1,5),(2,4),(5,1),(6,0)], 4: [(0,8),(1,7),(2,6),(7,1),(8,0)],
           5: [(0,10),(1,9),(2,8),(9,1),(10,0)], 6: [(0,12),(1,11),(2,10),(11,1),(12,0)]}
    for m, lst in exc.items():
        k = 2*m
        allowed = [(a, k-a) for a in range(k+1) if coin_ok(m, a, k-a)]
        print(f"coin, m={m}, a+b=2m: listed exceptions all forbidden: {all(not coin_ok(m,a,b) for a,b in lst)};"
              f" allowed pairs: {allowed}; below 2m allowed: "
              f"{[(a,kk-a) for kk in range(1,2*m) for a in range(kk+1) if coin_ok(m,a,kk-a)]}")
    for m in (1, 2):
        print(f"coin m={m}: allowed with a+b <= 2m:",
              [(a, kk-a) for kk in range(0, 2*m+1) for a in range(kk+1) if coin_ok(m, a, kk-a)])
    print("TOTAL FAILS:", len(fails)); print(fails[:10])

if __name__ == "__main__":
    main()
