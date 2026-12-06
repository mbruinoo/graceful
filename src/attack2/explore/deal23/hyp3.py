# Random test of Conjecture IS: sum 0 and (support + {0}) an interval  =>  jump multiset.
import random
from jump import is_jump
rnd = random.Random(7); n = fails = 0
for trial in range(3000):
    a, b = rnd.randint(1, 6), rnd.randint(1, 6)
    X = [v for v in range(-a, b + 1) if v] + ([0] if rnd.random() < 0.5 else [])
    for _ in range(rnd.randint(0, 30)): X.append(rnd.randint(-a, b))
    s = sum(X)                       # repair the sum with values inside the range
    while s != 0:
        v = max(-a, min(b, -s)) if rnd.random() < 0.5 else (-1 if s > 0 else 1)
        X.append(v); s += v
    n += 1
    if not is_jump(X): fails += 1; print("FAIL", sorted(X))
print("random IS multisets", n, "failures", fails)
