# caseb.py KIND N COUNT SEED: rooted trees "v y edges" with two spares on v and y the only leaf on a dot w that keeps other children (case B)
import subprocess, sys, random, os
kind, N, C, S = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]; here = os.path.dirname(os.path.abspath(__file__)); R = random.Random(int(S)); k = 0
for l in subprocess.run([sys.executable, here + '/../whyend/rgen.py', kind, N, str(6 * C), S, 'last', '2'], capture_output=True, text=True).stdout.splitlines():
    f = l.split(); v = int(f[0]); A = {}
    for e in f[2:]: a, b = map(int, e.split('-')); A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    B = [y for y in A if len(A[y]) == 1 and y != v and A[y][0] != v and len(A[A[y][0]]) >= 3 and sum(len(A[q]) == 1 and q != v for q in A[A[y][0]]) == 1]
    if B and k < C: k += 1; print(v, R.choice(B), *f[2:])
