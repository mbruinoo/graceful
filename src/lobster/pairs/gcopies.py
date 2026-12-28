#!/usr/bin/env python3
# gcopies.py: graceful requests, two more branches of j leaves at a node that already has THREE, neighbours varying.
import os, subprocess, itertools
here = os.path.dirname(os.path.abspath(__file__))
def run(ws):
    out = subprocess.run(['timeout', '400', os.path.join(here, 'gmet'), '200000'], input='\n'.join(ws) + '\n', capture_output=True, text=True).stdout
    return {l.split()[0]: l.split()[1:] for l in out.splitlines()}
def size(w): return sum(1 + sum(int(d) + 1 for d in L if d != '-') for L in w.split('|'))
ctx = ['-', '0', '1', '2', '00', '01', '11', '22', '000', '111']
for j in (0, 1, 2, 3):
    base = []
    for extra in ('', '0', '00'):
        L = ''.join(sorted(str(j) * 3 + extra)); M = ''.join(sorted(L + str(j) * 2))
        base += [(L, M)] + [(X + '|' + L, X + '|' + M) for X in ctx] + [(X + '|' + L + '|' + Y, X + '|' + M + '|' + Y) for X in ctx for Y in ctx if X <= Y]
    base = [(a, b) for a, b in base if size(b) <= 24]
    res = run([w for p in base for w in p]) if base else {}
    n = 0; T = [0, 0, 0]; und = 0; ex = None
    for a, b in base:
        if a not in res or b not in res: und += 1; continue
        n1, one, r = res[a]; n2, _, r2 = res[b]; n1 = int(n1); n2 = int(n2); D = n2 - n1; one = one == '1'
        s = 1 if one else n1; s2 = 1 if one else n2; n += 1; bad = [0, 0, 0]
        for x in range(n1):
            for y in range(s):
                if r[x * s + y] != '1': continue
                for k, P, Q in ((0, [x], [y]), (1, [x, x + D], [y, y + D]), (2, range(x, x + D + 1), range(y, y + D + 1))):
                    if all(r2[u * s2 + (0 if one else v)] == '0' for u in P for v in Q):
                        bad[k] = 1
                        if k == 2 and (ex is None or n1 < ex[0]): ex = (n1, a, b, (x, y))
        T = [t + x for t, x in zip(T, bad)]
    print('j=%d: %d cases (%d not finished); lose a request: same numbers %d, a or a+growth %d, anywhere in the window %d; smallest window loss %s' % ((j, n, und) + tuple(T) + (ex,)), flush=True)
