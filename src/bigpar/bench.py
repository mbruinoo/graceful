# bench.py OUTDIR: the benchmark, one file per family and size, "v y a-b ..." lines, v with (at least) two spares, sizes counted with the spares
import sys, os, random, subprocess
from hubs import hubs
D = sys.argv[1]; os.makedirs(D, exist_ok=True)
for n in (20, 30, 50, 100):
    for k, c in (('random', 30), ('lobster', 10), ('spider', 10), ('caterpillar', 10)):
        open(f'{D}/{k}_{n}.txt', 'w').write(subprocess.run([sys.executable, '../whyend/rgen.py', k, str(n), str(c), '5', 'last', '2'], capture_output=True, text=True).stdout)
    R = random.Random(n); L = []
    while len(L) < 30:                       # R2: random recursive growth, then every dot with one child gets a second one
        P = [-1]; b = n - 2
        while len(P) < b:
            lf = [x for x in range(1, len(P)) if P.count(x) == 0] or [0]
            if R.random() < 0.6 and b - len(P) >= 2 and lf != [0]: x = R.choice(lf); P += [x, x]
            else: x = R.choice([y for y in range(len(P)) if y == 0 or P.count(y) >= 2]); P.append(x)
        L.append('0 -1 ' + ' '.join(f'{P[i]}-{i}' for i in range(1, b)) + f' 0-{b} 0-{b+1}')
    open(f'{D}/noone_{n}.txt', 'w').write('\n'.join(L) + '\n')
    r = n - 6; ab = sorted({1, 2, 3, r // 4, r // 2 - 1, r // 2})
    open(f'{D}/F_{n}.txt', 'w').write('\n'.join(hubs('c', 2, [a, r - a]) for a in ab) + '\n')     # F(2; a, b), n = a + b + 6
for h in (3, 4, 5):                          # complete binary tree of height h, two spares on the root / on a deepest inner dot / on a leaf
    m = 2 ** (h + 1) - 1; E = [((i - 1) // 2, i) for i in range(1, m)]
    open(f'{D}/binary_{m+2}.txt', 'w').write('\n'.join(f'{v} -1 ' + ' '.join(f'{a}-{b}' for a, b in E + [(v, m), (v, m + 1)]) for v in (0, m // 2 - 1, m - 1)) + '\n')
