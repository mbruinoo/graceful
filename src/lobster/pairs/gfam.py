#!/usr/bin/env python3
# gfam.py: graceful requests when two equal branches of j leaves are added. A loss = every (a+x, b+y), 0 <= x, y <= growth, impossible.
import os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
def fam(title, f, g, ks):
    bad = []; ok = []
    for k in ks:
        out = subprocess.run(['timeout', '60', os.path.join(here, 'gmet'), '300000'], input=f(k) + '\n' + g(k), capture_output=True, text=True).stdout.split('\n')
        if len(out) < 2 or not out[1]: break
        (_, n, one, r), (_, n2, _, r2) = out[0].split(), out[1].split(); n = int(n); n2 = int(n2); D = n2 - n; s = 1 if one == '1' else n; s2 = 1 if one == '1' else n2
        lost = any(r[a * s + b] == '1' and all(r2[x * s2 + y] == '0' for x in range(a, a + D + 1) for y in (range(b, b + D + 1) if one == '0' else [0])) for a in range(n) for b in range(s))
        (bad if lost else ok).append(k)
    print('%-44s loses at %s ; no loss found at %s' % (title, bad, ok), flush=True)
fam('one spine node, branches jj -> jjjj', lambda j: str(j) * 2, lambda j: str(j) * 4, range(0, 10))
fam('one spine node, branches jjjj -> jjjjjj', lambda j: str(j) * 4, lambda j: str(j) * 6, range(0, 6))
fam('one spine node, branches jj -> jjjj, plus one leaf', lambda j: '0' + str(j) * 2, lambda j: '0' + str(j) * 4, range(1, 8))
fam('two spine nodes, 1^k|1 -> 1^(k+2)|1', lambda k: '1' * k + '|1', lambda k: '1' * (k + 2) + '|1', range(1, 9))
fam('two spine nodes, 11|1^k -> 1111|1^k', lambda k: '11|' + '1' * k, lambda k: '1111|' + '1' * k, range(1, 8))
