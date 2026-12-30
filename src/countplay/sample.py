"""Positions met in random play that never enters a dead position, with exact F. python3 sample.py n games out.pkl"""
import sys, random, pickle, time
from common import *

n, games, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rng = random.Random(1000 + n)
rows, t0 = [], time.time()
for g in range(games):
    adj = random_tree(n, rng)
    t = Tree(adj)
    pos = start(t, rng.randrange(n))
    got = []
    while pos[1]:
        got.append(pos)
        ms = [p for p, _ in moves(t, n, pos) if not is_dead(n, p)]
        if not ms:
            break
        pos = rng.choice(ms)
    F = exact(n, [text(t, p) for p in got])
    rows.append((adj, got, F))
pickle.dump(rows, open(out, "wb"))
N = sum(len(r[1]) for r in rows)
print(n, games, "positions", N, "F=0", round(sum(f == 0 for r in rows for f in r[2]) / N, 3), "max F", max(max(r[2]) for r in rows), int(time.time() - t0), "s")
