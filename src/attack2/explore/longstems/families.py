# families.py -- closed forms read off the search output, checked by check.is_growth (independent of stemsearch).
#   python3 families.py [Mmax]      (default 100)
# Notation: "centre-at-0" placement of S(J,A,M) = growth placement with the centre at label 0, N = J(A+M).
# Lift (the opening): a centre-at-0 placement g of S(K-1,A,M) gives a growth placement of S(K,A,M):
#   hub0 at 0, leaves m..m-M+1, then the walk m-M, 1, m-M-1, 2, ... down stem 0 to the centre, then the rest
#   of the tree at cells  c0 + g  (if the centre landed at the bottom, c0 = floor(A/2))  or  c0 - g  (top).
import sys
from check import is_growth

def vid(A, M, j, i): return 1 + j * (A + M) + (i - 1)
def lid(A, M, j, t): return 1 + j * (A + M) + A + t

def build(J, A, M, stems):
    """stems: list of (path labels v1..vA, leaf labels), centre at 0.  Returns lab list."""
    n = 1 + J * (A + M); lab = [None] * n; lab[0] = 0
    for j, (path, leaves) in enumerate(stems):
        assert len(path) == A and len(leaves) == M, (j, path, leaves)
        for i, x in enumerate(path): lab[vid(A, M, j, i + 1)] = x
        for t, x in enumerate(leaves): lab[lid(A, M, j, t)] = x
    return lab

def F_2_3(M):   # S(2,3,M), centre at 0, M >= 3
    N = 2 * M + 6
    return build(2, 3, M, [([N, 1, N - 1], [2, 4, 5] + list(range(7, M + 4))),
                           ([2 * M + 2, 3, M + 4], [6] + list(range(M + 5, 2 * M + 2)) + [2 * M + 3, 2 * M + 4])])

def F_2_4(M):   # S(2,4,M), centre at 0, M >= 1
    N = 2 * M + 8
    return build(2, 4, M, [([N, M + 5, 3, M + 4], list(range(4, M + 4))),
                           ([N - 1, 1, N - 2, 2], list(range(M + 6, 2 * M + 6)))])

def F_3_3(M):   # S(3,3,M), centre at 0, M >= 3
    N = 3 * M + 9
    return build(3, 3, M, [([N, 4, N - 5], [5, 6] + list(range(2 * M + 3, 3 * M + 1))),
                           ([N - 1, 7, N - 6], list(range(9, 2 * M + 2, 2)) + [3 * M + 1, 3 * M + 2, 3 * M + 6]),
                           ([N - 2, 1, N - 4], [2, 3, 8] + list(range(10, 2 * M + 3, 2)))])

def F_3_4(M):   # S(3,4,M), centre at 0
    N = 3 * M + 12
    return build(3, 4, M, [([N, 3, N - 3, 5], [1] + list(range(M + 11, 3 * M + 6, 2)) + [3 * M + 8]),
                           ([N - 1, 4, N - 6, 7], [8, 9, 10] + list(range(M + 12, 3 * M + 5, 2))),
                           ([N - 2, 2, N - 5, 6], list(range(11, M + 11)))])

def lift(K, A, M, g):
    """g: centre-at-0 labels of S(K-1,A,M) (vertex numbering of S(K-1,..)).  Returns labels of S(K,A,M)."""
    m = K * (A + M); n = m + 1; lab = [None] * n
    hub = vid(A, M, 0, A); lab[hub] = 0
    L = m
    for t in range(M): lab[lid(A, M, 0, t)] = L; L -= 1
    used = {0} | set(range(m - M + 1, m + 1)); prev = 0
    for i in range(A - 1, -1, -1):
        v = vid(A, M, 0, i) if i else 0
        x = prev + L if prev + L <= m and prev + L not in used else prev - L
        lab[v] = x; used.add(x); prev = x; L -= 1
    c = lab[0]; N = (K - 1) * (A + M)
    up = c < m // 2            # centre at the bottom: the free interval lies just above it
    for v in range(1, 1 + (K - 1) * (A + M)):   # vertex v of S(K-1) -> stem j+1 of S(K)
        lab[v + (A + M)] = c + g[v] if up else c - g[v]
    return lab

def run(Mmax):
    fams = [('S(2,3,M) centre-at-0', 2, 3, F_2_3, 3), ('S(2,4,M) centre-at-0', 2, 4, F_2_4, 1),
            ('S(3,3,M) centre-at-0', 3, 3, F_3_3, 3), ('S(3,4,M) centre-at-0', 3, 4, F_3_4, 1)]
    for name, J, A, F, M0 in fams:
        good = []; badM = []
        for M in range(1, Mmax + 1):
            try:
                lab = F(M); ok, why = is_growth(J, A, M, lab); ok = ok and lab[0] == 0
            except AssertionError as e:
                ok, why = False, 'shape'
            if ok:
                ok2, why2 = is_growth(J + 1, A, M, lift(J + 1, A, M, lab))
                if not ok2: print('  lift failed', J + 1, A, M, why2)
            (good if ok else badM).append(M)
        print('%-22s valid for M in %s; fails for M in %s' % (name, rng(good), rng(badM) or '-'))

def rng(s):
    if not s: return ''
    out = []; a = b = s[0]
    for x in s[1:]:
        if x == b + 1: b = x
        else: out.append((a, b)); a = b = x
    out.append((a, b))
    return ','.join('%d' % a if a == b else '%d..%d' % (a, b) for a, b in out)

if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 100)
