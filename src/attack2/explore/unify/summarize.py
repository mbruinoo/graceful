#!/usr/bin/env python3
"""Statistics quoted in REPORT.md, from the scan files. Usage: summarize.py scanfile ..."""
import sys
sys.dont_write_bytecode = True
from common import leaf_price, window_price
for fn in sys.argv[1:]:
    rows = [l.split() for l in open(fn)]
    by_m = {}
    for f in rows:
        m = int(f[0]); rest = tuple(map(int, f[1:4])); a = int(f[5]); K = sum(rest)
        d = by_m.setdefault(m, dict(n=0, kmax=0, coin=0, win=0, gaps={}, many=0, many0=0, exc=[]))
        d['n'] += 1; d['kmax'] = max(d['kmax'], K)
        c = leaf_price(m, rest); w = window_price(m, rest)
        d['coin'] += (a == c); d['win'] += (a == w)
        d['gaps'][a - w] = d['gaps'].get(a - w, 0) + 1
        if a != w:
            d['exc'].append((rest, K))
        if K >= 2 * m + 1:
            d['many'] += 1; d['many0'] += (a == 0)
    for m, d in sorted(by_m.items()):
        ks = sorted(K for _, K in d['exc'])
        print(f"{fn} m={m}: {d['n']} vectors (n2+n3+n4 <= {d['kmax']}); coin exact {d['coin']}, window exact {d['win']}; "
              f"a* - window price: {dict(sorted(d['gaps'].items()))}; with n2+n3+n4 >= 2m+1: {d['many']} vectors, a* = 0 in {d['many0']}; "
              f"exceptions have n2+n3+n4 in {ks[0] if ks else '-'}..{ks[-1] if ks else '-'}"
              f"{'; exceptions with no leg of length 4: ' + str([r for r, _ in d['exc'] if r[2] == 0]) if d['exc'] else ''}")
