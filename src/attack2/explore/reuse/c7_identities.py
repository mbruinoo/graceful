# C7. Small identities and finite constructions from the three preprints, checked by direct computation.
#  (1) Dumas (3.1), p.4: the four-longest start gives distinct labels and lengths m, m-1, m-2, m-3   (m = 7..MMAX)
#  (2) Dumas switch, p.17: a + c = x + y  =>  rows (a; x, y) and (c; y, x) realise the same two lengths
#  (3) Liu Lemma 2.2(i), p.10: p + x + |x - p| = 2 max(p, x), so every leaf triple has even sum
#  (4) Liu §3.1 table, p.12: sibling pair y, P-y / path y, P-y, P-2y / one child P/2 -- new labels = new lengths (abs)
#  (5) Liu seven-edge word (6.2), p.20: U, x, V-y, V-y-x, U-x-y, U-x, y, V keeps |U-V| and adds the six labels as lengths
#  (6) Liu Lemma 2.5 (direct pairs), p.11, by its greedy proof, on a grid of small cases
#  (7) Liu Lemma 2.3 (reflected columns), p.10-11, by its cycle construction (2.2), on a grid of small cases
#  (8) Younso parity identity, p.53, on every graceful labelling with m <= MPAR and every set of pending leaves
# usage: python3 c7_identities.py MMAX MPAR
import sys, itertools
from collections import Counter
from common import all_graceful, adjacency
MMAX, MPAR = int(sys.argv[1]), int(sys.argv[2])
R = range(-12, 13)

# (1)
bad = 0
for m in range(7, MMAX + 1):
    for row, last in (((0, m, m - 1, 3, 1), 'ce'), ((0, m - 1, m, 2, m - 2), 'oe')):
        o, b, c, d, e = row                         # edges ob, oc, bd, and ce (first row) or oe (second row)
        E = [(o, b), (o, c), (b, d), (c, e) if last == 'ce' else (o, e)]
        ok = len(set(row)) == 5 and sorted(abs(p - q) for p, q in E) == [m - 3, m - 2, m - 1, m]
        bad += not ok
print(f'(1) Dumas (3.1), m = 7..{MMAX}: {"all correct" if bad == 0 else str(bad) + " FAIL"}')

# (2)
bad = sum(1 for a, x, y in itertools.product(R, R, R)
          if not (abs(a - x) == abs((x + y - a) - y) and abs(x - y) == abs(y - x)))
print(f'(2) Dumas switch on [-12,12]^3: {bad} failures')

# (3)
bad = sum(1 for p, x in itertools.product(range(0, 40), range(0, 40)) if p + x + abs(x - p) != 2 * max(p, x))
print(f'(3) Liu 2.2(i) on [0,40)^2: {bad} failures')

# (4)
bad = 0
for P, y in itertools.product(R, R):
    if P == 0 or y in (0, P) or 2 * y == P: continue
    bad += Counter([abs(y), abs(P - y)]) != Counter([abs(y - P), abs((P - y) - P)])        # siblings y, P-y at P
    lab = [y, P - y, P - 2 * y]
    # path from P with labels y, P-y, P-2y in that order:  lengths |P-y|, |y-(P-y)|, |(P-y)-(P-2y)|
    lengths = [abs(P - y), abs(y - (P - y)), abs((P - y) - (P - 2 * y))]
    bad += Counter(abs(v) for v in lab) != Counter(lengths)
for P in range(-24, 25, 2):
    if P: bad += abs(P // 2) != abs(P - P // 2)
print(f'(4) Liu §3.1 local moves on small P, y: {bad} failures')

# (5)
bad = cnt = 0
for U, V, x, y in itertools.product(range(1, 30), range(1, 30), range(1, 30), range(1, 30)):
    w = [U, x, V - y, V - y - x, U - x - y, U - x, y, V]
    if min(w) <= 0 or len(set(w)) < 8: continue
    cnt += 1
    L = Counter(abs(w[i] - w[i + 1]) for i in range(7))
    bad += L != Counter(w[1:7] + [abs(U - V)])
print(f'(5) Liu seven-edge word: {cnt} admissible (U,V,x,y) in [1,29]^4, {bad} failures')

# (6) direct pairs: J pairs at sites with labels in [2(b+2J)+1, N], forbidden set B of size b
def direct_pairs(sites, B):
    used = set(B); out = []
    for p in sites:
        for x in range(1, (p - 1) // 2 + 1):
            if x not in used and p - x not in used and x != p - x:
                used |= {x, p - x}; out.append((p, x, p - x)); break
        else:
            return None
    return out
bad = cnt = 0
for N in range(4, 23):
    for b in range(0, 3):
        for B in itertools.combinations(range(1, N + 1), b):
            for J in range(1, 4):
                lo = 2 * (b + 2 * J) + 1
                if lo > N: continue
                for sites in itertools.combinations_with_replacement(range(lo, N + 1), J):
                    cnt += 1
                    out = direct_pairs(sites, B)
                    if out is None: bad += 1; continue
                    labs = [v for _, x, y in out for v in (x, y)]
                    lens = [abs(v - p) for p, x, y in out for v in (x, y)]
                    ok = (sorted(labs) == sorted(lens) and len(set(labs)) == len(labs)
                          and not set(labs) & set(B) and max(labs) <= N)
                    bad += not ok
print(f'(6) Liu Lemma 2.5 direct pairs: {cnt} cases (N <= 22, |B| <= 2, J <= 3), {bad} failures')

# (7) reflected columns
def columns(Hs, ps, ks, K, B, d):
    t = len(ps); T = [0]
    for p in ps: T.append(T[-1] + p)
    starts = []
    for x in range(1, d):
        full = {x + T[i] for i in range(t + 1)} | {Hs - x - T[i] for i in range(t + 1)}
        if not full & set(B): starts.append(x)
    if len(starts) < K: return None
    triples = []                                     # (parent label, leaf label, difference)
    for bcol in range(1, K + 1):
        s = sum(1 for k in ks if k >= bcol)
        x = starts[bcol - 1]
        X = [x + T[i] for i in range(s + 1)]; Y = [Hs - X[i] for i in range(s + 1)]
        triples.append((Hs, X[0], Y[0]))
        for i in range(1, s + 1): triples.append((ps[i - 1], Y[i - 1], Y[i]))
        triples.append((Hs, Y[s], X[s]))
        for i in range(s, 0, -1): triples.append((ps[i - 1], X[i], X[i - 1]))
    return triples
bad = cnt = 0
for d in range(2, 8):
    for t in range(0, 3):
        for ps in itertools.product(range(d, d + 3), repeat=t):
            for ks in itertools.product(range(1, 4), repeat=t):
                if list(ks) != sorted(ks, reverse=True): continue
                for K in range(max(ks, default=0), d):
                    if K == 0: continue
                    for bsz in range(0, d - K):
                        for B in itertools.combinations(range(1, 3 * d), bsz):
                            Hmin = 2 * (d + sum(ps))
                            for Hs in (Hmin, Hmin + 1):
                                cnt += 1
                                tr = columns(Hs, list(ps), list(ks), K, B, d)
                                if tr is None: bad += 1; continue
                                labs = [x for _, x, _ in tr]; difs = [y for _, _, y in tr]
                                ok = (all(abs(x - p) == y for p, x, y in tr) and len(set(labs)) == len(labs)
                                      and sorted(labs) == sorted(difs) and not set(labs) & set(B)
                                      and min(labs) >= 1 and max(labs) <= Hs - 1)
                                req = Counter(p for p, _, _ in tr)
                                want = Counter({Hs: 2 * K}); [want.update({p: 2 * k}) for p, k in zip(ps, ks)]
                                ok = ok and (req == want if len(set(ps) | {Hs}) == len(ps) + 1 else True)
                                bad += not ok
print(f'(7) Liu Lemma 2.3 reflected columns: {cnt} cases (d <= 7, t <= 2, p_i <= d+2, k_i <= 3), {bad} failures')

# (8) Younso parity identity
bad = cnt = 0
for m in range(1, MPAR + 1):
    n = m + 1
    for E in all_graceful(m):
        adj = adjacency(E, n); deg = [len(a) for a in adj]
        leaves = [v for v in range(n) if deg[v] == 1]
        par = {}
        for v in leaves: par[v] = adj[v][0]
        for r in range(1, len(leaves) + 1):
            for Rs in itertools.combinations(leaves, r):
                Rset = set(Rs)
                if any(par[v] in Rset for v in Rs): continue     # parent must be placed
                cnt += 1
                SA = sum(par[v] for v in Rs); SP = sum(Rs); SD = sum(abs(v - par[v]) for v in Rs)
                rhs = sum((1 + deg[v]) * v for v in range(n) if v not in Rset)
                bad += (SA + SP + SD - rhs) % 2 != 0
print(f'(8) Younso parity identity: m <= {MPAR}, {cnt} (labelling, pending-leaf set) cases, {bad} failures')
