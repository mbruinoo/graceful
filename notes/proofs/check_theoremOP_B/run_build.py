"""random trees for Theorem 1 (v next to p) and Theorem 2, N = H*s + r, every class of N mod 48 in turn"""
import random, sys, time
from collections import Counter
from build import *
from trees import *


def nopileleaf(ch, v):
    """leaves of p belong to the pile"""
    ls = {c for c in ch[0] if not ch[c] and c != v}
    return {n: [c for c in ch[n] if c not in ls] for n in ch if n not in ls}

def trial(rng, t, big, dist, plus=False):
    ch = {0: []}
    at = 0
    for i in range(dist): at = hang(ch, at, {0: []})
    v = at; way = list(range(1, dist+1))
    for i in range(rng.choice([0, 1, 1, 2, 3, 5])):      # branches at the way, v most often
        x = v if rng.random() < .6 or dist == 1 else rng.choice(way)
        hang(ch, x, any_sub(rng, rng.choice([1, 2, 3, 3, 4, 5, 7, 9, 12, 30, big] + [12, 30, big]*(3*plus))))
    for i in range(rng.choice([0, 0, 1, 2, 3])):
        hang(ch, 0, any_sub(rng, rng.choice([1, 2, 3, 3, 4, 5, 6, 7, 8, 12, 30, big])))
    if dist > 1 and plus: pass
    elif dist > 1:
        for i in range(rng.randrange(0, 2*dist)): hang(ch, 0, rand_tree(rng, rng.choice([4, 5, 9]), 'path'))
        if not ch[v]: hang(ch, v, any_sub(rng, 3))
    elif not ch[v]: hang(ch, v, any_sub(rng, rng.choice([1, 3, 5])))
    if dist > 1 and not ch[v]: hang(ch, v, any_sub(rng, 3))
    ch = nopileleaf(ch, v)
    s = len(ch); N = H*s + t % 48
    return solve(ch, 0, v, N, s, None if t % 3 else random.Random(t), plus)[1], s

if __name__ == '__main__':
    lo, hi, big, which = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    st, biggest, done, t0 = Counter(), 0, Counter(), time.time()
    for t in range(lo, hi):
        rng = random.Random(t)
        try:
            a, s = trial(rng, t, big, 1 if which == '1' else rng.choice([2, 2, 3, 4, 5, 8, 15]), which == '2+'); st += a; biggest = max(biggest, s); done['built and tested'] += 1
        except Exc: done['the exception'] += 1
        except Few: done['too few absorbers'] += 1
        except Exception as e:
            print('FAIL', t, type(e), e); raise
    print('Theorem', which, dict(done), 'rest to', biggest, 'nodes', f'{time.time()-t0:.0f}s')
    for k in sorted(st): print('   ', k, st[k])
