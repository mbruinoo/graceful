# Enumerate all splits Q(O) = Y1 + Y2 (|Y1| = |Y2|) with both halves jump multisets.
import sys, itertools, subprocess
from collections import Counter

def Q(O):
    return Counter(s * v for b in O for v in range(1, b + 1) for s in (1, -1))

def major(X):
    n = len(X); xs = sorted(X, reverse=True); s = 0
    for j in range(1, n):
        s += xs[j-1]
        if s > j * (n - j): return False
    xs = sorted(X); s = 0
    for j in range(1, n):
        s += xs[j-1]
        if -s > j * (n - j): return False
    return sum(X) == 0

def halves(q):
    vals = sorted(q)
    n = sum(q.values()) // 2
    for choice in itertools.product(*[range(q[v] + 1) for v in vals]):
        if sum(choice) != n: continue
        if sum(c * v for c, v in zip(choice, vals)) != 0: continue
        Y1 = Counter({v: c for v, c in zip(vals, choice) if c})
        Y2 = q - Y1
        yield Y1, Y2

def is_jm_batch(lists):
    inp = "".join("%d %s\n" % (len(X), " ".join(map(str, X))) for X in lists)
    out = subprocess.run(["./jm"], input=inp, capture_output=True, text=True).stdout.split("\n")
    return [o.startswith("YES") for o in out[:len(lists)]]

def good_splits(O):
    q = Q(O); cands = []
    for Y1, Y2 in halves(q):
        A = sorted(Y1.elements()); B = sorted(Y2.elements())
        if A > B: continue  # unordered
        if major(A) and major(B): cands.append((A, B))
    flat = [x for c in cands for x in c]
    res = is_jm_batch(flat) if flat else []
    return [c for i, c in enumerate(cands) if res[2*i] and res[2*i+1]]

def fmt(Y):
    c = Counter(Y); top = max(abs(v) for v in c)
    s = ""
    for v in range(1, top + 1):
        s += "%d%d " % (c[v], c[-v])
    return s

if __name__ == "__main__":
    O = tuple(map(int, sys.argv[1:]))
    g = good_splits(O)
    print(O, len(g), "good splits")
    for A, B in g:
        print("  Y1:", fmt(A), "| Y2:", fmt(B))
