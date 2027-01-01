"""L_3(T) in closed form, and the path lowest.   python3 top3.py <lead binary> top
L_3/(n-4)! = 2 K13 + 4 P4 - (6 C + 2 P5)/(n-4) + (2 W + B)/((n-4)(n-5)), each letter = number of one-to-one maps of that small tree into T:
K13 star with 3 leaves, P4, P5 paths, C = spider 1,1,2, W = spider 1,2,2, B = two joined nodes with two leaves each.  n >= 6."""
import sys, subprocess, os
from math import factorial as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from trees import *
def form(g):
    n = len(g); d = [len(a) for a in g]; K = P4 = C = P5 = W = D = 0
    for z in range(n):
        k = d[z]; a = [d[w] - 1 for w in g[z]]; t = sum(a); q = sum(x * x for x in a)
        K += k * (k - 1) * (k - 2); P4 += (k - 1) * t; C += (k - 1) * (k - 2) * t; P5 += t * t - q
        W += (k - 2) * (t * t - q); D += sum((k - 1) * (k - 2) * x * (x - 1) for x in a)
    r = F(n - 4) * (2 * K + 4 * P4) - F(n - 5) * (6 * C + 2 * P5) + F(n - 6) * (2 * W + D)
    return r
if __name__ == "__main__":
    T = all_trees(int(sys.argv[2]))
    for n in range(6, max(T) + 1):
        v = [form(tree(s)) for s in T[n]]; p = form(tree(path(n))); chk = ""
        if n <= 11:
            out = subprocess.run([sys.argv[1], "3"], input="".join(line(s) + "\n" for s in T[n]), capture_output=True, text=True, check=True).stdout
            assert v == [int(l.split()[2]) for l in out.splitlines()]; chk = "formula = count;"
        assert sum(x <= p for x in v) == 1 and p == F(n - 4) * (8 * (n - 3) - 4)
        print(n, len(v), chk, "path alone lowest; next %.4f" % (sorted(v)[1] / p), flush=True)
