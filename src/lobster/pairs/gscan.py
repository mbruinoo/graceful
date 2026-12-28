#!/usr/bin/env python3
# gscan.py N: the pair rules for graceful requests (a,b) = numbers of the first and last spine node, words of 1..3 spine nodes to N nodes.
import os, subprocess, collections, sys
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, 'scan.py')).read().split("if __name__")[0])
cache = os.environ.get('PAIRS_CACHE', '/tmp/pairs'); gf = os.path.join(cache, 'gmet.tsv'); G = {}
if os.path.exists(gf):
    for l in open(gf):
        w, n, one, r = l.split(); G[w] = (int(n), int(one), r)
use = [c for c in cases if c[0].startswith(('add2', 'leaf2')) and sum(size(x) for x in c[4]) <= N + 6]
def gsolve(ws):
    need = sorted({w for w in ws if w not in G})
    for i in range(0, len(need), 2000):
        out = subprocess.run([os.path.join(here, 'gmet'), '1000000'], input='\n'.join(need[i:i + 2000]) + '\n', capture_output=True, text=True, check=True).stdout
        with open(gf, 'a') as f:
            for l in out.splitlines():
                w, n, one, r = l.split(); G[w] = (int(n), int(one), r); f.write(l + '\n')
gsolve([word(c[2]) for c in use]); gsolve([word(c[4]) for c in use])
T = collections.defaultdict(collections.Counter); ex = {}
for name, c, W, i, V in use:
    n, one, r = G[word(W)]; n2, o2, r2 = G[word(V)]; D = n2 - n; bad = collections.Counter(); req = 0
    for a in range(n):
        for b in range(1 if one else n):
            if r[a * (1 if one else n) + b] != '1': continue
            for k, P, Q in (('same', [a], [b]), ('two', [a, a + D], [b, b + D]), ('window', range(a, a + D + 1), range(b, b + D + 1))):
                if all(r2[x * (1 if one else n2) + (0 if one else y)] == '0' for x in P for y in ([0] if one else Q)):
                    bad[k] += 1
                    if k == 'window': ex.setdefault((name, min(c, 3)), []).append((n2, word(W), word(V), (a, b)))
    t = T[(name, min(c, 3))]; t['cases'] += 1
    for k in bad: t[k] += 1
und = sum('?' in v[2] for v in G.values())
print('N=%d cases=%d trees with an undecided request=%d' % (N, len(use), und))
print('rule    already cases lose_same lose_two lose_window   smallest window loss')
for k in sorted(T):
    t = T[k]; e = min(ex[k]) if k in ex else ''
    print('%-9s%d %7d %9d %8d %11d   %s' % (k + (t['cases'], t['same'], t['two'], t['window'], e)))
