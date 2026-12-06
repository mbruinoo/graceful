"""Random test of the Spiral Lemma: for X = {0..m} minus holes (no hole between the two middle elements of X),
the step lengths of the zigzag of X are exactly {1..m} minus {|f(h)-h| : h a hole}, f = facing label."""
import random
from pump import spiral, facing
random.seed(1); tested = 0
for trial in range(20000):
    m = random.randint(4, 60); k = random.randint(0, min(8, m - 2))
    H = set(random.sample(range(1, m + 1), k)); X = [x for x in range(m + 1) if x not in H]
    sp = spiral(X)
    if len(sp) < 2 or abs(sp[-1] - sp[-2]) != 1: continue      # core hole: lemma does not apply
    steps = sorted(abs(sp[i + 1] - sp[i]) for i in range(len(sp) - 1))
    miss = sorted(set(range(1, m + 1)) - set(steps))
    pred = sorted(v[1] for v in facing(X, m, H).values())
    assert miss == pred, (m, H, miss, pred)
    assert all(sp[i] - sp[i+1] for i in range(len(sp)-1))
    tested += 1
print("Spiral Lemma confirmed on", tested, "random hole sets")
