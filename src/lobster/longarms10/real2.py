# real2.py: LONG_ARMS_11.md: page six's program (exact free points) on trees with nearly equal junctions.
import random
from fractions import Fraction as Q
from real import ride, conv
from check2 import make, W
for H in (2, 3, 4):
    for kind in ('F', 'N'):
        rng = random.Random(7*H); unit = 4**(H-1) * 1000; ok = n = 0
        for t in range(8):
            N = None
            while N is None: N = make(H, kind, rng.uniform(900, 1100)*W*2.2**H, rng, H, None)
            T = conv(N, unit); memo = {}; mid = T.size/2
            for i in range(20):
                z = Q(rng.randrange(5*unit, int(T.size) - 5*unit))
                if kind == 'N' and abs(z - mid) <= 11*unit: continue
                Ss = ride.build(T, z, memo); n += 1; ok += bool(Ss) and bool(ride.check(Ss[0]))
        print('height %d, root of kind %s: built %d of %d asked positions' % (H, kind, ok, n), flush=True)
