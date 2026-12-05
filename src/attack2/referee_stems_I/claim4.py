"""Claim 4 support: README Theorem 20.6 with Families 1, 2 of Theorem 20.8 at M = 1,
and Theorem 20.3 (J = 3, 6) at M = 1, typed from the README and checked with
check.tree_errors (definition of growth placement).  usage: python3 claim4.py JMAX
"""
import sys

from check import tree_errors


def rng(a, b):
    return range(a, b + 1)


def fam1(J):  # J = 4s+1, k = 2s
    s = (J - 1) // 4
    k = 2 * s
    e = {}
    for i in rng(1, k + 1):
        e[2 * k + i] = 2 * k + 2 * i
    for i in rng(k + 2, 2 * k + 1):
        e[i - 1] = 2 * i - 1
    f = {}
    for j, h in enumerate(rng(k + 1, k + s), 1):
        f[h] = k + 1 - j          # A: lengths 2j-1
    f[k + s + 1] = 3 * k + 2 + s  # B
    for j, h in enumerate(rng(k + s + 2, 2 * k + 1), 1):
        f[h] = s + 1 - j          # C: lengths k+2j
    f[2 * k + 2] = 3 * k + 2      # D
    for j, h in enumerate(rng(2 * k + 3, 2 * k + 2 + s), 1):
        f[h] = 4 * k + 3 - j      # E: lengths 2k+1-2j
    for j, h in enumerate(rng(2 * k + s + 3, 3 * k + 1), 1):
        f[h] = 3 * k + s + 2 - j  # F: lengths k-2j
    return e, f


def fam2(J):  # J = 4s, k = 2s
    s = J // 4
    k = 2 * s
    e = {}
    for h in rng(k, 2 * k - 1):
        e[h] = 4 * k - h
    for h in rng(2 * k + 1, 3 * k):
        e[h] = 6 * k + 1 - h
    f = {}
    for j, h in enumerate(rng(k, k + s - 1), 1):
        f[h] = 2 * s - j          # A: odd lengths
    f[k + s] = 3 * k + s          # B
    for j, h in enumerate(rng(k + s + 1, 2 * k - 1), 1):
        f[h] = s - j              # C
    for j, h in enumerate(rng(2 * k + 1, 2 * k + s), 1):
        f[h] = 4 * k + 1 - j      # D
    for j, h in enumerate(rng(2 * k + s + 1, 3 * k - 1), 1):
        f[h] = 3 * k + s - j      # E
    f[3 * k] = 2 * k              # F
    return e, f


def main():
    JMAX = int(sys.argv[1])
    bad = n = 0
    for J in range(4, JMAX + 1):
        if J % 4 not in (0, 1):
            continue
        e, f = (fam1 if J % 4 == 1 else fam2)(J)
        lg = [(J + e[h], h, f[h]) for h in e]
        err = tree_errors(J, lg) if set(e) == set(f) else ["hub sets differ"]
        n += 1
        if err:
            bad += 1
            print("FAIL", J, err)
    print("Theorem 20.6/20.8 at M=1: %d values J<=%d, %d failures" % (n, JMAX, bad))
    # Theorem 20.3 at M = 1 (single leaf per hub): (mid, hub, leaf)
    m = 9
    l3 = [(m, 2, 7), (m - 1, 4, 5), (m - 3, 3, 1)]
    m = 18
    l6 = [(m, 5, 1), (m - 1, 7, 13), (m - 2, 8, 10), (m - 3, 4, 11), (m - 4, 9, 6), (m - 6, 3, 2)]
    print("Theorem 20.3, M=1: J=3", tree_errors(3, l3), " J=6", tree_errors(6, l6))


if __name__ == "__main__":
    main()
