# Count extreme situations hit: empty kept set before the last step, k=1, p=0, empty band, all-in-first.
import random, check
rng = random.Random(11)
stats = dict(empty_mid=0, k1=0, p0=0, emptyband=0, allfirst=0, inst=0, fails=0)
for it in range(3000):
    n = rng.randint(19, 299)
    p = rng.choice([0, 1, rng.randint(0, 15), (n-1)//2, (n-1)//2 - 1])
    p = min(p, (n-1)//2); d = 2*p+1; k = min(d, rng.choice([1, 2, d, rng.randint(1, d)]))
    strat = rng.choice(['none', 'all', 'half', 'prob'])
    r2 = random.Random(it)
    edges, kept = check.make_chain(n, p, k, strat, r2)
    taus = [t for t, r in kept.values()]
    stats['empty_mid'] += any(t not in taus for t in range(k-1))
    stats['k1'] += k == 1; stats['p0'] += p == 0; stats['emptyband'] += n - 2*p - 1 == 0
    stats['allfirst'] += (len(kept) > 0 and set(taus) == {0} and k > 1)
    ok, info = check.run(n, p, k, strat, random.Random(it), pairs_check=False)
    stats['inst'] += 1; stats['fails'] += not ok
print(stats)
