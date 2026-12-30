#!/usr/bin/env python3
"""Second program, run only on the failures, and the sum argument.
  check_exc.py DIR m1 [m2 ...]   (DIR holds n<N>.txt written by cordial_exc)
(1) builds and runs check_exc.cpp on every failing tree (its own exhaustive search);
(2) sum argument: is there any node labelling with flat node counts whose sum of (deg-1)f
    equals (q'-q)*sigma(A) + sigma(R) - sigma(S)?  If not, the tree fails for this reason alone."""
import sys, os, subprocess, itertools, math, random
from collections import Counter
d, mods = sys.argv[1], [int(x) for x in sys.argv[2:]]
k = math.prod(mods); e = math.lcm(*mods)
def dec(x):
    out = []
    for m in mods: out.append(x % m); x //= m
    return out
def enc(t):
    z, s = 0, 1
    for v, m in zip(t, mods): z += (v % m) * s; s *= m
    return z
add = [[enc([a + b for a, b in zip(dec(x), dec(y))]) for y in range(k)] for x in range(k)]
neg = [next(y for y in range(k) if add[x][y] == 0) for x in range(k)]
def mul(c, x):
    r = 0
    for _ in range(c % e): r = add[r][x]
    return r
def total(xs):
    r = 0
    for x in xs: r = add[r][x]
    return r
def sum_explains(par):
    n = len(par) + 1
    deg = [0] * n
    for i, p in enumerate(par, 1): deg[i] += 1; deg[p] += 1
    q, r = divmod(n, k); q2, r2 = divmod(n - 1, k)
    sR = {total(R) for R in itertools.combinations(range(k), r2)}
    sig = total(range(k))
    base = 0
    for _ in range((q2 - q) % e): base = add[base][sig]
    rng = random.Random(1)      # quick witness first: a random flat node labelling that satisfies the sum
    for _ in range(3000):
        S = rng.sample(range(k), r)
        lab = list(range(k)) * q + S
        rng.shuffle(lab)
        s = 0
        for v, x in enumerate(lab): s = add[s][mul(deg[v] - 1, x)]
        if add[add[s][total(S)]][neg[base]] in sR: return False
    states = {((0,) * k, 0)}
    for c in [(x - 1) % e for x in deg if (x - 1) % e]:
        new = set()
        for cnt, s in states:
            for x in range(k):
                if cnt[x] + 1 > q + (1 if r else 0): continue
                c2 = cnt[:x] + (cnt[x] + 1,) + cnt[x + 1:]
                if sum(v > q for v in c2) > r: continue
                new.add((c2, add[s][mul(c, x)]))
        states = new
    for cnt, s in states:
        over = [x for x in range(k) if cnt[x] > q]
        rest = [x for x in range(k) if cnt[x] <= q]
        for extra in itertools.combinations(rest, r - len(over)):
            sS = total(over + list(extra))
            # need s = base + sR - sS
            if add[add[s][sS]][neg[base]] in sR: return False
    return True
exe = os.path.join(d, 'check_exc_bin')
subprocess.run(['g++', '-O3', '-march=native', '-o', exe, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_exc.cpp')], check=True)
for f in sorted(os.listdir(d), key=lambda s: int(s[1:-4]) if s.endswith('.txt') else 0):
    if not f.endswith('.txt'): continue
    lines = open(os.path.join(d, f)).read().split('\n')
    trees = [[int(x) for x in l.split()[1:]] for l in lines if l.startswith('FAIL')]
    if not trees or not any(l.startswith('n ') for l in lines): continue
    n = len(trees[0]) + 1
    inp = ''.join(' '.join(map(str, [n] + t)) + '\n' for t in trees)
    out = subprocess.run([exe] + [str(m) for m in mods], input=inp, capture_output=True, text=True, check=True).stdout.split()
    agree = out.count('NO')
    expl = [sum_explains(t) for t in trees]
    kinds = Counter()
    for t, x in zip(trees, expl):
        deg = [0] * n
        for i, p in enumerate(t, 1): deg[i] += 1; deg[p] += 1
        kinds[(x, math.gcd(e, *[v - 1 for v in deg]))] += 1
    print(f"n={n} fails={len(trees)} second_program_agrees={agree} sum_explains={sum(expl)} (explained,gcd(e,deg-1)):count={dict(kinds)}", flush=True)
    for t, x in list(zip(trees, expl))[:int(os.environ.get('SHOW', '3'))]:
        deg = [0] * n
        for i, p in enumerate(t, 1): deg[i] += 1; deg[p] += 1
        print('   ', 'S' if x else '-', 'deg', sorted(deg, reverse=True), 'par', *t)
