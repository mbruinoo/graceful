"""How large does error/T really get when B = 0 (a path at the root, then regular classes)?  Hill climb.  python3 climb.py > climb.out"""
import random, time
from check import plan
def run(c, spec):
    par = [None]+list(range(c-1)); classes = [list(range(c))]; po = [None]
    for p, m in spec:
        new = []
        for x in classes[p]:
            for _ in range(m): par.append(x); new.append(len(par)-1)
        classes.append(new); po.append(p)
        if len(par) > 1500: return 0, 0
    f = plan(par, classes, ['P']+['R']*len(spec), po)
    lab = f['lab']; d = sorted(abs(lab[v]-lab[par[v]]) for v in range(1, len(par)))
    return max((abs(x-k) for k, x in enumerate(d, 1)), default=0), len(classes)
best = {}; rng = random.Random(5); t0 = time.time()
while time.time()-t0 < 150:
    k = rng.randrange(1, 12); c = rng.randrange(1, 12)
    spec = [(rng.randrange(i+1), rng.choice((1, 1, 1, 2, 3, 3, 5, 7))) for i in range(k)]
    e, T = run(c, spec)
    for _ in range(150):
        s2 = list(spec); i = rng.randrange(k); s2[i] = (rng.randrange(i+1), rng.choice((1, 1, 2, 3, 4, 5, 7, 9, 15))); c2 = rng.choice((c, c, rng.randrange(1, 14)))
        e2, T2 = run(c2, s2)
        if T2 and e2 >= e: e, spec, c, T = e2, s2, c2, T2
        if time.time()-t0 > 150: break
    if T and e > best.get(T, (0,))[0]: best[T] = (e, c, spec)
for T in sorted(best): print(f"T={T:2d} largest error found {best[T][0]:3d}  per class {best[T][0]/T:.2f}   root path {best[T][1]}, (parent, m) {best[T][2]}")
