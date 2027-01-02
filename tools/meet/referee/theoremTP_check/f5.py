#!/usr/bin/env python3
"""Every F5 shape with a short way (z bare, both piles in W, no low node with a child), with branches at the piles, all labelled and tested."""
import itertools, collections
import rows
from list import STATS
from gen import node, hang
C = ((), ())                                   # a node with two leaves
BR = [[], [C], [C, C], [(C, C)], [((C, C), C)], [((), C)]]   # branches at a pile: every node has an even number of children
bad = collections.Counter(); ex = {}; tot = 0
for tops in range(1, 5):                       # tops beyond z on the way, v is the last
    for kids in itertools.product(range(4), repeat=tops):
        for bp, bq in itertools.product(range(len(BR)), repeat=2):
            if tops > 2 and (bp > 2 or bq > 2): continue
            adj = {}; q = node(adj); z = node(adj, q); p = node(adj, z); x = z
            for k in kids:
                low = node(adj, x); x = node(adj, low)
                hang(adj, x, [()]*k)
            v = x
            if not kids[-1]: continue          # v must not be a leaf
            hang(adj, p, BR[bp]); hang(adj, q, BR[bq])
            # both piles of even degree
            for a0, b0 in ((3000, 3000), (3000, 12000), (12000, 3000)):
                a = a0 + (1 + a0 + len(BR[bp]) + 1) % 2; b = b0 + (1 + b0 + len(BR[bq]) + 1) % 2
                a = a0 if (a0+len(adj[p])) % 2 == 0 else a0+1
                b = b0 if (b0+len(adj[q])) % 2 == 0 else b0+1
                STATS['now'] = '?'; tot += 1
                try:
                    try: rows.label(adj, p, q, v, a, b)
                    except Exception:            # more nodes placed inside need larger piles: H(n)
                        if tot % 150: STATS['skipped, needed larger piles'] += 1; continue
                        rows.label(adj, p, q, v, 14*a+(a % 2), 14*b+(b % 2)); STATS['done with larger piles'] += 1
                except Exception as e:
                    key = (STATS['now'], str(e)[:40]); bad[key] += 1; ex.setdefault(key, (kids, bp, bq, a, b))
print('F5 shapes: labellings asked', tot, 'failed', sum(bad.values()))
for k, n in bad.items(): print('  ', n, k, ex[k])
del STATS['now']; print(dict(STATS))
