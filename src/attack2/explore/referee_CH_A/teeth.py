# Sanity: the removal check has teeth (reverse K order / random order fail), and the PROOF example.
import random
from fractions import Fraction as F
import check
rng = random.Random(7)
def try_order(n, p, k, strat, key):
    edges, kept = check.make_chain(n, p, k, strat, rng)
    Kval = {z: abs(F(r) - F(n - tau, 2)) for z, (tau, r) in kept.items()}
    order = sorted(kept, key=lambda z: key(Kval[z]))
    cur = [list(e) for e in edges]; m = n; lab = {x: x for x in range(n+1)}
    for z in order:
        x = lab[z]
        inc = [e for e in cur if x in e]; cur.remove(inc[0])
        cur = [[a-(a>x), b-(b>x)] for a, b in cur]
        for y in lab:
            if lab[y] is not None and lab[y] > x: lab[y] -= 1
        lab[z] = None; m -= 1
        if not check.graceful([tuple(e) for e in cur], m): return False
    return True
rev = sum(not try_order(rng.randint(30,200), rng.randint(1,8), 0, 'half', lambda K: -K) for _ in range(0)) 
cnt_rev = cnt_rand = tot = 0
for _ in range(200):
    n = rng.randint(30, 200); p = rng.randint(1, 8); k = rng.randint(2, 2*p+1)
    tot += 1
    cnt_rev += not try_order(n, p, k, 'half', lambda K: -K)
    cnt_rand += not try_order(n, p, k, 'half', lambda K: rng.random())
print("instances", tot, "reverse-K order failed", cnt_rev, "random order failed", cnt_rand)
# PROOF example: n=10, p=1, k=3
edges = [(0,1),(0,9),(0,10),(10,2),(10,5),(10,6),(1,4),(1,8),(9,3),(9,7)]
print("example graceful", check.graceful(edges, 10))
kept = {2:(0,8),5:(0,5),6:(0,4),4:(1,3),8:(1,7),3:(2,6),7:(2,2)}
print({z: str(abs(F(r)-F(10-t,2))) for z,(t,r) in kept.items()})
