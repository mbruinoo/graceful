# add.py: is the lost length additive?  lost(root)/(number of end stretches * lowest w), random skeletons, by height
from pos import *
import random, time, sys
def leaves(N): return 1 if N.h == 0 else leaves(N.kids[0]) + leaves(N.kids[1])
def build(h, rng, ws, sz, full):
    if h == 0: return Leaf(sz(rng))
    while True:
        X = build(h-1, rng, ws, sz, full); Y = build(h-1 if full else rng.randrange(max(0, h-2), h), rng, ws, sz, full)
        if max(X.size, Y.size) <= 2.9*min(X.size, Y.size): return J(X, Y, ws[h])
L = 10**15
kinds = {'equal': lambda r: L, 'two': lambda r: r.choice((L, 2*L)), 'rand': lambda r: r.randrange(L, 2*L)}
if __name__ == '__main__':
    for q in (1/3, 1/8):
        for r in (0.01, 0.05):
            for name, sz in kinds.items():
                for mirror in (False, True):
                    row = []
                    for H in (1, 2, 3, 4, 6, 8, 10):
                        rng = random.Random(5); worst = 0; frac = 1; t0 = time.time()
                        for trial in range(40):
                            ws = [0] + [int(r*L*q**(h-1)) for h in range(1, H+1)]
                            N = build(H, rng, ws, sz, name == 'equal' or trial % 2 == 0)
                            a = pos(N, ws[H]//20+1, ws[H]//20+1, {}, mirror)
                            lost = N.size - sum(y-x for x, y in a)
                            worst = max(worst, lost/(leaves(N)*ws[1])); frac = min(frac, 1-lost/N.size)
                            if time.time()-t0 > 8: break
                        row.append('h%d %.2f(%.2f)' % (H, worst, frac))
                    print('q %.3f w %g %-5s mirror %d : %s' % (q, r, name, mirror, ' '.join(row)), flush=True)
