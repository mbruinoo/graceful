"""All trees on n nodes: is any below the path?  Counts stop at CAPFACTOR times the path's count.
python3 kill.py <pathmin binary> n [capfactor=4] [i m]      (the last two: only every m-th tree, from the i-th)"""
import sys, subprocess, time
from trees import *
binary = sys.argv[1]; n = int(sys.argv[2]); f = float(sys.argv[3]) if len(sys.argv) > 3 else 4
T = all_trees(n)[n]; P = path(n)
if len(sys.argv) > 5:
    T = T[int(sys.argv[4])::int(sys.argv[5])]
run = lambda ss, cap: subprocess.run([binary, str(cap)], input="".join(line(s) + "\n" for s in ss), capture_output=True, text=True, check=True).stdout.split()
NP = int(run([P], 0)[0]); cap = int(f * NP); t0 = time.time()
out = run(T, cap)
R = sorted((int(out[2 * i]), s) for i, s in enumerate(T) if out[2 * i + 1] == "0")
def describe(s):
    g = tree(s); d = [len(x) for x in g]
    legs = []
    for v in range(len(g)):
        if d[v] == 1:
            prev, u, k = v, g[v][0], 1
            while d[u] == 2:
                prev, u, k = u, [w for w in g[u] if w != prev][0], k + 1
            legs.append(k)
    return "leaves %d, degrees>2 %s, legs %s" % (d.count(1), sorted([x for x in d if x > 2]), sorted(legs))
print("n=%d trees %d path %d cap %d; below path: %d; below cap: %d (%.0fs)" % (n, len(T), NP, cap, sum(v < NP for v, s in R), len(R), time.time() - t0))
for v, s in R[:8]:
    print("  %d %.3f %s %s%s" % (v, v / NP, s, describe(s), " (path)" if s == P else ""))
