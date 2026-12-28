#!/usr/bin/env python3
# grow.py: add two bare leaves to a node that already has c, the rest of the lobster growing: smallest failures per c.
import os, subprocess, itertools
here = os.path.dirname(os.path.abspath(__file__))
def run(ws):
    out = subprocess.run([os.path.join(here, 'met'), '2000000'], input='\n'.join(ws) + '\n', capture_output=True, text=True).stdout
    return {l.split()[0]: l.split()[1:] for l in out.splitlines()}
R = ['1', '2', '11', '12', '22', '111', '1111', '222', '33', '2222', '44', '11111', '333']
rows = []
for c in [int(x) for x in os.environ.get("CS", "3,5,7,9").split(",")]:
    Z = '0' * c
    pairs = [((Z, X), (Z + '00', X)) for X in R] + [((X, Z, Y), (X, Z + '00', Y)) for X in R for Y in R if X <= Y]
    pairs = [p for p in pairs if sum(1 + sum(int(d) + 1 for d in L) for L in p[1]) <= int(os.environ.get("MAXN", "30"))]
    res = run(sorted({'|'.join(w) for p in pairs for w in p}))
    n = bad = und = 0; worst = None
    for W, V in pairs:
        n1, A, B, one, r = res['|'.join(W)]; n2, A2, B2, o2, r2 = res['|'.join(V)]
        if '1' not in r: continue
        A, B, A2, B2 = map(int, (A, B, A2, B2)); n += 1; und += '?' in r + r2; lost = []
        for p in range(A):
            for q in range(B):
                if r[p * B + q] == '1' and all(r2[x * B2 + y] in '0x' for x in range(p, p + A2 - A + 1) for y in range(q, q + B2 - B + 1)): lost.append((p, q))   # budget-outs never count
        if lost:
            bad += 1
            if worst is None or int(n1) < worst[0]: worst = (int(n1), '|'.join(W), lost[:3])
    print('c=%d cases %d, lose a request even with any shift %d, undecided rows %d, smallest' % (c, n, bad, und), worst)
