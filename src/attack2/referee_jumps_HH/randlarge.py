import random
from lemmaS import *
rng = random.Random(7); cnt = 0
for it in range(1500):
    M = rng.choice([1,2,3,4,5,8,13,20,31,40])
    ms = [1 + (rng.randint(0,3) if rng.random()<0.5 else 0) + (rng.randint(0,15) if rng.random()<0.1 else 0) for _ in range(M)]
    P = [v+1 for v in range(M) for _ in range(ms[v])]
    sigma = sum(P); n2 = rng.choice([0, sigma//2, rng.randint(0, sigma//2)]); n1 = sigma-2*n2
    X = P + [-1]*n1 + [-2]*n2 + [0]*rng.randint(0,3)
    rng.shuffle(X)
    for mode in ('greedy','random'):
        rho = theoremA(X, rng, mode); check(X, rho)
        check([-x for x in X], invneg(rho)); cnt += 2
print("random large ok", cnt, "max size seen ok")
