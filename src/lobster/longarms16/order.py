# LONG_ARMS_16.md section 5: do the sizes have to grow downward?  Two lopsided junctions over (X, Y): lower S fixed,
# upper S smaller than, equal to, or bigger than it.
import random
from chain import *
U = 20000000; E = Leaf
for label, up, low in (('upper = lower/8', U//320, U//40), ('upper = lower', U//40, U//40), ('upper = 4 lower', U//10, U//40)):
    N = J(E(up), J(E(low), J(E(U), E(U*7//10), 64), 8), 1); rng = random.Random(1); miss = []
    for _ in range(300):
        z = Q(rng.randrange(1, int(N.size)*7), 7)
        if first(N, z) is None: miss.append(round(float(z/N.size), 3))
    print('%s: %d of 300 places built; missed at %s' % (label, 300 - len(miss), sorted(miss)[:6]), flush=True)
