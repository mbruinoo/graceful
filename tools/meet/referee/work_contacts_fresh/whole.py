"""The whole selection of Lemma Q on hostile systems: many i's with pair objects, one choice looked at by b tests, each row repeated.
Row: a piece, a pair (i, y), a single entry. The pair (i, y) is open if coin y//b of i says so (so b tests hang on one coin)."""
import random, sys
rnd = random.Random(5)
def run(H, sites, b, s, rep=2, t=12):
    lam = 1.0 / sites; rows = []; load = {}
    # each piece v belongs to site v % sites; it has t random proposals, each written down rep times
    for v in range(H // 2):
        i = v % sites
        for _ in range(t):
            y, z = rnd.randrange(H), rnd.randrange(H)
            for _ in range(rep): rows.append([(0, v), (1, i, y), (2, z)])
    w = [1 / (t * rep)] * len(rows)
    coin = {}
    def p(x): return {0: 1.0, 1: .5, 2: .5}[x[0]]
    def I(x):
        if x[0] == 0: return True
        key = (x[0], x[1], x[2] // b) if x[0] == 1 else (2, x[1] // b)
        if key not in coin: coin[key] = rnd.random() < .5
        return coin[key]
    inc = {}
    for j, e in enumerate(rows):
        for x in e: inc.setdefault(x, []).append(j)
    def trim(cap):
        for x, js in inc.items():
            l = sum(w[j] for j in js)
            if l > cap(x):
                for j in js: w[j] *= cap(x) / l
    trim(p); start = sum(w)
    for j, e in enumerate(rows):
        for x in e: w[j] = w[j] / p(x) if I(x) else 0.0
    one = lambda x: 1.0
    trim(one); got = []; a1 = sum(w)
    while sum(w) > s * start:
        att = [j for j in range(len(rows)) if w[j] and rnd.random() < s * w[j]]
        P = {}
        for x, js in inc.items():
            v = 1.0
            for j in js: v *= 1 - s * w[j]
            P[x] = v
        hit = {}
        for j in att:
            for x in rows[j]: hit[x] = hit.get(x, 0) + 1
        got += [j for j in att if all(hit[x] == 1 for x in rows[j])]
        for j, e in enumerate(rows):
            if w[j]:
                v = (1 - s) * w[j]
                for x in e: v = 0.0 if x in hit else v / P[x]
                w[j] = v
        trim(one)
    used = [x for j in got for x in rows[j]]
    assert len(used) == len(set(used)) and all(I(x) for x in used)
    return start / H, a1 / start, len(got) / start
print('   H sites  b    s  t | wanted/H  after first update  chosen/wanted')
for H, k, b, s, t in ((1000, 10, 1, .05, 12), (1000, 10, 20, .05, 12), (1000, 100, 1, .05, 12), (4000, 10, 1, .05, 12),
                      (4000, 10, 1, .05, 96), (4000, 10, 20, .05, 96), (4000, 200, 1, .05, 96), (4000, 200, 20, .0125, 96)):
    r = run(H, k, b, s, t=t); print(f'{H:5d} {k:5d} {b:3d} {s:6.4f} {t:3d} | {r[0]:.3f} {r[1]:.3f} {r[2]:.3f}', flush=True)
