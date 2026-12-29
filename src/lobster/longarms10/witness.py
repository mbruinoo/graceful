# witness.py: build the adversarial tree (indep.py's search), print Pos, then ask page nine's program (relax/ride: the same
# rule with the free points tracked exactly, no fixed margins) at many root positions.
# usage: python3 witness.py q r H k D mirror nz
import sys, random, time
from fractions import Fraction as Q
from pos import *
sys.path.insert(0, '../longarms6'); sys.path.insert(0, '../longarms9')
from relax import ride
L = 10**15
def search(q, r, H, k, D, mirror, seed=1):
    ws = [0] + [int(r*L*q**(h-1)) for h in range(1, H+1)]; mu = ws[H]//20 + 1
    above = [sum(ws[h+1:H+1]) for h in range(H+1)]; rng = random.Random(seed)
    def share(N, h):
        a = pos(N, mu+above[h], mu, {}, mirror); return (N.size - sum(y-x for x, y in a))/N.size
    def best(h):
        if h == 1: c = [J(Leaf(L-d), Leaf(L+d), ws[1]) for d in (int(L*D*rng.random()) for _ in range(3*k))]
        else:
            A = best(h-1); B = best(h-1); c = [J(X, Y, ws[h]) for X in A for Y in B]
        sc = sorted(((share(N, h), rng.random(), N) for N in c), key=lambda t: -t[0])
        return [t[2] for t in sc[:k]]
    N = best(H)[0]; return N, share(N, H), ws, mu
def toride(N, memo={}):
    if N.h == 0: return ride.Node(size=Q(N.size, L))
    return ride.Node(kids=(toride(N.kids[0]), toride(N.kids[1])), w=Q(N.w, L))
if __name__ == '__main__':
    q, r, H, k, D, mirror, nz = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    N, s, ws, mu = search(q, r, H, k, D, bool(mirror))
    print('q %g r %g H %d D %g mirror %d: lost share %.4f (end stretches %d)' % (q, r, H, D, mirror, s, 2**H), flush=True)
    T = toride(N); memo = {}; rng = random.Random(3); ok = n = 0; t0 = time.time()
    for i in range(nz):
        z = T.size*Q(rng.randrange(1, 10000), 10000); ok += bool(ride.build(T, z, memo)); n += 1
        if time.time()-t0 > 150: break
    print('page nine program: %d of %d root positions built' % (ok, n))
