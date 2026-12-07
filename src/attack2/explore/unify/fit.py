#!/usr/bin/env python3
"""Compare the exact leaf thresholds a* in a scan file with candidate bounds.
Usage: fit.py scanfile"""
import sys
sys.dont_write_bytecode = True

def minleaves(m, rest, ok):
    a = 0
    while not ok(m, (a,) + rest):
        a += 1
    return a

def coin_general(m, n, even):
    k = sum(n); N = sum((i + 1) * c for i, c in enumerate(n)); D = N - k
    E = sum(c for i, c in enumerate(n) if even(i + 1)); O = k - E
    return 2 * m * D <= (k - 1) * D + E * O

cands = {
    'coin': lambda m, n: coin_general(m, n, lambda l: l % 2 == 0),
    'coin, 4-legs as odd': lambda m, n: coin_general(m, n, lambda l: l == 2),
}
rows = []
for line in open(sys.argv[1]):
    f = line.split()
    m = int(f[0]); rest = tuple(int(x) for x in f[1:4]); a = int(f[5])
    rows.append((m, rest, a))
for name, ok in cands.items():
    bad = [(m, rest, a, minleaves(m, rest, ok)) for m, rest, a in rows if minleaves(m, rest, ok) != a]
    print(f'{name}: {len(rows) - len(bad)}/{len(rows)} exact;', 'mismatches (m, n2 n3 n4, true a*, predicted):', bad[:40])
