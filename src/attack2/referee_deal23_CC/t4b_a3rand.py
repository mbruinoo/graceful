# structured random vectors for Theorem A3 (multiplicity patterns built to satisfy the hypotheses)
from t4_rules import *
random.seed(11)
cnt = 0; fails = []
for _ in range(400):
    J = random.choice((4, 5, 6, 7))
    while True:
        # random composition of J into multiplicities
        parts = []; left = J
        while left:
            x = random.randint(1, left); parts.append(x); left -= x
        if J in (4, 6) and all(p % 2 == 0 for p in parts): break
        if J == 5 and sum(p % 2 for p in parts) == 1: break
        if J == 7 and parts[0] % 2 == 1 and all(p % 2 == 0 for p in parts[1:]): break
    vals = sorted(random.sample(range(2, 61), len(parts)), reverse=True)
    v = sum(([a] * p for a, p in zip(vals, parts)), [])
    assert a3_ok(J, v)
    r = a3(J, v); cnt += 1
    if r: fails.append((J, v, r))
print('Theorem A3 structured random, sizes 2..60:', cnt, 'failures', fails[:3])
