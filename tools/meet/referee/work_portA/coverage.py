"""Own coverage computation for families2's claim. Open: L = 1 mod 3, a, b >= 1, |a-b| odd or >= 4.
Base thresholds from the WRITEUP text (not its code)."""
import sys
def is_open(a, b, L): return L % 3 == 1 and a >= 1 and b >= 1 and (abs(a - b) % 2 == 1 or abs(a - b) >= 4)
def two_port(a, b, L):
    def ge(a0, b0): return (a >= a0 and b >= b0) or (a >= b0 and b >= a0)
    if L == 1 or L % 15 in (7, 13): return 'R3'
    if L == 4 and ge(0, 0): return 'L4'
    if L == 19: return 'L19' if (ge(4, 1) or ge(3, 2) or {a, b} == {1, 2}) else None
    if L >= 10 and L % 12 in (1, 10): return 'F'
    if L >= 16 and L % 12 == 4 and ge(1, 0): return 'G'
    if L % 30 == 25 and ge(1, 0): return 'W'
    if L >= 16 and L % 15 == 1 and ge(1, 0): return 'Z'
    return None
def fam1(a, b, L):  # families1 R3, R4, F1 as stated in families1 WRITEUP
    if L == 1 or L % 15 in (7, 13): return True
    if L % 15 == 1 and L >= 16 and (a % 2 == 0 or b % 2 == 0): return True
    h = (L - 1) // 3; d = -(-h // 2)
    return L >= 4 and any(s >= d and s % 2 == d % 2 for s in (a, b))
AM = 30
for LM in (40, 200):
    tot = cov2 = covall = 0; miss = {}
    for L in range(1, LM + 1, 3):
        for a in range(1, AM + 1):
            for b in range(1, AM + 1):
                if not is_open(a, b, L): continue
                tot += 1; t = two_port(a, b, L) is not None; cov2 += t
                if t or fam1(a, b, L): covall += 1
                else: miss.setdefault(L, []).append((a, b))
    print('L <=', LM, 'open', tot, 'R3+two-port+fixed', cov2, 'with families1', covall, 'uncovered', tot - covall, 'at L', sorted(miss))
    for L, ab in miss.items():
        d = (L - 1) // 6; U = lambda t: t % 2 == 0 or t < d
        print('  L', L, 'uncovered == both in U(L):', sorted(ab) == sorted((a, b) for a in range(1, AM + 1) for b in range(1, AM + 1) if is_open(a, b, L) and U(a) and U(b)), 'first', min(ab, key=lambda p: (p[0] + p[1], p)))
# residue argument: which L = 1 mod 3 have no rule for (a,b) = (1,2)?  (every open pair has a >= 1 and b >= 1)
bad = [L for L in range(1, 3000, 3) if two_port(1, 2, L) is None]
print('L < 3000 with no two-port rule at (1,2):', bad[:6], '... all = 19 mod 60 and >= 79:', all(L % 60 == 19 and L >= 79 for L in bad), len(bad))
# correction about L = 1 mod 15, d odd: smallest open (odd,odd) triple missed by families1
for L in range(16, 200, 15):
    h = (L - 1) // 3; d = -(-h // 2)
    m = [(a, b) for a in range(1, 40) for b in range(a, 40) if is_open(a, b, L) and not fam1(a, b, L) and d % 2 == 1]
    if m: print('L = 1 mod 15 with d odd, first families1 miss: L =', L, 'd =', d, m[0]); break
