#!/usr/bin/env python3
"""One leg of length 2 plus one leg of length 3 plus leaves: exact least number of leaves (exhaustive dfs) against
the coin price and the disjoint-union construction 3-leg (3m+3, m+1, 2m+2), 2-leg (2m+4, m+2), which needs 2m-2.
Usage: pair23.py MMAX"""
import sys, subprocess
sys.dont_write_bytecode = True
from common import leaf_price, window_price, check_block
for m in range(0, int(sys.argv[1]) + 1):
    a = 0
    while not subprocess.run(['./dfs', str(m), str(a), '1', '1'], capture_output=True, text=True).stdout.startswith('SAT'):
        a += 1
    ok = ''
    if m >= 2:
        legs = [(3 * m + 3, m + 1, 2 * m + 2), (2 * m + 4, m + 2)]
        used = {x for l in legs for x in l}
        blk = legs + [(x,) for x in range(m + 1, 3 * m + 4) if x not in used]
        ok = 'construction ok' if check_block(m, blk) is None and len(blk) - 2 == 2 * m - 2 else 'construction FAILS'
    print(f'm={m}: a*={a}  coin price={leaf_price(m, (1, 1))}  window price={window_price(m, (1, 1))}  2m-2={2*m-2}  {ok}', flush=True)
