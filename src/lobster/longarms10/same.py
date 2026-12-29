# same.py: adversary.  All candidates of one height have EXACTLY the same length, so every join is between equal
# branches; level 1 = two end stretches l-d, l+d with many d.  Greedy: keep the joins that lose most.
from pos import *
import random, sys
L = 10**15
def run(q, r, mirror, seed, H=7, pool=150, keep=12, D=1.9/3.9):
    rng = random.Random(seed)
    ws = [0] + [int(r*L*q**(h-1)) for h in range(1, H+1)]; mu = ws[H]//20 + 1
    above = [sum(ws[h+1:H+1]) for h in range(H+1)]
    P = []
    for d in [0] + [int(L*D*k/10) for k in range(1, 11)] + [int(L*D*rng.random()) for _ in range(40)]:
        P.append(J(Leaf(L-d), Leaf(L+d), ws[1]))
    out = []
    for h in range(1, H+1):
        if h > 1: P = [J(*p, ws[h]) for p in pairs]
        sc = []
        for N in P:
            a = pos(N, mu + above[h], mu, {}, mirror)
            sc.append(((N.size - sum(y-x for x, y in a))/N.size, rng.random(), N))
        sc.sort(key=lambda t: -t[0]); best = [t[2] for t in sc[:keep]]
        out.append('h%d %.4f' % (h, sc[0][0]))
        pairs = [(X, Y) for i, X in enumerate(best) for Y in best[i:]]
        rng.shuffle(pairs); pairs = pairs[:pool]
    return out
if __name__ == '__main__':
    for q, r, H in ((1/3, .002, 7), (1/8, .002, 7), (1/8, .01, 7)):
        for mirror in (False, True):
            print('q %.3f w %g mirror %d: worst share lost by height' % (q, r, mirror), *run(q, r, mirror, 1, H), flush=True)
