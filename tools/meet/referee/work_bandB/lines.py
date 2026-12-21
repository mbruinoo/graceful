# Enumerate lines (trees drawn on slots 0..n-1) with a prescribed multiset of bracket lengths.
import sys
def lines_with(n, lengths):
    L = sorted(lengths, reverse=True)
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    edges = []
    out = []
    def rec(i, laststart):
        if i == len(L):
            out.append(tuple(edges)); return
        d = L[i]
        lo = laststart + 1 if (i > 0 and L[i-1] == d) else 0
        for a in range(lo, n - d):
            ra, rb = find(a), find(a + d)
            if ra == rb: continue
            parent[ra] = rb  # no path compression, so undo is a single reset
            edges.append((a, a + d))
            rec(i + 1, a)
            edges.pop(); parent[ra] = ra
    rec(0, -1)
    return out
def graceful_lines(n):
    return lines_with(n, list(range(1, n)))
def band_lines(n):
    """yield (D, M, line) for every one-band line on n dots: lengths 1..n-1, D doubled, M missing, D != M"""
    for D in range(1, n):
        for M in range(1, n):
            if D == M: continue
            ls = [x for x in range(1, n) if x != M] + [D]
            for ln in lines_with(n, ls):
                yield D, M, ln
def insert(n, line, g, p):
    sh = lambda x: x if x < g else x + 1
    return [(sh(a), sh(b)) for a, b in line] + [(g, sh(p))]
def lens(line):
    return sorted(abs(a - b) for a, b in line)
if __name__ == "__main__":
    for n in range(2, 10):
        print(n, len(graceful_lines(n)))
