# misses.py: the benchmark's missed trees from out/b_*.res: out/g5.in (30 dots, all), out/g6.in (50 dots, first 3 a family) as edge lines, out/miss30b.txt (30 dots) as brackets with family
import glob, re
from br import br
A, B, C = (open('out/' + f, 'w') for f in ('g5.in', 'g6.in', 'miss30b.txt'))
for n in (30, 50):
    for r in sorted(glob.glob(f'out/b_*_{n}.res')):
        k = r[6:-4]; T = [l.strip() for l in open(f'bench/{k}.txt')]; m = [int(l.split()[0]) for l in open(r) if re.match(r'\d+ n ', l) and ' FOUND ' not in l]
        for i in (m if n == 30 else m[:3]):
            print(T[i], file=A if n == 30 else B)
            if n == 30: w = T[i].split(); print(br(int(w[0]), [tuple(map(int, e.split('-'))) for e in w[2:]]), k, file=C)
