"""The induction of the proof, run: cut a listed piece, label the rest the same way, put the piece back; the result is checked from
the definition.  usage: putback.py K CERT small N   (every tree to N edges, every colouring)
                        putback.py K CERT random SEED SECONDS
                        putback.py K CERT stars SEED SECONDS   (trees made of the ends for which repairs are needed)"""
import sys, random, time
from collections import Counter
from cert import read
from trees import *
k, F = int(sys.argv[1]), Finder(read(sys.argv[2]))
stats, done, big = Counter(), 0, 0
rng = random.Random(int(sys.argv[4]))
if sys.argv[3] == 'small':
    jobs = ((a, c0) for n in range(1, int(sys.argv[4]) + 2) for a in free_trees(n) for c0 in (0, 1))
else:
    t0, secs = time.time(), float(sys.argv[5])

    def shapes():
        while time.time() - t0 < secs:
            n = rng.choice((12, 20, 40, 80, 150))
            w = rng.randint(0, 5)
            par = [-1]
            for i in range(1, n):
                par.append({0: lambda: rng.randrange(i), 1: lambda: max(0, i - rng.randint(1, 3)), 2: lambda: max(0, i - rng.randint(1, 9)),
                            3: lambda: rng.randrange(min(i, 6)) if rng.random() < .5 else rng.randrange(i),
                            4: lambda: 0 if i % 2 else i - 1, 5: lambda: (i - 1) // rng.randint(2, 6)}[w]())
            yield adj_par(par), rng.randint(0, 1)

    def stars():
        S, A, B = ((),) * (k - 2), ((),), ((), ())
        end = lambda: tuple([S] * rng.randint(2, 7)) if k == 7 and rng.random() < .9 else tuple([S] * rng.randint(1, 6) + [B] * rng.randint(0, 1) + [A] * rng.choice((0, 0, 1, 2)))
        while time.time() - t0 < secs:
            t = end()
            for _ in range(rng.randint(0, 2)):                      # hang it on a path, then on the next end
                for _ in range(rng.choice((0, 1, 1, 3))):
                    t = (t,)
                t = end() + (t,)
            yield adj_of(t), rng.randint(0, 1)
    jobs = shapes() if sys.argv[3] == 'random' else stars()
for a, c0 in jobs:
    col = colours(a, c0)
    f = label(a, col, k, F, rng, stats)
    if not is_kgracious(a, col, f, k):
        print('BAD labelling', a, f)
        sys.exit(1)
    done += 1
    big = max(big, len(a))
print(f'k={k} {sys.argv[3]} {sys.argv[4]}: {done} coloured trees (largest {big} nodes) labelled and checked, 0 bad;', dict(stats))
