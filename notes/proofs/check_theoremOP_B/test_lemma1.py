"""Lemma 1 alone: forests with roots named one at a time; numbers and lengths must be the same set."""
import random, sys
from lemma1 import *


def grow(rng, n, kind):
    par = [None]
    for i in range(1, n):
        if n < 6: p = rng.randrange(i)
        elif kind == 'path': p = i-1
        elif kind == 'binary': p = (i-1)//2
        elif kind == 'random': p = rng.randrange(i)
        elif kind == 'long': p = max(0, i-1-rng.randrange(3))
        elif kind == 'comb': p = i-1 if i % 2 else max(0, i-2)
        elif kind == 'brush': p = i-1 if i % 30 else 30*rng.randrange(i//30)
        elif kind == 'heavy': p = i-1 if i < n//2 else rng.randrange(max(1, n//2-40), n//2)
        elif kind == 'broom': p = i-1 if i < n//2 else rng.randrange(i)
        par.append(p)
    return par

KINDS = ['path', 'binary', 'random', 'long', 'comb', 'brush', 'heavy', 'broom']

def run(rng, sizes, start, kindset=KINDS):
    par, ch, roots = {}, {}, []
    for a, n in enumerate(sizes):
        t = grow(rng, n, rng.choice(kindset))
        for i, p in enumerate(t):
            ch[(a, i)] = []
            if p is None: roots.append((a, i))
            else: par[(a, i)] = (a, p); ch[(a, p)].append((a, i))
    s = len(ch); F = K*s
    E = Engine(F, s, start)
    tier = [rng.choice([1, 2, 3]) for _ in roots]
    for r, st in zip(roots, tier): E.add_piece(r, st)
    # tags: a few nodes m get two more children w, w* with leaves
    nodes = list(ch); extra = 0
    for m in rng.sample(nodes, min(len(nodes), max(1, s//60))):
        a, b = 2*rng.randrange(1, 3), 2*rng.randrange(0, 3)
        w, ws = ('w', m), ('ws', m)
        la, lb = [('a', m, i) for i in range(a)], [('b', m, i) for i in range(b)]
        for c in (w, ws): par[c] = m
        for c in la: par[c] = w
        for c in lb: par[c] = ws
        E.tags[m] = dict(m=m, w=w, ws=ws, leaves=a+b, res=rng.randrange(DEL), late=None, pairs={w: la, ws: lb}, done=False)
        extra += 2+a+b
    E.s = s + extra; E.F = F = K*E.s
    E.stage1(lambda n: ch[n])
    top = None
    for i, r in enumerate(roots):
        D = DEL**tier[i]
        lo = rng.choice([10**6, 10**6, 10**7, 10**9])*F
        # the root may depend on everything known so far: here on the last number placed
        last = E.val[rng.choice(list(E.val))] if E.val else 0
        E.choose(lo, 2*lo, D, 0, lambda q: [(r, q, 'L')])
        E.number(i)
    num = [E.val[n] for n in par]
    allnum = num + [E.val[r] for r in roots]
    assert len(set(allnum)) == len(allnum) == s + extra and min(allnum) > 0
    assert sorted(num) == sorted(abs(E.val[n] - E.val[par[n]]) for n in par)
    return s + extra, len(E.paths), E.most, E.choices

if __name__ == '__main__':
    rng = random.Random(7)
    tot = big = npaths = ch = 0; most = 0.0
    for t in range(int(sys.argv[1])):
        k = rng.choice([1, 1, 2, 3, 8, 20])
        sizes = [rng.choice([1, 2, 5, 20, 40, 100, 300]) for _ in range(k)]
        s, l, m, c = run(rng, sizes, None if t % 2 else random.Random(t))
        tot += 1; big = max(big, s); npaths = max(npaths, l); most = max(most, m); ch += c
    for kind in KINDS:
        s, l, m, c = run(rng, [int(sys.argv[2]), 50], random.Random(1), [kind])
        tot += 1; big = max(big, s); npaths = max(npaths, l); most = max(most, m); ch += c
        print(kind, 'nodes', s, 'paths', l, flush=True)
    print(f'Lemma 1: {tot} forests, to {big} nodes and {npaths} paths, {ch} choices, no second try; '
          f'at most {most:.5f} of the allowed exclusions used')
