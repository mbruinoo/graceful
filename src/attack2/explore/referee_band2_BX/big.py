import random
from replay import build
rng = random.Random(99)
for s in ([rng.randint(1,30) for _ in range(150)], [2*rng.randint(1,15) for _ in range(151)], [2*rng.randint(1,15) for _ in range(149)], [2*rng.randint(0,15)+1 for _ in range(120)]):
    w,P,info = build(rng.randint(1,3), s, rng, rng.randint(0,1), rng.randint(0,1))
    print(len(s), 'm =', len(P.edges), info['kappa'], info['gadget'] is not None, 'ok')
