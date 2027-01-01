"""Near-path trees beyond the exhaustive range: every three-leg spider, and every path with two extra leaves.
python3 near.py <pathmin binary> top [seconds]      prints per n the lowest ratios to the path"""
import sys, subprocess, time
from trees import *

def spider(a, b, c):
    n = a + b + c + 1; E = []; k = 1
    for L in (a, b, c):
        p = 0
        for _ in range(L):
            E.append((p, k)); p = k; k += 1
    return canon(adj_of(n, E))

def two_leaves(n, i, j):   # a path of n-2 nodes with a leaf at its i-th and j-th nodes (inner ones)
    E = [(k, k + 1) for k in range(n - 3)] + [(i, n - 2), (j, n - 1)]
    return canon(adj_of(n, E))

def main():
    binary = sys.argv[1]; top = int(sys.argv[2]); t0 = time.time()
    def count(s):
        return int(subprocess.run([binary, "0"], input=line(s) + "\n", capture_output=True, text=True, check=True).stdout.split()[0])
    for n in range(7, top + 1):
        NP = count(path(n))
        fam = {"spider3": {spider(a, b, n - 1 - a - b): (a, b, n - 1 - a - b) for a in range(1, n) for b in range(a, n) if n - 1 - a - b >= b},
               "two leaves": {two_leaves(n, i, j): (i, j) for i in range(1, n - 3) for j in range(i, n - 3)}}
        out = []
        for name, F in fam.items():
            R = sorted((count(s), v) for s, v in F.items())
            out.append("%s %d trees, lowest %s" % (name, len(F), ", ".join("%.3f %s" % (c / NP, v) for c, v in R[:2])))
        print("n=%d path %d | %s (%.0fs)" % (n, NP, " | ".join(out), time.time() - t0), flush=True)
        if len(sys.argv) > 3 and time.time() - t0 > float(sys.argv[3]):
            break

if __name__ == "__main__":
    main()
