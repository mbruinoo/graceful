# flip.py: page nine's exact program plus ONE extra move: the other branch's line may be turned upside down (the free
# root then sits at |F| - x).  Share of root positions built on the adversarial trees of witness.py, by height.
# usage: python3 flip.py r H nz seconds
import sys, random, time
from fractions import Fraction as Q
from witness import search, toride
sys.path.insert(0, '../longarms6'); sys.path.insert(0, '../longarms9')
from relax import ride
plain = ride.buildfree
def turn(S):
    o = S['order']; above = {o[i]: o[i+1] for i in range(len(o)-1)}
    side = {'top': 'bot', 'bot': 'top', 'free': 'free'}
    end = lambda e: (e[0], side[e[1]], e[2])
    return {'order': o[::-1], 'ln': S['ln'], 'junction': S['junction'],
            'edges': [[above[lv], end(x), end(y)] for lv, x, y in S['edges']], 'root': S['root']}
def both(N, q, memo):
    S = plain(N, q, memo)
    if S is not None or N.kids is None: return S
    T = plain(N, N.size - q, memo)
    return turn(T) if T is not None else None
if __name__ == '__main__':
    r, H, nz, sec = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    for name, mirror, f in (('one rule', False, plain), ('with turning', True, both)):
        N = search(.125, r, H, 4, .487, mirror)[0]; T = toride(N); ride.buildfree = f
        memo = {}; rng = random.Random(3); ok = n = 0; t0 = time.time()
        for i in range(nz):
            z = T.size*Q(rng.randrange(1, 10000), 10000); ok += bool(ride.build(T, z, memo)); n += 1
            if time.time()-t0 > sec: break
        print('r %g height %d, tree bad for "%s": %d of %d positions built' % (r, H, name, ok, n), flush=True)
