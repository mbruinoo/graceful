import sys, random, time
from collections import Counter
from build import Build, Few
from engine import Tight
def grow(ch, at, rng, n, kind):
    """hang about n nodes at the node at"""
    def new(a): k = len(ch); ch[k] = []; ch[a].append(k); return k
    if kind == 'even':
        pool = [new(at)]
        while n > 1:
            a = pool.pop(-1-min(len(pool)-1, rng.randrange(3)) if rng.random() < .7 else rng.randrange(len(pool)))
            pool += [new(a), new(a)]; n -= 2
            if rng.random() < .15: new(a); new(a)
    elif kind == 'random':
        pool = [new(at)]
        for _ in range(n-1): pool.append(new(rng.choice(pool)))
    elif kind == 'path':
        a = new(at)
        for _ in range(n-1):
            b = new(a); a = b if rng.random() < .97 else a
    elif kind == 'ladder':                      # many absorbers below each other, stretches of any length between
        a = new(at)
        while n > 0:
            for _ in range(rng.choice([0, 0, 1, 1, 2, 3, 8, 15, 30])): a = new(a); n -= 1
            m = new(a); w = new(m); new(w); n -= 3
            for _ in range(rng.choice([0, 0, 0, 2])): new(w)
            if rng.random() < .3: q = new(m); [new(q) for _ in range(rng.randrange(3))]
            a = m if rng.random() < .8 else a
            if rng.random() < .3: grow(ch, a, rng, rng.choice([1, 3, 7, 30]), 'even')
            a = new(a) if rng.random() < .7 else a
def tree(rng, big):
    ch = {0: []}; way = [0]
    for i in range(rng.choice([2, 2, 3, 4, 5, 7])): k = len(ch); ch[k] = []; ch[way[-1]].append(k); way.append(k)
    for w in way[1:]:
        for _ in range(rng.choice([0, 1, 1, 2, 3, 4])):
            kind = rng.choice(['even', 'even', 'random', 'path', 'ladder', 'ladder'])
            grow(ch, w, rng, rng.choice([1, 1, 2, 2, 3, 5, 9, 20, 40, big]), kind)
    if not ch[way[-1]]: grow(ch, way[-1], rng, 3, 'random')
    for _ in range(rng.choice([0, 0, 1, 2])): grow(ch, 0, rng, rng.choice([2, 4, 9, 30, big]), rng.choice(['even', 'path', 'ladder']))
    for c in list(ch[0]):
        if not ch[c] and c != way[1]: ch[0].remove(c); del ch[c]
    return ch, way
def main():
    lo, hi, big, DE, FE = map(int, sys.argv[1:6]); tight = (DE, FE) != (46, 226)
    st, res, u1, u2, mx, t0, pmax = Counter(), Counter(), 0, 0, 0, time.time(), 0
    for t in range(lo, hi):
        rng = random.Random(t); ch, way = tree(rng, big); s = len(ch)
        F = 2**FE*s; N = 10**10*F+rng.randrange(48)+(0 if tight else 2**35*F)
        if not tight: N = 2**261*s+rng.randrange(10**4); F = N//10**10
        B = Build(ch, 0, way, N, DE, F, rng, rng.random() < .3, tight)
        B.topset = set(way) | {c for w in way[2::2] for c in ch[w]}
        try: B.run(rng.choice([0, 0, .3])); res['built and tested'] += 1; mx = max(mx, s); st += B.st; pmax = max(pmax, B.st['paths'])
        except Few: res['too few absorbers'] += 1
        except Tight: res['room too small'] += 1
        except Exception: print('FAIL at', t, 'nodes', s); raise
        u1 = max(u1, B.E.used1); u2 = max(u2, B.E.used2)
    print(f'Delta 2^{DE}, F 2^{FE}s:', dict(res), 'rest to', mx, 'nodes, paths to', pmax, f'; passed over at most {u1:.2f} sigma, {u2:.2f} s; {time.time()-t0:.0f}s')
    print('   ', dict(st))
main()
