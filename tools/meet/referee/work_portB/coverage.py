"""Item 1: coverage arithmetic from the stated scopes only (not from anyone's code).
open: L = 1 mod 3, a, b >= 1, |a-b| odd or >= 4 (T6c-e and caterpillars handle the rest)."""
def is_open(a, b, L): return L % 3 == 1 and a >= 1 and b >= 1 and (abs(a - b) % 2 == 1 or abs(a - b) >= 4)
def fam1(a, b, L):
    h = (L - 1) // 3; d = (h + 1) // 2
    R3 = L == 1 or L % 15 in (7, 13)
    R4 = L % 15 == 1 and L >= 16 and (a % 2 == 0 or b % 2 == 0)
    F1 = L >= 4 and any(t >= d and (t - d) % 2 == 0 for t in (a, b))
    return R3 or R4 or F1
def fam2(a, b, L):
    if L % 12 in (1, 10) and L >= 10: return True                    # F, base (0,0)
    if L % 12 == 4 and L >= 16: return True                          # G, base (1,0) with swap
    if L % 30 == 25: return True                                     # W
    if L % 15 == 1 and L >= 16: return True                          # Z
    if L == 4: return True
    if L == 19:
        return any((a >= a0 and b >= b0) or (b >= a0 and a >= b0) for a0, b0 in ((4, 1), (3, 2))) or {a, b} == {1, 2}
    return False
AM = 60
unc = {}
for L in range(1, 3001, 3):
    for a in range(1, AM + 1):
        for b in range(1, AM + 1):
            if is_open(a, b, L) and not (fam1(a, b, L) or fam2(a, b, L)): unc.setdefault(L, []).append((a, b))
print('L with an uncovered open triple (a, b <= %d, L <= 3000):' % AM, sorted(unc)[:12], '...')
print('all of them = 19 mod 60 and >= 79:', all(L % 60 == 19 and L >= 79 for L in unc),
      '; every L = 19 mod 60, 79..2999 present:', all(L in unc for L in range(79, 3000, 60)))
for L in sorted(unc)[:3]:
    d = (L - 1) // 6; U = lambda t: t % 2 == 0 or t < d
    pred = sorted((a, b) for a in range(1, AM + 1) for b in range(1, AM + 1) if is_open(a, b, L) and U(a) and U(b))
    print('  L=%d d=%d uncovered = {a,b in U(L)}: %s, smallest %s' % (L, d, pred == sorted(unc[L]), min(unc[L], key=lambda t: (t[0] + t[1], t))))
# correction: L = 1 mod 15, d odd, families1 alone
print('L = 1 mod 15 where families1 alone leaves an open triple (a, b <= %d):' % AM)
for L in range(16, 400, 15):
    h = (L - 1) // 3; d = (h + 1) // 2
    m = [(a, b) for a in range(1, AM + 1) for b in range(a, AM + 1) if is_open(a, b, L) and not fam1(a, b, L)]
    if m: print('  L=%d d=%d first %s count %d, both odd < d: %s' % (L, d, m[:3], len(m), all(a % 2 and b % 2 and a < d and b < d for a, b in m)))
