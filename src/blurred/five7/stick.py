# Section 7: the fewest lengths the search finds, over all trees on each size.  g++ -O3 -o best best.cpp && python3 stick.py
# (searches to n-1 lengths, not only to ceil(3n/4); the figures are lower bounds on the best size)
import subprocess, re
from check import all_trees
src = open("best.cpp").read().replace("int goal=(3*n+3)/4;", "int goal=n-1;")
subprocess.run(["g++", "-O3", "-x", "c++", "-", "-o", "./best_full"], input=src, text=True, check=True)
for n, trees in all_trees(16):
    if n < 4: continue
    inp = "".join("%d %d %s -1\n" % (i, n, " ".join(map(str, p))) for i, p in enumerate(trees))
    out = subprocess.run(["./best_full", "0", "6", "150000"], input=inp, capture_output=True, text=True).stdout.split("\n")
    v = [int(l.split()[2]) for l in out if l]
    print(n, "lowest", min(v), "share %.4f" % (min(v)/n), "trees at lowest", v.count(min(v)), flush=True)
