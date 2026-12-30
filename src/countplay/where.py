"""Where does a player lose? Exact F for every move on its own path. python3 where.py player n..."""
import sys, random, json, math
import numpy as np
from common import *
from play_count import PLAYERS, play

name = sys.argv[1]
for n in map(int, sys.argv[2:]):
    rng = random.Random(1)
    good, made, lost_at, starts = [0] * n, [0] * n, [], 0
    for kind, trees in test_trees(n, 100 if n <= 18 else 40):
        for t in trees:
            won, trail, root = play(PLAYERS[name], t, n, None, rng)
            F = exact(n, [text(t, p) for p, _ in trail])
            if F[0] == 0:
                starts += 1
                lost_at.append(0)
                continue
            for i in range(1, len(trail)):
                made[i] += 1
                good[i] += F[i] > 0
                if F[i] == 0:
                    lost_at.append(i)
                    break
    print(name, n, "lost at the start", starts, "median losing move", float(np.median(lost_at)) if lost_at else None,
          "share keeping the win by move", [round(g / m, 2) if m else None for g, m in zip(good[1:], made[1:])])
