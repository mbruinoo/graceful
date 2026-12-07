"""Referee LL: the twelve rows of why44/PROOF.md §4, checked by the Spiral-Lemma test of
stabcheck.py for p <= 5000 and by an explicit walk from the definition for p <= 150.
Also checks that the rows cover exactly the complement of the Theorem W set for 3 <= L <= 14990.
Usage: python3 -B rows_ll.py
"""
from stabcheck import is_spiral_deal

ROWS = {  # name: (m(p), (a,b,c)(p), p0)
    "A": (lambda q: 3 * q + 1, lambda q: (3 * q, 3 * q + 1, 2 * q), 2),
    "B": (lambda q: 3 * q, lambda q: (3 * q, 3 * q - 1, 2 * q - 1), 2),
    "C": (lambda p: 5 * p + 4, lambda p: (p + 1, 5 * p + 4, 2 * p + 2), 1),
    "D": (lambda p: 5 * p + 6, lambda p: (3 * p + 3, 5 * p + 6, 4 * p + 4), 0),
    "E": (lambda p: 5 * p + 5, lambda p: (5 * p + 5, 3 * p + 2, 4 * p + 3), 1),
    "F": (lambda p: 7 * p + 4, lambda p: (7 * p + 4, 3 * p + 2, 2 * p + 1), 1),
    "G": (lambda p: 9 * p + 5, lambda p: (5 * p + 2, 7 * p + 3, 8 * p + 4), 1),
    "H": (lambda p: 11 * p + 6, lambda p: (9 * p + 4, 7 * p + 3, 10 * p + 5), 0),
    "I": (lambda p: 11 * p + 8, lambda p: (3 * p + 2, 5 * p + 5, 4 * p + 4), 0),
    "J": (lambda p: 11 * p, lambda p: (5 * p + 1, 3 * p, 4 * p + 1), 1),
    "K": (lambda p: 13 * p + 7, lambda p: (3 * p + 2, 7 * p + 4, 8 * p + 5), 0),
    "M": (lambda p: 13 * p + 12, lambda p: (9 * p + 9, 5 * p + 5, 2 * p + 2), 0),
}


def walk_ok(m, a, b, c):
    X = [x for x in range(m + 1) if x not in (a, b, c)]
    i, j, leg, up = 1, len(X) - 1, [0], True
    while i <= j:
        if up:
            leg.append(X[j]); j -= 1
        else:
            leg.append(X[i]); i += 1
        up = not up
    lens = [abs(leg[t + 1] - leg[t]) for t in range(len(leg) - 1)]
    e = abs(c - b)
    return (all(lens[t + 1] < lens[t] for t in range(len(lens) - 1)) and e < b and
            sorted(lens + [a, b, e]) == list(range(1, m + 1)) and len({0, a, b, c}) == 4)


bad, covered = [], set()
for name, (mf, hf, p0) in ROWS.items():
    for p in range(p0, 5001):
        m = mf(p)
        a, b, c = hf(p)
        if not is_spiral_deal(m, a, b, c) or (p <= 150 and not walk_ok(m, a, b, c)):
            bad.append((name, p))
        covered.add(m - 3)
print("row failures:", bad)
mism = [L for L in range(3, 14991)
        if (L in covered) == (L % 45 in (5, 14, 35, 44) and L % 7 != 1 and L % 11 not in (3, 5, 8) and L % 13 not in (4, 9))]
print("coverage mismatches with Theorem W for 3<=L<=14990:", mism[:10], len(mism))
