"""(1) against the direct count, several sets I, all trees; and the shapes for I={1,2,3}."""
import sys, math, subprocess, collections
from trees import trees, adj
from expand import forests, shape, N
exe = sys.argv[1]
coef = collections.Counter()
for E in forests([1, 2, 3]):
    coef[(len(E) - 3, shape(E))] += 1
print("I={1,2,3}: (s, shape) -> number of forests"); [print("  ", k, v) for k, v in sorted(coef.items())]
for I in ([1, 2], [1, 3], [2, 3], [3, 5], [1, 2, 3], [2, 3, 4], [1, 2, 3, 4], [2, 4, 5]):
    J = max(I); mask = sum(1 << (i - 1) for i in I)
    F = [(E, shape(E)) for E in forests(I)]
    for n in (max(2 * J, 6), max(2 * J, 9)):
        T = trees(n)
        inp = "".join("%d %d %d %s\n" % (n, J, mask, " ".join("%d %d" % e for e in t)) for t in T)
        d = subprocess.run([exe], input=inp, capture_output=True, text=True).stdout.split()
        bad = 0
        for t, x in zip(T, d):
            a = adj(n, t); memo = {}; tot = 0
            for E, sh in F:
                if sh not in memo: memo[sh] = N(E, a)
                r = len({v for e in E for v in e})
                if r <= n:
                    tot += (-1) ** (len(E) - len(I)) * memo[sh] * math.factorial(n - r)
            bad += tot != int(x) * math.factorial(n - 2 * J)
        print("I", I, "n", n, "trees", len(T), "forests", len(F), "mismatches", bad, flush=True)
