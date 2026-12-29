# adv.py: search for trees where the lost length is large. Greedy: keep, at each height, the joins with the largest
# lost/(end stretches * lowest w) and lost/size; build the next height from them.  usage: python3 adv.py q r mirror seed
from pos import *
from add import leaves
import random, sys, time
L = 10**15
def run(q, r, mirror, seed, H=9, pool=60, keep=16):
    rng = random.Random(seed)
    ws = [0] + [int(r*L*q**(h-1)) for h in range(1, H+1)]
    # the margin is that of the final height H, the same for every candidate
    mu = ws[H]//20 + 1
    above = [sum(ws[h+1:H+1]) for h in range(H+1)]
    P = [Leaf(rng.randrange(L, 3*L)) for _ in range(keep)] + [Leaf(L)]*2
    out = []
    for h in range(1, H+1):
        c = []
        for _ in range(pool):
            X, Y = rng.choice(P), rng.choice(P if h < 3 else P)
            if max(X.size, Y.size) > 2.9*min(X.size, Y.size): continue
            N = J(X, Y, ws[h])
            a = pos(N, mu + above[h], mu, {}, mirror)
            lost = N.size - sum(y-x for x, y in a)
            c.append((lost/N.size, lost/(leaves(N)*ws[1]), rng.random(), N))
        c.sort(key=lambda t: -t[0])
        P = [t[3] for t in c[:keep//2]]
        P += [t[3] for t in sorted(c, key=lambda t: -t[1])[:keep//2]]
        out.append('h%d %.3f/%.1f' % (h, c[0][0], max(t[1] for t in c)))
        if leaves(P[0]) > 600: break
    return out
if __name__ == '__main__':
    for q, r in ((1/3, .01), (1/8, .01), (1/8, .002)):
        for mirror in (False, True):
            for seed in (1, 2):
                print('q %.3f w %g mirror %d seed %d (worst share lost / worst per end stretch):' % (q, r, mirror, seed), *run(q, r, mirror, seed), flush=True)
