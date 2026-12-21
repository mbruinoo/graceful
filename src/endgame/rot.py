"""rot.py N : brute force over all graceful labellings of each tree on N <= 9 vertices: which vertices can sit on an
end slot (label 0 or N-1) of SOME graceful line (0-rotatability, Chung-Hwang)."""
import sys, itertools
n = int(sys.argv[1])
for idx, ln in enumerate(open(sys.argv[2])):
    E = [tuple(map(int, e.split("-"))) for e in ln.split()]
    ends = set()
    for perm in itertools.permutations(range(n)):
        if len({abs(perm[a] - perm[b]) for a, b in E}) == n - 1:
            for v in range(n):
                if perm[v] in (0, n - 1): ends.add(v)
    if len(ends) < n: print("t%d not every vertex on an end slot: missing" % idx, sorted(set(range(n)) - ends), ln.strip())
