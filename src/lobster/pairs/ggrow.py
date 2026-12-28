#!/usr/bin/env python3
# ggrow.py: see below
import os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
def run(ws):
    out = subprocess.run(['timeout', '1500', os.path.join(here, 'gmet'), '300000'], input='\n'.join(ws) + '\n', capture_output=True, text=True).stdout
    return {l.split()[0]: l.split()[1:] for l in out.splitlines()}
# graceful form of grow.py: same families, requests = numbers of the two spine ends; a loss = every (a+x, b+y), 0 <= x, y <= growth, impossible
R = ['1', '2', '11', '12', '22', '111', '222', '33']
for c in [int(x) for x in os.environ.get("CS", "3,5,7").split(",")]:
    Z = '0' * c
    pairs = [((Z, X), (Z + '00', X)) for X in R] + [((X, Z, Y), (X, Z + '00', Y)) for X in R for Y in R if X <= Y]
    pairs = [p for p in pairs if sum(1 + sum(int(d) + 1 for d in L) for L in p[1]) <= int(os.environ.get("MAXN", "23"))]
    res = run(sorted({'|'.join(w) for p in pairs for w in p}))
    n = bad = 0; worst = None
    for W, V in pairs:
        if '|'.join(W) not in res or '|'.join(V) not in res: continue
        n1, one, r = res['|'.join(W)]; n2, o2, r2 = res['|'.join(V)]; n1 = int(n1); n2 = int(n2); D = n2 - n1; n += 1
        lost = [(a, b) for a in range(n1) for b in range(n1) if r[a * n1 + b] == '1' and all(r2[x * n2 + y] == '0' for x in range(a, a + D + 1) for y in range(b, b + D + 1))]
        if lost:
            bad += 1
            if worst is None or n1 < worst[0]: worst = (n1, '|'.join(W), lost[:3])
    print('c=%d cases %d, lose a graceful request even with any shift %d, smallest' % (c, n, bad), worst, flush=True)
