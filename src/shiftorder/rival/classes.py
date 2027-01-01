"""python3 classes.py <dir with l7, l8, ...> : does D (legs 1, 1, rest) have at least as many sets of arcs as the path P within every class?
Classes: by the j longest arcs themselves, by the numbers they use and how often, by the number of pieces; by the j shortest arcs; also the most pieces and places per j."""
import sys
from collections import Counter
from math import isqrt
def load(d, n):
    P, D, A = [], [], []
    for l in open(f"{d}/l{n}"):
        v = list(map(int, l.split())); a = tuple((x, x + n - 1 - i) for i, x in enumerate(v[3:]))
        if v[0] == 0: P.append(a)
        else:
            A.append((tuple(v[:3]), a))
            if v[1] == 1: D.append(a)
    return P, D, A
def degs(X):
    c = Counter()
    for a, b in X: c[a] += 1; c[b] += 1
    return c
def pieces(X): return len(degs(X)) - len(X)
def mir(X, n): return tuple((n - 1 - b, n - 1 - a) for a, b in X)
KEY = {"longest arcs": lambda X, n: min(X, mir(X, n)), "their numbers, with degree": lambda X, n: min(tuple(sorted(degs(X).items())), tuple(sorted(degs(mir(X, n)).items()))),
       "their numbers": lambda X, n: min(tuple(sorted(degs(X))), tuple(sorted(degs(mir(X, n))))), "number of pieces": lambda X, n: pieces(X)}
if __name__ == "__main__":
    for n in range(7, 16):
        P, D, A = load(sys.argv[1], n); print(f"n={n}  P {len(P)}  D {len(D)}")
        for part, cut in (("longest", lambda X, j: X[:j]), ("shortest", lambda X, j: X[-j:])):
            for k, f in KEY.items():
                r = []
                for j in range(1, n - 1):
                    a, b = Counter(f(cut(X, j), n) for X in P), Counter(f(cut(X, j), n) for X in D)
                    lost = sum(max(0, a[x] - b[x]) for x in a); r.append("%d:%d/%d(%d)" % (j, sum(a[x] > b[x] for x in a), len(a), 100 * lost // len(P)))
                print("  ", part, "|", k, "| j: classes where D is behind / classes (share of P lost, %)", " ".join(r))
        print("   most pieces among the j longest: path", [max(pieces(X[:j]) for X in P) for j in range(1, n)], "sqrt j", [isqrt(j) for j in range(1, n)], "three legs", [max(pieces(X[:j]) for _, X in A) for j in range(1, n)])
