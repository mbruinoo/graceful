#!/usr/bin/env python3
"""Referee A: the free shift of notes/zero_middle_repair.md, carried out with my own program.

1. The lemma on every set W in {q0..qm} with qm in W, m <= 16 (qk in W if of degree 2, or even
   of degree >= 4 and then it still has a neighbour off Q).
2. Route C from the edges: Q of 2l nodes with the free shift, then far paths of l nodes, places
   paid in turn up to 12l, separate payments only from spares of Q (u <= 0.3h, numbers Lambda
   apart).  Every place once, no hole left in either end, sum over W even.
"""
from itertools import product

def number(k, N):                       # qk by the rule: k//2, left if k even
    return k // 2 if k % 2 == 0 else N - k // 2

def lemma(mmax=16):
    odd = total = 0
    for m in range(1, mmax + 1):
        # each of q0..q_{m-1}: 'o' odd degree (not in W), '2' degree 2 (in W), '4' even >= 4 (in W)
        kinds = ('o', '2', '4') if m <= 10 else ('o', '2')
        for head in product(kinds, repeat=m):
            deg = head + ('2',)
            W = [k for k in range(m + 1) if deg[k] != 'o']
            N = (len(W) + 1) % 2
            S = sum(number(k, N) for k in W) % 2
            total += 1
            if not S:
                continue
            odd += 1
            c = lambda k: sum(1 for j in W if j >= k and (j - k) % 2 == 0) % 2
            good = [k for k in range(1, m + 1) if c(k) and (k == 1 or deg[k - 1] != '2')]
            assert good, deg
            for k in good:              # the numbers themselves, after the move
                T = sum(number(j, N) + ((1 if j % 2 == 0 else -1) if j >= k and (j - k) % 2 == 0 else 0)
                        for j in W) % 2
                assert T == 0, (deg, k)
    return total, odd

def route_c(deg, l=1000, Lam=2, which=min):
    """deg: dict k -> 2 or 4 for the nodes of W on Q; all other nodes have degree 1 or 3."""
    m = max(deg)
    N = (len(deg) + 1) % 2
    k = None
    if sum(number(j, N) for j in deg) % 2:
        good = [k for k in range(1, m + 1)
                if sum(1 for j in deg if j >= k and (j - k) % 2 == 0) % 2 and (k == 1 or deg.get(k - 1) != 2)]
        k = which(good)
    end = ['L', 'R']
    used = {'L': {}, 'R': {}}
    paid = {}
    def put(e, a, who):
        assert a >= 0 and a not in used[e], ('number twice', e, a, who)
        used[e][a] = who
    def pay(h, who):
        assert h not in paid, ('place twice', h)
        paid[h] = who
    pos = {}
    put('L', 0, 'q0'); pos[0] = ('L', 0)
    h = 0
    for i in range(1, 2 * l):
        e = end[i % 2]
        if i == k:                      # r, a neighbour of q(i-1), takes the number of q(i)
            put(e, i // 2, 'r'); pay(h, 'r'); h += 1
        a = h - pos[i - 1][1]
        put(e, a, i); pos[i] = (e, a); pay(h, 'Q'); h += 1
    W_even = sum(a if e == 'L' else N - a for e, a in (pos[j] for j in deg)) % 2 == 0
    branch = {pos[i][1]: i for i in range(m + 1, 2 * l - 1) if i % 2 == 0}
    seps, cur, left_in_path = [], None, 0
    while h < 12 * l:
        if not left_in_path:            # a new far path begins on the next free left number
            x = max(used['L']) + 1
            put('L', x, 'start'); cur = ('L', x); left_in_path = l - 1
        e = 'R' if cur[0] == 'L' else 'L'
        a = h - cur[1]
        if a not in used[e]:
            put(e, a, 'path'); pay(h, 'path'); cur = (e, a); left_in_path -= 1; h += 1
            continue
        assert e == 'R', ('a left number is wanted twice', h)
        front = h - cur[1]
        for u in sorted(branch):
            if u <= .3 * h and h - u not in used['R'] and h - u > front and all(abs(h - u - g) >= Lam for g in seps):
                del branch[u]
                put('R', h - u, 'spare'); seps.append(h - u); pay(h, 'spare'); h += 1
                break
        else:
            raise AssertionError('no spare at place %d' % h)
    assert sorted(paid) == list(range(h))
    for e in 'LR':                      # no hole below the front
        top = max(a for a, w in used[e].items() if w != 'spare')
        assert all(a in used[e] for a in range(top + 1)), ('hole', e)
    assert W_even
    return k, len(seps), min(paid[p] == 'spare' and p for p in paid if paid[p] == 'spare')

if __name__ == '__main__':
    print('lemma: %d sets, %d with an odd sum, each with a free shift that makes it even' % lemma())
    print("the referee's tree (v, q1, q2 of degree 2): (shift at k, separate payments, first separate place)", route_c({0: 2, 1: 2, 2: 2}))
    runs = shifted = most = 0
    first = 10 ** 9
    for m in range(1, 200):
        deg = {j: 2 for j in range(m + 1)}
        for which in (min, max):
            k, n, p = route_c(deg, which=which)
            runs += 1; shifted += k is not None; most = max(most, n); first = min(first, p)
    for m in (500, 998, 999):
        k, n, p = route_c({j: 2 for j in range(m + 1)}); runs += 1; most = max(most, n); first = min(first, p)
    import random
    rng = random.Random(7)
    for _ in range(400):
        m = rng.randint(1, 40)
        deg = {j: rng.choice((2, 2, 4)) for j in range(m) if rng.random() < .6}
        deg[m] = 2
        k, n, p = route_c(deg); runs += 1; shifted += k is not None; most = max(most, n); first = min(first, p)
    print('route C: %d runs (%d with a shift), all places below 12l once, sum over W even; at most %d separate payments, none before place %d (l = 1000)'
          % (runs, shifted, most, first))
