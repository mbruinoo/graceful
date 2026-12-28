#!/usr/bin/env python3
"""Every tree on n nodes has >= n/(4k) leaves or >= n/(4k) disjoint bare paths of k nodes (degree-2 nodes).
python3 unavoidable.py 18   checks all trees on n <= 18 (free trees by Wright-Richmond-Odlyzko-McKay)."""
import sys
def trees(n):
    def nxt(p, q=None):
        if q is None:
            q = len(p) - 1
            while p[q] == 1: q -= 1
        if q == 0: return None
        i = q - 1
        while p[i] != p[q] - 1: i -= 1
        r = p[:]
        for k in range(q, len(p)): r[k] = r[k - q + i]
        return r
    def split(l):
        one = [i for i, x in enumerate(l) if x == 1]
        m = one[1] if len(one) > 1 else len(l)
        return [l[i] - 1 for i in range(1, m)], [0] + l[m:]
    def fix(c):
        while c is not None:
            left, rest = split(c)
            hl, hr = max(left), max(rest)
            ok = hr >= hl
            if ok and hr == hl:
                if len(left) > len(rest) or (len(left) == len(rest) and left > rest): ok = False
            if ok: return c
            p = len(left); new = nxt(c, p)
            if c[p] > 2:
                h = max(split(new)[0]); suf = list(range(1, h + 2)); new[-len(suf):] = suf
            c = new
        return None
    if n < 4:
        yield list(range(n)); return
    c = list(range(n // 2 + 1)) + list(range(1, (n + 1) // 2))
    while c is not None:
        c = fix(c)
        if c is not None:
            yield c; c = nxt(c)
def adj(levels):
    a = [[] for _ in levels]; last = {}
    for i, l in enumerate(levels):
        if i: a[i].append(last[l - 1]); a[last[l - 1]].append(i)
        last[l] = i
    return a
def check(a):
    n = len(a); leaves = sum(len(x) == 1 for x in a); seen = set(); segs = []
    for v in range(n):
        if len(a[v]) == 2 and v not in seen:
            seen.add(v); st = [v]; c = 0
            while st:
                u = st.pop(); c += 1
                for w in a[u]:
                    if len(a[w]) == 2 and w not in seen: seen.add(w); st.append(w)
            segs.append(c)
    return all(4*k*leaves >= n or 4*k*sum(s // k for s in segs) >= n for k in range(1, n + 1))
if __name__ == '__main__':
    for n in range(2, int(sys.argv[1]) + 1):
        T = bad = 0
        for l in trees(n):
            T += 1; bad += not check(adj(l))
        print(n, T, 'trees', bad, 'bad', flush=True)
