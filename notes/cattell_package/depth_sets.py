#!/usr/bin/env python3
"""Depth sets of every vertex of every path, by exhaustive search.

Path P_n: vertices 0, 1, ..., n-1 in a row, edges between neighbours.

A graceful labelling gives the vertices the labels 0..n-1, each once, so that
the n-1 edge differences |label(u) - label(v)| are 1..n-1, each once.

An alpha-labelling is a graceful labelling with a number k such that every
edge has one end with label <= k and the other with label > k.  On a path
the "low" ends are then the vertices in even places, or those in odd places.

Position (positive depth) of a vertex in an alpha-labelling:
    its label, if it is a low vertex;  n-1 minus its label, if it is high.
So a vertex whose class (even places or odd places) has f vertices has a
position in 0..f-1.  Its depth set D(v) is the set of positions it takes
over ALL alpha-labellings of the path.

This program lists every alpha-labelling of P_n for n = 2..N (default 20),
records D(v) for every vertex, and compares the result with
  (a) Theorem 2 of R. Cattell, Graceful labellings of paths,
      Discrete Math. 307 (2007) 3161-3176, as printed, and
  (b) the same theorem with two further exceptions.

Usage:  python3 depth_sets.py [N]
"""
import sys


def alpha_labellings(n):
    """Yield every alpha-labelling of P_n as a list: label of vertex 0..n-1."""
    for low_parity in (0, 1):                     # which places are "low"
        low_size = (n + 1 - low_parity) // 2      # number of low vertices
        lab = [None] * n
        used_label = [False] * n
        used_diff = [False] * n

        def allowed(place):
            if place % 2 == low_parity:
                return range(0, low_size)         # low labels
            return range(low_size, n)             # high labels

        def extend(place):
            if place == n:
                yield list(lab)
                return
            for x in allowed(place):
                if used_label[x]:
                    continue
                if place > 0:
                    d = abs(x - lab[place - 1])
                    if used_diff[d]:
                        continue
                    used_diff[d] = True
                used_label[x] = True
                lab[place] = x
                yield from extend(place + 1)
                used_label[x] = False
                if place > 0:
                    used_diff[d] = False

        yield from extend(0)


def depth_sets(n):
    """Return (list of D(v) for v = 0..n-1, number of alpha-labellings)."""
    D = [set() for _ in range(n)]
    count = 0
    for lab in alpha_labellings(n):
        count += 1
        low_parity = 0 if lab[0] < lab[1] else 1   # vertex 0 low or high
        for v in range(n):
            D[v].add(lab[v] if v % 2 == low_parity else n - 1 - lab[v])
    return D, count


def class_size(n, v):
    return (n + 1) // 2 if v % 2 == 0 else n // 2


def missing_printed(n, v):
    """Positions Theorem 2, as printed, says are NOT in D(v)."""
    m = set()
    if n >= 5 and n % 4 == 1 and v in (0, n - 1):
        m.add((n - 1) // 4)                        # end of P_{4s+1} misses s
    if n == 5 and v == 2:
        m.add(0)                                   # centre of P_5 misses 0
    if n == 6 and v in (1, 4):
        m.add(1)                                   # next-to-end of P_6 misses 1
    return m


def missing_corrected(n, v):
    """The printed exceptions plus the two proposed ones."""
    m = missing_printed(n, v)
    if n == 5 and v == 2:
        m.add(2)                                   # centre of P_5 also misses 2
    if n == 9 and v == 4:
        m.update({1, 3})                           # centre of P_9 misses 1 and 3
    return m


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    bad_printed = bad_corrected = 0
    print("n v class_size alpha_labellings depth_set printed corrected")
    for n in range(2, N + 1):
        D, count = depth_sets(n)
        for v in range(n):
            full = set(range(class_size(n, v)))
            p = "ok" if D[v] == full - missing_printed(n, v) else "DIFFERS"
            c = "ok" if D[v] == full - missing_corrected(n, v) else "DIFFERS"
            bad_printed += p != "ok"
            bad_corrected += c != "ok"
            print(n, v, class_size(n, v), count,
                  "{" + ",".join(map(str, sorted(D[v]))) + "}", p, c)
        sys.stdout.flush()
    print(f"# paths P_2..P_{N}: vertices where the printed theorem differs: {bad_printed}; "
          f"where the corrected one differs: {bad_corrected}")


if __name__ == "__main__":
    main()
