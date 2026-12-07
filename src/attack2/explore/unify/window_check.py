#!/usr/bin/env python3
"""(1) The closed form of the window coin bound agrees with the prefix-sum (Abel) computation it comes from, on
every count vector with legs of length <= LMAX, m <= MMAX, n1 <= AMAX, k' <= KMAX.
(2) Every block found in the scan files satisfies it (sanity of the proof), and the list of scan cases where
it is not exact. Usage: window_check.py scanfile ..."""
import sys, itertools
sys.dont_write_bytecode = True
from common import window_bound_ok, window_closed_ok, window_price, leaf_price
cnt = 0
for m in range(0, 7):
    for rest in itertools.product(range(5), repeat=5):  # n2..n6 <= 4
        if sum(rest) == 0 or sum(rest) > 9:
            continue
        for a in range(0, 16):
            n = (a,) + rest
            assert window_bound_ok(m, n) == window_closed_ok(m, n), (m, n)
            cnt += 1
print('closed form = prefix-sum form on', cnt, 'count vectors (m <= 6, legs of length 2..6, each count <= 4, k\' <= 9, n1 <= 15)')
for fn in sys.argv[1:]:
    rows = [l.split() for l in open(fn)]
    exact_c = exact_w = 0
    print(f'{fn}: cases where a* exceeds the window price (m, n2 n3 n4, a*, window price, coin price):')
    for f in rows:
        if f[5] == '?':
            continue
        m = int(f[0]); rest = tuple(map(int, f[1:4])); a = int(f[5])
        w = window_price(m, rest); c = leaf_price(m, rest)
        assert w <= a and c <= w
        exact_c += (a == c); exact_w += (a == w)
        if a != w:
            print('  ', m, *rest, a, w, c)
    print(f'  {len(rows)} cases; coin bound exact in {exact_c}, window bound exact in {exact_w}')
