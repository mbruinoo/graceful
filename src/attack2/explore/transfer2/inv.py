"""T1: do (i), (ii), (iii) hold at every stage / sub-step of random chains?
usage: python3 inv.py NTREES NV SEED [sub]"""
import sys, random
from collections import Counter
from chain import random_chain, stages, check
N, NV, seed = map(int, sys.argv[1:4]); sub = len(sys.argv) > 4
rng = random.Random(seed); c = Counter(); shown = 0
for t in range(N):
    n, S, sv, kept, strats, beta = random_chain(rng, NV)
    for tag, la in stages(n, S, sv, kept, rng, sub):
        res = check(la)
        key = tag[0] + ':' + ''.join(k for k in ('i', 'ii', 'iii') if not res[k]) if not all(res.values()) else tag[0] + ':ok'
        c[key] += 1
        if not all(res.values()) and shown < 3:
            shown += 1
            print('FAIL', res, 'n', n, 'sv', sv, 'beta', beta, 'strats', strats, 'tag', tag)
print('NV', NV, dict(c))
