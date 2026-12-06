# Larger runs: random (m=3..8, many trials) and exhaustive over (S, T_t) for small cases. Also compares with REPORT's block-pattern table.
import random, itertools
from ref import *
random.seed(777)
cache = {}
def deals(n):
    if n not in cache: cache[n] = all_deals(n)
    return cache[n]
rep = {3:{(1,6)},4:{(1,8),(3,6)},5:{(1,10),(3,8)},6:{(1,12),(3,10)},
       7:{(1,14),(3,6,6),(3,12),(6,9)},
       8:{(1,6,10),(1,16),(3,14),(5,6,6),(5,12),(6,11),(7,10)}}
built = fails = 0
for m in range(3, 9):
    blocks = ss_blocks(m, cap=40)
    P = partitions_into(m, blocks)
    pat = {tuple(sorted(len(B) for B in p)) for p in P} - {(2*m+1,)}
    print("m=%d patterns %s ; match REPORT table: %s" % (m, sorted(pat), pat == rep[m]))
    # random
    for p in P:
        for _ in range(150):
            n = random.choice([1,2,3,4,5,6])
            S = random.choice(deals(m))
            parts = [(B, random.choice(blocks[B])) for B in p]
            Ts = [random.choice(deals(n)) for _ in p]
            G = glue(S, m, parts, Ts, n); built += 1
            if not valid_deal(G, m+(2*m+1)*n): fails += 1; print("FAIL", m, p, n)
    # also: all psi choices for each block (up to cap) with fixed S, T
    for p in P:
        n = 3
        for combo in itertools.islice(itertools.product(*[blocks[B] for B in p]), 300):
            parts = list(zip(p, combo))
            S = random.choice(deals(m)); Ts = [random.choice(deals(n)) for _ in p]
            G = glue(S, m, parts, Ts, n); built += 1
            if not valid_deal(G, m+(2*m+1)*n): fails += 1; print("FAIL psi", m, p)
print("random/psi-varied glued deals:", built, "failures:", fails)
# exhaustive over S and T_t for m=3,4 and n<=3, one psi per block
ex = exf = 0
for m in (3, 4):
    blocks = ss_blocks(m, cap=3); P = partitions_into(m, blocks)
    for p in P:
        for n in (1, 2, 3):
            for S in deals(m):
                for Ts in itertools.product(deals(n), repeat=len(p)):
                    parts = [(B, blocks[B][0]) for B in p]
                    G = glue(S, m, parts, list(Ts), n); ex += 1
                    if not valid_deal(G, m+(2*m+1)*n): exf += 1
print("exhaustive (m=3,4; n<=3; every S, every T tuple):", ex, "failures:", exf)
# negative control: break a psi (not self-similar) and see failures occur
import copy
bad = 0; tot = 0
m = 3; blocks = ss_blocks(m); W = tuple(range(-m, m+1))
for _ in range(300):
    perm = list(W); random.shuffle(perm); psi = dict(zip(W, perm))
    if sorted(psi[x]-x for x in W) == list(W): continue
    S = random.choice(deals(m)); T = random.choice(deals(3))
    G = glue(S, m, [(W, psi)], [T], 3); tot += 1
    if not valid_deal(G, m+7*3): bad += 1
print("negative control (random non-self-similar psi): invalid in", bad, "of", tot)
