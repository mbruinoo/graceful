"""cuts.py a b beta j n0 lo hi : for all words of the class with lo..hi nodes and every node v: is there a cut as in the step (section 3 of WRITEUP.md) with both pieces >= n0 nodes?  Prints pairs without one, per size."""
import sys
from functools import lru_cache
a, b, be, j, n0, lo, hi = (list(map(int, sys.argv[1:8])) if __name__ == "__main__" else [2, 3, 1, 4, 17, 0, 0])
def grow(N):
    """words by size, class closed under taking prefixes"""
    by = {0: [("", 0, 0, 0, 0)]}  # word, run, count, min, max
    for n in range(0, N + 1):
        for w, r, c, mn, mx in by.get(n, []):
            for ch in "01":
                rr = r + 1 if w and w[-1] == ch else 1
                if rr > (a if ch == "0" else b): continue
                cc = c + ((-1 if len(w) & 1 else 1) if ch == "0" else 0); m1 = min(mn, cc); m2 = max(mx, cc)
                if m2 - m1 > be: continue
                k = n + 1 + (ch == "1")
                if k <= N: by.setdefault(k, []).append((w + ch, rr, cc, m1, m2))
        if n + 1 < lo and n in by and n: pass
    return by
def bad(w):
    L = len(w); pre = [(0, 0)]
    for i, ch in enumerate(w):
        s = [pre[-1][0], pre[-1][1]]; s[i & 1] += 1
        if ch == "1": s[1 - (i & 1)] += 1
        pre.append(tuple(s))
    T = pre[-1]; out = []
    for i in range(L):
        for leaf in ([0, 1] if w[i] == "1" else [0]):
            R = (i & 1) ^ leaf; ok = False
            for c in range(2, L - 1):
                x = pre[c]; y = (T[0] - x[0], T[1] - x[1])
                if sum(x) < n0 or sum(y) < n0: continue
                P = (c - 1) & 1; Q = 1 - P
                if (c <= i - 1 and x[R] <= y[R] and y[Q] - x[P] <= j) or (c >= i + 2 and x[R] >= y[R] and x[P] - y[Q] <= j): ok = True; break
            if not ok: out.append((i, leaf))
    return out
if __name__ == "__main__":
    by = grow(hi)
    for n in range(lo, hi + 1):
        B = 0; ex = []; W = by.get(n, [])
        for t in W:
            o = bad(t[0]); B += len(o)
            if o and len(ex) < 3: ex.append((t[0], o[:2]))
        print("n=%d words %d pairs %d without a usable cut %d %s" % (n, len(W), n * len(W), B, ex)); sys.stdout.flush()
