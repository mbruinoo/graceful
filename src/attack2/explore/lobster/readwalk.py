"""readwalk.py -- read successful E3 walks: where the start pair sits and the shape of the walk."""
import sys, random
import lob as LB, stair, walkrand as WR, walkany as W
N, count, seed, tries, budget = map(int, sys.argv[1:6])
R = random.Random(seed)
for it in range(count):
    lob = stair.rand_lobster(N, R, 'mixed')
    for _ in range(tries):
        lb, blocks, zs = WR.rand_seed(lob, R)
        P, lab, _ = LB.build_seed(lb, blocks); M = len(P)
        dem = [lb.arms[v[1]][v[2]] if v[0] == 'a' else (lb.betas[v[1]] - zs[v[1]] if v[0] == 'h' else 0) for v in lab]
        found = None
        gaps = list(range(M + 2)); R.shuffle(gaps)
        for g0 in gaps:
            cross = sorted(b - a for a, b in P if a < g0 <= b); r0 = M + 1 - len(cross)
            try: res = W.find_walk(dem, g0, M, budget)(g0 - r0, g0 + r0 - 1, tuple(dem), sum(dem))
            except TimeoutError: res = None
            if res is not None: found = (g0, r0, res); break
        if found: break
    if not found: print('NONE', lob); continue
    g0, r0, res = found
    nm = lambda x: (lab[x][0] + str(lab[x][1])) if 0 <= x <= M else '-'
    word = ''.join(m[0] if m[1] == '+' else m[0].lower() for m in res)
    rev = sum(1 for a, b in zip(word, word[1:]) if a.lower() == b.lower() and a != b)
    print(lob, '| gap', g0, 'r0', r0, 'start', nm(g0 - r0), nm(g0 + r0 - 1), '| left', nm(g0 - 1), 'right', nm(g0),
          '| inward %d outward %d, reversals %d' % (sum(c.isupper() for c in word), sum(c.islower() for c in word), rev))
    print('   ', word)
