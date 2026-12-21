# thin.py N COUNT SEED HMAX [J]: random thin rooted trees: a random rooted tree on 4..HMAX dots with random edges subdivided up to N dots, J spares on the root (default 2); bracket strings
import sys, random
from br import br
N, C, S, H = map(int, sys.argv[1:5]); J = int(sys.argv[5]) if len(sys.argv) > 5 else 2; R = random.Random(S); out = set()
while len(out) < C:
    h = R.randint(4, H); P = [-1] + [R.randrange(i) for i in range(1, h)]
    while len(P) < N - J:
        pool = R.sample(range(1, len(P)), min(len(P) - 1, R.randint(1, 3)))
        e = R.choice(pool); k = min(N - J - len(P), R.choice([1, 1, 2, 3, 5, 8]))
        for _ in range(k): P.append(P[e]); P[e] = len(P) - 1
    n = len(P); E = [(P[i], i) for i in range(1, n)] + [(0, n + i) for i in range(J)]
    if sum(1 for i in range(1, n) if P[i] == 0 and i not in P) == 0: out.add(br(0, E))
print('\n'.join(sorted(out)))
