"""Referee VV: second, independent exhaustive check for spiders (L, 2, 1) and (L, 2, 2).

Method (different from dealsearch.cpp): a valid deal is the same as a graceful
labelling, labels 0..m, centre 0, lengths strictly decreasing outward on each
leg.  Fix the labels of the short legs (leaf a; 2-leg 0 -> b -> c, with
|c - b| < b; for (L,2,2) a second 2-leg 0 -> b2 -> c2).  Since the m edge lengths
are distinct and lie in 1..m, the long leg's lengths are forced: they are
{1..m} minus the short-leg lengths, and decreasing outward means they occur in
decreasing order.  Only the signs remain; they are enumerated by DFS, rejecting
a step only if it leaves [0, m] or hits a used label.  Every valid deal is
found (its short-leg labels are one of the enumerated tuples, its long leg one
of the sign sequences); every output is valid (re-checked by verify()).

Usage: python3 complement21.py L [k2]   (k2 = number of 2-legs besides the leaf: '21' or '22')
"""
import sys
sys.setrecursionlimit(10000)


def verify(legs, m):
    """legs: list of label lists (excluding centre 0). Checks the definition directly."""
    labels = [0]
    lengths = []
    for leg in legs:
        prev, prevlen = 0, None
        for y in leg:
            d = abs(y - prev)
            if prevlen is not None and not d < prevlen:
                return False
            prevlen = d
            lengths.append(d)
            labels.append(y)
            prev = y
    return (sorted(labels) == list(range(m + 1)) and sorted(lengths) == list(range(1, m + 1)))


def long_leg(m, lens, used):
    """all sign sequences for the forced decreasing lengths lens, start 0"""
    out = []
    path = []

    def go(i, y):
        if i == len(lens):
            out.append(list(path))
            return
        for s in (1, -1):
            z = y + s * lens[i]
            if 0 <= z <= m and z not in used:
                used.add(z); path.append(z)
                go(i + 1, z)
                used.discard(z); path.pop()
    go(0, 0)
    return out


def run(L, kind):
    deals = []
    if kind == '21':
        m = L + 3
        for a in range(1, m + 1):
            for b in range(1, m + 1):
                if b == a:
                    continue
                for c in range(1, m + 1):
                    if c in (a, b):
                        continue
                    e = abs(c - b)
                    if not e < b or e == a:
                        continue
                    short = {a, b, e}
                    lens = sorted(set(range(1, m + 1)) - short, reverse=True)
                    assert len(lens) == L
                    for p in long_leg(m, lens, {0, a, b, c}):
                        D = [p, [b, c], [a]]
                        assert verify(D, m)
                        deals.append(D)
    else:
        m = L + 4
        for b in range(1, m + 1):
            for c in range(1, m + 1):
                e = abs(c - b)
                if c == b or not e < b:
                    continue
                for b2 in range(b + 1, m + 1):   # legs are interchangeable: b < b2
                    for c2 in range(1, m + 1):
                        e2 = abs(c2 - b2)
                        if not e2 < b2 or len({b, c, b2, c2}) < 4 or len({b, e, b2, e2}) < 4:
                            continue
                        lens = sorted(set(range(1, m + 1)) - {b, e, b2, e2}, reverse=True)
                        for p in long_leg(m, lens, {0, b, c, b2, c2}):
                            D = [p, [b, c], [b2, c2]]
                            assert verify(D, m)
                            deals.append(D)
    return m, deals


if __name__ == '__main__':
    L = int(sys.argv[1]); kind = sys.argv[2] if len(sys.argv) > 2 else '21'
    m, deals = run(L, kind)
    print(f"({L},{','.join(kind)}) m={m} deals={len(deals)}")
    for D in deals[:3]:
        print("  ", D)
