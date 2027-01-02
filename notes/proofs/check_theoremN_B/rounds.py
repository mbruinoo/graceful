# Reader B, Theorem N, sections 6.1 and 6.5: rounds for all r < 80; which path holds the future node i; the start with exceptions, in whole numbers.
import random
rnd = random.Random(1)
U = V = 0; top = 0; E = {}
for r in range(80):                                    # from state r to r+1, all sums, all degrees
    assert U == V+r and V == r*r                       # (S) with C = 0
    used = []; first = None
    for b in (U-2*r, U+1):
        for q in range(2*r+1):
            x, y = b+q, V+(q+r) % (2*r+1); used.append(x+y); E.setdefault(('y', y), []).append(x); E.setdefault(('x', x), []).append(y)
    assert sorted(used) == list(range(2*V, 2*V+4*r+2)); new = U
    U += 2*r+2; V += 2*r+1
    assert all(len(E['x', x]) == (1 if x >= U-2*(r+1) else 2) for x in range(U))
    i = U-2*(r+1); assert i == new                     # i is the lowest of the ends: the place that starts the path born in this round
    y = E['x', i][0]; o = [x for x in E['y', y] if x != i][0]; assert len(E['x', o]) == 1 and o >= U-2*(r+1)   # a path of two edges
print('rounds.py: rounds r -> r+1 for r < 80: sums, degrees, r^2 = V; the end that becomes i always lies on the path of two edges born last')
n = 0
for _ in range(20000):
    h = rnd.randrange(50, 3000); k = rnd.randrange(200*h, 10**4*h); C = 2*(rnd.randrange(98*k*k//100, k*k)//2)
    a = 1
    while a < k/(2*h): a += 4
    d0 = (a-1)//2; assert d0 % 2 == 0 and 32 <= d0 <= k/h
    g = lambda l: (a*l)**2-a*l*l+d0+4*k*d0
    l = int((C/(a*(a-1)))**.5)+2
    while g(l) >= C: l -= 1
    assert g(l+1) >= C; M0 = C-g(l); mean = 2*k+M0/(2*d0); assert M0 % 2 == 0 and 2*k <= mean <= 4.1*k and 4*l <= 9*h; n += 1
    T = a*l*l; D = (sum(2*T+2*t+1 for t in [2*k]*d0)+M0); assert D == C
print('rounds.py: start with exceptions:', n, 'random (h, k, C): d0 even, 32 <= d0 <= k/h, remainder even, mean of t_j in [2k, 4.1k], squares at most 9h edges')
