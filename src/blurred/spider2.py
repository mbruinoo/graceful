# Spider with k legs of 2 nodes (n = 2k+1).  1. exact least max|e| over ALL low/high numberings for k <= 6 (brute force);
# 2. the search's best (./flat) against the proved lower bound ceil((k-2)/6);  3. the explicit graceful numbering.
import itertools, math, random, subprocess, re
def err(lengths, n):
    c = [0]*(n+1)
    for L in lengths: c[L] += 1
    s = m = 0
    for t in range(n-2, -1, -1):
        s += c[t+1]; m = max(m, abs(s-(n-1-t)))
    return m
for k in range(2, 8):
    n = 2*k+1; best = 99
    for x in range(k+1):
        b = [v for v in range(k+1) if v != x]
        for a in itertools.permutations(range(k+1, n)):
            best = min(best, err([h-x for h in a] + [h-l for h, l in zip(a, b)], n))
    print(f"k={k}: exact minimum {best}, bound {max(0, math.ceil((k-2)/6))}")
for k in (13, 20, 25, 31, 50, 62, 80, 101, 200):
    out = subprocess.run(["./flat", str(2*k+1), "spider2", "4", "1"], capture_output=True, text=True).stdout
    print(f"k={k}: search {re.search(r'-> (\d+)', out).group(1)}, bound {math.ceil((k-2)/6)}")
for k in range(1, 2001):
    n = 2*k+1; L = []
    for i in range(1, k+1):
        a, b = 2*k-2*(i-1), 2*i-1; L += [a, abs(a-b)]
    assert sorted(L) == list(range(1, n))
    assert sorted([0] + [2*k-2*i+2 for i in range(1, k+1)] + [2*i-1 for i in range(1, k+1)]) == list(range(n))
print("explicit graceful numbering checked for k <= 2000")
