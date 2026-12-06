"""Referee VV: check Theorem A (families A-E for (L,2,1)) and Theorem B (F, G1, G2 for (L,2,2))
of REPORT.md §3 against the definition, for every L in range up to LMAX.

For each family and each L in its class (and above its stated lower bound) build the
short legs from the table, take the long leg to be the zigzag of the remaining labels
(including 0), and check the deal directly: labels 0..m each used once, every leg's
lengths strictly decreasing outward (so the deal order m..1 is legal), lengths 1..m each once.
Also: report the smallest L in each class where the formula works, to test the lower bounds,
and check the coverage claim (every L >= 3, L mod 15 not in {5,14}, is covered by A-E).
"""
import sys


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


def deal(m, short):
    used = {0}
    for leg in short:
        used |= set(leg)
    if any(not (0 <= y <= m) for leg in short for y in leg):
        return None
    if len(used) != 1 + sum(len(l) for l in short):
        return None
    X = [0] + [y for y in range(1, m + 1) if y not in used]
    z = zigzag(X)
    legs = [z[1:]] + short
    return legs if verify(legs, m) else None


def famA(L):   # L = 1 mod 3, m = 3q+1
    m = L + 3; q = (m - 1) // 3
    return m, [[m, 2 * q], [m - 1]]


def famB(L):   # L = 0 mod 3, m = 3q
    m = L + 3; q = m // 3
    return m, [[m - 1, 2 * q - 1], [m]]


def famC(L):   # L = 1 mod 5, m = 5p+4
    m = L + 3; p = (m - 4) // 5
    return m, [[m, 2 * p + 2], [p + 1]]


def famD(L):   # L = 3 mod 5, m = 5p+6
    m = L + 3; p = (m - 6) // 5
    return m, [[m, 4 * p + 4], [3 * p + 3]]


def famE(L):   # L = 2 mod 5, m = 5p+5
    m = L + 3; p = (m - 5) // 5
    return m, [[3 * p + 2, 4 * p + 3], [m]]


def famF(L):   # (L,2,2), L = 2 mod 3, m = 3q
    m = L + 4; q = m // 3
    return m, [[3 * q, 2 * q - 2], [3 * q - 1, 2 * q]]


def famG1(L):  # L = 2 mod 5, m = 5p+1
    m = L + 4; p = (m - 1) // 5
    return m, [[m, 4 * p], [m - 1, 2 * p - 1]]


def famG2(L):  # L = 3 mod 5, m = 5p+2
    m = L + 4; p = (m - 2) // 5
    return m, [[m, 2 * p + 2], [p + 1, 2 * p + 1]]


FAMS = {  # name: (builder, modulus, residue, stated lower bound)
    'A': (famA, 3, 1, 4), 'B': (famB, 3, 0, 3), 'C': (famC, 5, 1, 6),
    'D': (famD, 5, 3, 3), 'E': (famE, 5, 2, 7),
    'F': (famF, 3, 2, 5), 'G1': (famG1, 5, 2, 7), 'G2': (famG2, 5, 3, 8),
}


def main():
    LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    works = {}
    for name, (fn, mod, r, lb) in FAMS.items():
        ok, bad = [], []
        for L in range(1, LMAX + 1):
            if L % mod != r:
                continue
            m, short = fn(L)
            (ok if deal(m, short) else bad).append(L)
        badabove = [L for L in bad if L >= lb]
        works[name] = set(ok)
        print(f"family {name}: L = {r} mod {mod}; stated L >= {lb}; works for {len(ok)} L <= {LMAX}; "
              f"smallest working {min(ok) if ok else None}; fails at/above bound: {badabove[:10]}; "
              f"fails below bound: {[L for L in bad if L < lb]}")
    cov = works['A'] | works['B'] | works['C'] | works['D'] | works['E']
    miss = [L for L in range(3, LMAX + 1) if L % 15 not in (5, 14) and L not in cov]
    print("Theorem A coverage, L in [3, %d], L mod 15 not in {5,14}: uncovered =" % LMAX, miss[:20])
    covB = works['F'] | works['G1'] | works['G2']
    print("Theorem B: L in [2,%d] not covered by F,G1,G2, mod 15 residues of the uncovered:" % LMAX,
          sorted({L % 15 for L in range(2, LMAX + 1) if L not in covB}))
    for L in (43, 45):
        for name in 'ABCDE':
            fn, mod, r, lb = FAMS[name]
            if L % mod == r:
                m, short = fn(L)
                print(f"L={L} family {name}: m={m} short legs {short} deal valid: {deal(m, short) is not None}")


if __name__ == '__main__':
    main()
