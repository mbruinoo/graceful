# how small may S be, in units of the parent stretch w = 1 (B's parent stretch is 4)
import random
from rows import *
from check import places
for S in (8, 12, 20, 40, 100, 1000):
    rng = random.Random(S); Y = max(400, 20*S); X = Y + Y//3
    total = X + Y + WB + S + W; B = X + Y + WB
    zs = [z for z in places(X, Y, S, rng, 150) if abs(z - B) > 8 and abs(z - (B - S)) > 3]
    miss = [z for z in zs if not N(X, Y, S, z)]
    print('S = %d w, X = %d, Y = %d, |B|/S = %.0f: %d of %d places outside the two windows built; missed %s' %
          (S, X, Y, B/S, len(zs) - len(miss), len(zs), [float(z) for z in miss[:5]]), flush=True)
