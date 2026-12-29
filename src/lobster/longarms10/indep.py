# indep.py: adversary whose two branches come from INDEPENDENT lineages (no shared ancestors), all of equal length.
from pos import *
import random, sys, time
L = 10**15; D = 1.9/3.9
def run(q, r, mirror, H, k, seed):
    ws = [0] + [int(r*L*q**(h-1)) for h in range(1, H+1)]; mu = ws[H]//20 + 1
    above = [sum(ws[h+1:H+1]) for h in range(H+1)]
    rng = random.Random(seed)
    def share(N, h):
        a = pos(N, mu+above[h], mu, {}, mirror); return (N.size - sum(y-x for x, y in a))/N.size
    def best(h):
        if h == 1:
            c = [J(Leaf(L-d), Leaf(L+d), ws[1]) for d in (int(L*D*rng.random()) for _ in range(3*k))]
        else:
            A = best(h-1); B = best(h-1); c = [J(X, Y, ws[h]) for X in A for Y in B]
        sc = sorted(((share(N, h), rng.random(), N) for N in c), key=lambda t: -t[0])
        if h == H: run.top = sc[0][0]
        return [t[2] for t in sc[:k]]
    best(H); return run.top
if __name__ == '__main__':
    for q in (1/3, 1/8):
        for mirror in (False, True):
            for H in range(1, 9):
                t = time.time(); s = run(q, .002, mirror, H, 4, 1)
                print('q %.3f mirror %d height %d: worst share %.4f (%.1f x w/end stretch)  %.0fs' % (q, mirror, H, s, s/.002, time.time()-t), flush=True)
                if time.time()-t > 60: break
