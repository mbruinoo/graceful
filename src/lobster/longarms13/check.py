# every root place of N, from LOW to |N| - LOW, for random sizes; and controls.  usage: python3 check.py
import random, collections, sys
from fractions import Fraction as Q
from rows import *
LOW = 20*WB
def places(X, Y, S, rng, n):
    total = X + Y + WB + S + W
    special = [S, 2*S, X - Y, Y - S, Y, Y + S, 2*Y, X - S, X, X + S, X + Y - S, X + Y, total/2]
    out = [p + d for p in special for d in (-3*S//2, -30, -1, 1, 30, 3*S//2)]
    out += [LOW, total - LOW] + [rng.randrange(int(LOW), int(total - LOW)) + Q(1, 7) for _ in range(n)]
    return [Q(z) for z in out if LOW <= z <= total - LOW]
def sizes(rng):
    S = rng.randrange(2000, 6000)
    while True:
        Y = rng.randrange(8*S, rng.choice((20, 100, 1000))*S); D = rng.randrange(2*S + 200, Y - 2*S - 200)
        return Y + D, Y, S
def run(trees, seed, pick, use_inside=True, label=''):
    rng = random.Random(seed); asked = built = bad = 0; rows = collections.Counter(); worst = 0
    for i in range(trees):
        X, Y, S = pick(rng); miss = []
        for z in places(X, Y, S, rng, 40):
            r = N(X, Y, S, z, use_inside); asked += 1
            if r: built += 1; rows[r[0]] += 1
            else: miss.append(z)
        bad += bool(miss); worst = max(worst, float((X + Y)/S))
        if miss and i < 2 and not label: print('  missed, X=%d Y=%d S=%d:' % (X, Y, S), [int(z) for z in miss[:8]])
    print('%s%d trees, %d of %d places built; trees with a missed place: %d; largest |B|/|S| %.0f; rows %s' %
          (label, trees, built, asked, bad, worst, dict(rows)), flush=True)
if __name__ == '__main__':
    run(60, 1, sizes)
    def equal(rng):
        S = rng.randrange(2000, 6000); Y = rng.randrange(8*S, 100*S); return Y + rng.randrange(0, S//2), Y, S
    def wide(rng):
        S = rng.randrange(2000, 6000); Y = rng.randrange(8*S, 30*S); return rng.randrange(4*Y, 6*Y), Y, S
    run(20, 2, equal, label='CONTROL X - Y < S/2: ')
    run(20, 3, wide, label='CONTROL X > 4 Y: ')
    run(20, 1, sizes, use_inside=False, label='CONTROL without the new order: ')
