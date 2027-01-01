"""python3 budgettab.py <budget binary> n : for all trees, is the average (largest) E of budget.cpp smallest on the path, and how does it go with N?"""
import sys, subprocess, os
from math import log
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); from trees import *
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
    for k, i in enumerate(o): r[i] = k
    return r
n = int(sys.argv[2]); P = path(n); T = [P] + [s for s in all_trees(n)[n] if s != P]
o = [list(map(float, l.split())) for l in subprocess.run([sys.argv[1]], input="".join(line(s) + "\n" for s in T), capture_output=True, text=True, check=True).stdout.splitlines()]
m = len(T); a, b = rank([x[0] for x in o]), rank([x[1] for x in o]); rho = 1 - 6 * sum((x - y) ** 2 for x, y in zip(a, b)) / (m * (m * m - 1))
print("n=%d trees %d path: N %d average E %.2f largest %.1f | trees with smaller average E: %d, smaller largest E: %d | rank correlation of N and average E %.3f" % (
    n, m, o[0][0], o[0][1], o[0][2], sum(x[1] < o[0][1] for x in o), sum(x[2] < o[0][2] for x in o), rho))
