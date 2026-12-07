"""Referee EE: check the 12 existence rows of Theorem W from the definition.

For each row (m, leaf a, 2-leg 0->b->c as functions of p) and every p up to PMAX
in the row's range, build the deal: leaf a, 2-leg 0->b->c, long leg = the zigzag
(spiral) of X = {0..m} minus {a,b,c}; then check the definition directly:
every label 0..m used once, every length 1..m used once, lengths strictly
decreasing outward along every leg.  No use of the Spiral Lemma.

Second check: for every 3 <= L <= LMAX not in the predicted failing set, some
row (with p in range) produces a valid deal of (L,2,1).

Usage: python3 rows.py [PMAX] [LMAX]
"""
import sys

# name, modulus d (m = d p + r), r, pmin, a(p), b(p), c(p)
ROWS = [
    ("A  L=1 (3)", 3, 1, 2, lambda p: 3*p, lambda p: 3*p+1, lambda p: 2*p),
    ("B  L=0 (3)", 3, 0, 2, lambda p: 3*p, lambda p: 3*p-1, lambda p: 2*p-1),
    ("C  L=1 (5)", 5, 4, 1, lambda p: p+1, lambda p: 5*p+4, lambda p: 2*p+2),
    ("D  L=3 (5)", 5, 6, 0, lambda p: 3*p+3, lambda p: 5*p+6, lambda p: 4*p+4),
    ("E  L=2 (5)", 5, 5, 1, lambda p: 5*p+5, lambda p: 3*p+2, lambda p: 4*p+3),
    ("F  L=1 (7)", 7, 4, 1, lambda p: 7*p+4, lambda p: 3*p+2, lambda p: 2*p+1),
    ("G  L=2 (9)", 9, 5, 1, lambda p: 5*p+2, lambda p: 7*p+3, lambda p: 8*p+4),
    ("H  L=3 (11)", 11, 6, 0, lambda p: 9*p+4, lambda p: 7*p+3, lambda p: 10*p+5),
    ("I  L=5 (11)", 11, 8, 0, lambda p: 3*p+2, lambda p: 5*p+5, lambda p: 4*p+4),
    ("J  L=8 (11)", 11, 0, 1, lambda p: 5*p+1, lambda p: 3*p, lambda p: 4*p+1),
    ("K  L=4 (13)", 13, 7, 0, lambda p: 3*p+2, lambda p: 7*p+4, lambda p: 8*p+5),
    ("M  L=9 (13)", 13, 12, 0, lambda p: 9*p+9, lambda p: 5*p+5, lambda p: 2*p+2),
]


def spiral(m, holes):
    X = [x for x in range(m + 1) if x not in holes]
    i, j, up, w = 1, len(X) - 1, True, [0]
    while i <= j:
        if up:
            w.append(X[j]); j -= 1
        else:
            w.append(X[i]); i += 1
        up = not up
    return w


def valid_deal(m, legs):
    """legs: list of label paths starting at 0 (centre).  Check the definition."""
    labels = [0] + [x for leg in legs for x in leg[1:]]
    if sorted(labels) != list(range(m + 1)):
        return False
    lens = []
    for leg in legs:
        ls = [abs(leg[i + 1] - leg[i]) for i in range(len(leg) - 1)]
        if any(ls[i + 1] >= ls[i] for i in range(len(ls) - 1)):
            return False
        lens += ls
    return sorted(lens) == list(range(1, m + 1))


def row_deal(row, p):
    _, d, r, pmin, fa, fb, fc = row
    m = d * p + r
    a, b, c = fa(p), fb(p), fc(p)
    if row[0].startswith("A"):
        m = 3 * p + 1; a, b, c = m - 1, m, 2 * p
    if row[0].startswith("B"):
        m = 3 * p; a, b, c = m, m - 1, 2 * p - 1
    if len({0, a, b, c}) < 4 or min(a, b, c) < 1 or max(a, b, c) > m:
        return m, None
    long_leg = spiral(m, {a, b, c})
    legs = [long_leg, [0, a], [0, b, c]]
    if len(long_leg) - 1 != m - 3:
        return m, None
    return m, legs


def predicted_fail(L):
    return (L % 45 in (5, 14, 35, 44) and L % 7 != 1 and L % 11 not in (3, 5, 8)
            and L % 13 not in (4, 9))


if __name__ == "__main__":
    PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    allok = True
    for row in ROWS:
        bad = []
        for p in range(row[3], PMAX + 1):
            m, legs = row_deal(row, p)
            if legs is None or not valid_deal(m, legs):
                bad.append(p)
        print("%-12s p=%d..%d  failures: %s" % (row[0], row[3], PMAX, bad[:10]))
        allok &= not bad
    # coverage
    cover = {}
    for row in ROWS:
        for p in range(row[3], PMAX + 1):
            m, legs = row_deal(row, p)
            if legs is not None and valid_deal(m, legs):
                cover.setdefault(m - 3, row[0])
    miss = [L for L in range(3, LMAX + 1) if not predicted_fail(L) and L not in cover]
    wrong = [L for L in range(3, LMAX + 1) if predicted_fail(L) and L in cover]
    print("L in 3..%d not predicted to fail but covered by no row:" % LMAX, miss[:20])
    print("L predicted to fail but covered by a row (contradiction):", wrong[:20])
    print("ALL OK" if allok and not miss and not wrong else "PROBLEM")
