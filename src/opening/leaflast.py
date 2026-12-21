# leaflast.py CLASS N [RULE]: leaf-adding form. For every tree on N dots and every leaf x (one per automorphism orbit):
# is there a chain of the class whose last move adds x alone or in a two-leaf move ("lastleaf=x", src/bigbuild/rules.h),
# with every line satisfying RULE (e.g. opening=N:maxend)?  Prints the counts and the first failures.
import sys, subprocess
cls, n = sys.argv[1], int(sys.argv[2]); rule = sys.argv[3] if len(sys.argv) > 3 else ''
def canon(adj, c, p): return '(' + ''.join(sorted(canon(adj, y, c) for y in adj[c] if y != p)) + ')'
jobs = []
for ln in open(f'out/trees{n}.txt'):
    E = [tuple(map(int, e.split('-'))) for e in ln.split()]
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    seen = set()
    for x in range(n):
        if len(adj[x]) != 1: continue
        k = canon(adj, x, -1)
        if k in seen: continue
        seen.add(k); jobs.append((ln.strip(), x))
fails = []; tot = 0
# one process per (tree, leaf): the rule names the leaf
for t, x in jobs:
    r = (rule + ',' if rule else '') + f'lastleaf={x}'
    out = subprocess.run(['./op', cls, '--exhaust', '--cap', '600', '--rule', r], input=t + '\n', capture_output=True, text=True).stdout
    tot += 1
    if 'FOUND' not in out: fails.append((t, x, out.split()[5] if out else '?'))
print(f"{cls} n={n} rule={rule or 'none'}: (tree, leaf) pairs {tot}, without a chain {len(fails)}")
for f in fails[:4]: print("  ", f)
