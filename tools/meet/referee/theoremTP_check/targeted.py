#!/usr/bin/env python3
"""(1) C3, P odd, one bare arm node, D = 4, with an awkward low node at -j (j = 2, 3, 4, 5, 6): the constant 1 and section 4.
(2) C3, P even, both children of s have a left-over while the single plain 1 sits at s1."""
import itertools, collections
import rows
from list import STATS
from gen import node, hang
P2 = ((),); U1 = (P2,)
bad = collections.Counter(); tot = 0; ex = {}
def ask(name, adj, p, q, v):
    global tot
    for a, b in [(5000, 5000), (5001, 5000), (5000, 5001), (5001, 5001), (5001, 15000), (15000, 5002)]:
        tot += 1; STATS['now'] = '?'
        try: rows.label(adj, p, q, v, a, b)
        except Exception as e: bad[(name, STATS['now'], str(e)[:40])] += 1; ex.setdefault((name, STATS['now'], str(e)[:40]), (a, b))
for j in (2, 3, 4, 5, 6):
    for extra in itertools.product(range(3), repeat=2):
        adj = {}; q = node(adj); m = node(adj, q); s = node(adj, m); m2 = node(adj, s); p = node(adj, m2)
        x = s
        for k in range(2, j+1):
            t = node(adj, x); x = node(adj, t)          # x is the low node -k
        hang(adj, x, [P2])                              # a left-over 2 there
        hang(adj, s, [[], [()], [P2]][extra[0]]); hang(adj, p, [[], [U1], [P2, P2]][extra[1]] if extra[1] != 1 else [((), ())])
        if len(adj[x]) < 2: continue
        ask('one arm, j=%d' % j, adj, p, q, x)
for tops in (0, 1):
    for arm in (1, 2, 3):
        adj = {}; q = node(adj); x = q
        for k in range(1 if tops else 2): x = node(adj, x)
        s = x; y = s
        for k in range(arm): y = node(adj, y)
        p = node(adj, y)
        hang(adj, s, [U1, U1]); hang(adj, adj[s][1] if False else (s+1), [()])   # s1 = s+1 has one leaf
        ask('push child with left-over, arm %d, s level %d' % (arm, 1 if tops else 2), adj, p, q, s)
print('asked', tot, 'failed', sum(bad.values()))
for k, n in bad.items(): print('  ', n, k, ex[k])
del STATS['now']; print({k: STATS[k] for k in sorted(STATS)})
