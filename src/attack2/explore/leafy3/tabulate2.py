# Finer features: for each skeleton branch vertex v (skeleton degree >= 3): beta_v (own leaves) and
# the leaf counts of its skeleton neighbours.  Tabulate runs against min beta_v over branch vertices,
# and test candidate rules.
import sys
from collections import Counter, defaultdict
from lib3 import nbrs, features
def branchinfo(n, E):
    nb = nbrs(n, E); core = [v for v in range(n) if len(nb[v]) > 1]; cs = set(core)
    lf = {v: sum(1 for w in nb[v] if len(nb[w]) == 1) for v in core}
    out = []
    for v in core:
        sk = [w for w in nb[v] if w in cs]
        if len(sk) >= 3: out.append((lf[v], sorted(lf[w] for w in sk)))
    return out
rows = []
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    inp = {l.split()[0]: [tuple(map(int, x.split('-'))) for x in l.split()[1:]] for l in open(f'leafy_{n}.txt')}
    for l in open(f'cv{n}.out'):
        f = l.split(); runs = int(f[1][5:].split('(')[0]); E = inp[f[0]]
        rows.append((n, runs, branchinfo(n, E), f[0]))
T = defaultdict(Counter)
for n, runs, B, t in rows:
    if B: T[min(b for b, _ in B)][runs] += 1
print('min own-leaf count over skeleton branch vertices -> runs'); [print('  ', k, dict(T[k])) for k in sorted(T)]
# rule: every branch vertex v has a skeleton neighbour with <= 2 beta_v + 1 leaves
T2 = defaultdict(Counter)
for n, runs, B, t in rows:
    if not B: continue
    ok = all(min(s) <= 2 * b + 1 for b, s in B)
    T2[ok][runs] += 1
print('rule "every branch vertex has a skeleton neighbour with <= 2 beta_v + 1 leaves" -> runs'); [print('  ', k, dict(T2[k])) for k in T2]
# rule: some branch vertex with beta_v = 1 and at least three skeleton neighbours with >= 3 leaves
T3 = defaultdict(Counter)
for n, runs, B, t in rows:
    if not B: continue
    bad = any(b <= 2 and sum(1 for x in s if x >= 2 * b + 1) >= 3 for b, s in B)
    T3[bad][runs] += 1
print('rule "some branch vertex v with beta_v <= 2 has >= 3 skeleton neighbours with >= 2 beta_v + 1 leaves" -> runs'); [print('  ', k, dict(T3[k])) for k in T3]
print('two-run trees with no branch vertex of beta_v = 1:')
for n, runs, B, t in rows:
    if runs >= 2 and all(b > 1 for b, _ in B): print('  ', n, runs, B, t)
