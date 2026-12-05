#!/usr/bin/env python3
"""Referee D: independent checker for centre-0 placements of S(J,2,M).

Written from the text of explore/centre0/REPORT.md only.
A stem is (mid, hub, [leaves]); the centre is labelled 0.

Usage: python3 ref.py MMAX            (families J=3,6,7 and Theorem S for J=4,5,8,9)
       ./osk J print | python3 ref.py MMAX J   (Theorem S for every oriented sequence of order J)
"""
import sys
from itertools import combinations


def check(J, M, stems):
    m = J * (M + 2)
    assert len(stems) == J, "wrong number of stems"
    edges = []  # (parent, child), rooted at centre 0
    labels = [0]
    for mid, hub, leaves in stems:
        assert len(leaves) == M, ("hub needs M leaves", hub, leaves)
        labels += [mid, hub] + list(leaves)
        edges.append((0, mid))
        edges.append((mid, hub))
        for l in leaves:
            edges.append((hub, l))
    if sorted(labels) != list(range(m + 1)):
        return "labels not 0..m"
    lens = sorted(abs(a - b) for a, b in edges)
    if lens != list(range(1, m + 1)):
        return "lengths not 1..m"
    # heap form: length of edge into a vertex > lengths of edges below it
    up = {c: abs(p - c) for p, c in edges}
    up[0] = m + 1
    par = {c: p for p, c in edges}
    for c, p in par.items():
        if not up[c] < up[p]:
            return "lengths not decreasing at %d" % c
    # direct growth: add edges longest first, each must touch the tree
    # built so far in exactly one vertex (one fresh vertex per bracket)
    inside = {0}
    for p, c in sorted(edges, key=lambda e: -abs(e[0] - e[1])):
        a, b = p in inside, c in inside
        if a == b:
            return "growth fails at edge %d-%d" % (p, c)
        inside.add(c)
    return None


def AP(c, step, lo, hi):
    return [c + step * t for t in range(lo, hi + 1)]


def fam3(M):
    m = 3 * M + 6
    return [(m, 2, AP(7, 3, 0, M - 1)),
            (m - 1, 4, AP(5, 3, 0, M - 1)),
            (m - 3, 3, [1] + AP(6, 3, 0, M - 2))]


def fam6(M):
    return [(6*M+12, 5, [1] + AP(9, 6, 1, M-1)),
            (6*M+11, 7, AP(7, 6, 1, M)),
            (6*M+10, 8, AP(4, 6, 1, M)),
            (6*M+9, 4, AP(5, 6, 1, M)),
            (6*M+8, 9, [6] + AP(8, 6, 1, M-1)),
            (6*M+6, 3, [2] + AP(6, 6, 1, M-1))]


def fam7(M):
    return [(7*M+14, 10, AP(6, 7, 1, M)),
            (7*M+13, 11, [12] + AP(3, 7, 2, M)),
            (7*M+12, 7, AP(8, 7, 1, M)),
            (7*M+11, 5, [3] + AP(7, 7, 1, M-1)),
            (7*M+10, 2, AP(2, 7, 1, M)),
            (7*M+9, 6, [1] + AP(4, 7, 2, M)),
            (7*M+7, 8, [4] + AP(5, 7, 2, M))]


def theoremS(J, M, osk):
    """osk: list of (i, a, b, mark)."""
    stems = []
    for i, a, b, mk in osk:
        assert b - a == i
        if mk == 'L':
            hub, first, v = a, b, b
        else:
            hub, first, v = b, a, b + i
        stems.append((J*M + v, hub, [first] + [v + J*t for t in range(1, M)]))
    return stems


def oriented_skolem(J, limit=None):
    """All oriented Skolem sequences of order J, from the definition."""
    pos = [0] * (2 * J + 1)
    out = []
    pairs = {}

    def place(i):
        # pairs placed for i = J down to 1
        if i == 0:
            # markings
            items = sorted(pairs.items())
            res = []

            def mark(k, used, acc):
                if k == len(items):
                    res.append(list(acc))
                    return
                d, (a, b) = items[k]
                for mk, v in (('L', b), ('U', b + d)):
                    if J + 1 <= v <= 2 * J and not used >> v & 1:
                        acc.append((d, a, b, mk))
                        mark(k + 1, used | 1 << v, acc)
                        acc.pop()
            mark(0, 0, [])
            out.extend(res)
            return
        for a in range(1, 2 * J - i + 1):
            b = a + i
            if pos[a] or pos[b]:
                continue
            pos[a] = pos[b] = i
            pairs[i] = (a, b)
            place(i - 1)
            del pairs[i]
            pos[a] = pos[b] = 0
    place(J)
    return out


if __name__ == "__main__" and len(sys.argv) > 2:
    pass
elif __name__ == "__main__":
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    for name, J, f in (("J3", 3, fam3), ("J6", 6, fam6), ("J7", 7, fam7)):
        bad = [(M, check(J, M, f(M))) for M in range(1, MMAX + 1)]
        bad = [x for x in bad if x[1]]
        print(name, "M=1..%d" % MMAX, "OK" if not bad else bad[:3])
    for J in (4, 5, 8, 9):
        os_ = oriented_skolem(J)
        bad = 0
        for s in os_:
            for M in range(1, MMAX + 1):
                if check(J, M, theoremS(J, M, s)):
                    bad += 1
        print("TheoremS J=%d: %d oriented seqs, failures over M=1..%d: %d"
              % (J, len(os_), MMAX, bad))


def check_stdin(J, MMAX):
    """Read oriented sequences printed by `./osk J print` and test Theorem S."""
    n = bad = 0
    for line in sys.stdin:
        w = line.split()
        if not w:
            continue
        s = [(int(w[k]), int(w[k+1]), int(w[k+2]), w[k+3]) for k in range(0, len(w), 4)]
        n += 1
        for M in range(1, MMAX + 1):
            if check(J, M, theoremS(J, M, s)):
                bad += 1
    print("TheoremS J=%d from stdin: %d seqs, failures over M=1..%d: %d" % (J, n, MMAX, bad))


if __name__ == "__main__" and len(sys.argv) > 2:
    check_stdin(int(sys.argv[2]), int(sys.argv[1]))
