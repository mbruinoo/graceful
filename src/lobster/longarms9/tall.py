# tall.py: LONG_ARMS_9.md. Heights 5 to 7, lowest parent stretches 0.1 or 0.3 of an end stretch, each stretch above
# `step` times shorter.  Random skeletons (not complete).  usage: python3 tall.py
import random
from fractions import Fraction as Q
from relax import ride, skeleton
for step in (3, 8):
    for r in (Q(1, 10), Q(3, 10)):
        for h in (5, 6, 7):
            rng = random.Random(11); ok = asked = some = 0
            for _ in range(10):
                T = skeleton(h, rng, r/step**(h-1), 1.2, False, step); memo = {}; got = 0
                for k in range(20):
                    got += bool(ride.build(T, T.size*Q(rng.randrange(1, 10000), 10000), memo))
                ok += got; asked += 20; some += got > 0
            print('step %d, lowest parent stretch %g, height %d: %.3f of root positions, %d of 10 skeletons with one' % (step, float(r), h, ok/asked, some), flush=True)
