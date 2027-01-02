#!/usr/bin/env python3
"""Every instance that did not come out in the seeded runs of gen.py, again with larger piles (H grows with the number of nodes
placed inside a stretch). Prints, per run, how many needed which factor and what is left. usage: again.py mode trees seed [scale] ..."""
import sys, random, collections
import rows, gen
from list import STATS

def run(mode, trees, seed, scale):
    rnd = random.Random(seed); done = 0; res = collections.Counter()
    while done < trees:
        c = gen.make(mode, rnd)
        if not c: continue
        adj, p, q, v = c
        if len(adj) > (40 if mode == 'case2' else 20): continue
        done += 1
        a = scale+rnd.randrange(8); b = scale*rnd.choice([1, 1, 3])+rnd.randrange(8)
        if rnd.random() < 0.5: a, b = b, a
        for mult in (1, 8, 40, 200, 1000):
            STATS['now'] = '?'
            try: rows.label(adj, p, q, v, a*mult, b*mult); break
            except Exception as e: last = (STATS['now'], str(e)[:30])
        else: res[('LEFT', last)] += 1; continue
        if mult > 1: res[('came out with piles times', mult)] += 1
    print(mode, trees, seed, scale, dict(res))

if __name__ == '__main__':
    x = sys.argv[1:]
    while x: run(x[0], int(x[1]), int(x[2]), int(x[3])); x = x[4:]
