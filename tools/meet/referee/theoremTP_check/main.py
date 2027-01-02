#!/usr/bin/env python3
"""usage: main.py all n [step offset] | main.py random n trees seed"""
import sys, random, collections, networkx as nx, time
import rows
from list import STATS, Fail

def cases(n):
    for G in nx.nonisomorphic_trees(n):
        adj = {x: sorted(G[x]) for x in G}
        yield from places(adj)
def places(adj):
    ns = sorted(adj)
    for p in ns:
        for q in ns:
            if p >= q: continue
            if any(len(adj[x]) == 1 and x not in (p, q) for h in (p, q) for x in adj[h]): continue
            for v in ns:
                if len(adj[v]) < 2 and v not in (p, q): continue
                yield adj, p, q, v

SIZES = [(3000, 3001), (3002, 3002), (3001, 9001), (9000, 3003)]
def run(gen, step=1, offset=0):
    bad = collections.Counter(); ex = {}; tot = 0; t0 = time.time()
    for i, (adj, p, q, v) in enumerate(gen):
        if i % step != offset: continue
        a, b = SIZES[(i//step) % 4]
        if step == 1 and len(adj) <= 5: szs = SIZES
        else: szs = [(a, b)]
        for a, b in szs:
            tot += 1; STATS['now'] = '?'
            try: rows.label(adj, p, q, v, a, b)
            except Exception as e:
                key = (STATS['now'], type(e).__name__, str(e)[:40]); bad[key] += 1
                ex.setdefault(key, (adj, p, q, v, a, b))
        if time.time()-t0 > 3000: print('TIME, stopped at', i); break
    print('labellings asked', tot, 'failed', sum(bad.values()))
    for k, n in sorted(bad.items()): print('  ', n, k, ex[k])
    del STATS['now']
    print({k: STATS[k] for k in sorted(STATS)})

if __name__ == '__main__':
    if sys.argv[1] == 'all':
        n = int(sys.argv[2]); step = int(sys.argv[3]) if len(sys.argv) > 3 else 1; off = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        run(cases(n), step, off)
    else:
        n, trees, seed = map(int, sys.argv[2:5]); rnd = random.Random(seed)
        def gen():
            done = 0
            while done < trees:
                m = rnd.randint(max(3, n//2), n)
                adj = {0: []}
                for x in range(1, m):
                    y = x-1 if rnd.random() < 0.4 else rnd.randrange(x); adj[x] = [y]; adj[y].append(x)
                pl = list(places(adj))
                if pl: done += 1; yield rnd.choice(pl)
        run(gen())
