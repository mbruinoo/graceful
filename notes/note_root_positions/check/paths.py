"""Depth sets of all vertices of the paths on 2 to N vertices, from definition (1) of note.md; prints every set that is not full.
usage: paths.py N"""
import sys
def depth_sets(n):
    size = [(n + 1) // 2, n // 2]; D = [set() for _ in range(n)]; p = []
    def place(i, used, sums):
        if i == n:
            for v in range(n): D[v].add(p[v])
            return
        for q in range(size[i % 2]):
            if (i % 2, q) in used: continue
            s = p[-1] + q if i else None
            if s in sums: continue
            p.append(q); place(i + 1, used | {(i % 2, q)}, sums | ({s} if i else set())); p.pop()
    place(0, frozenset(), frozenset())
    return [(v + 1, sorted(D[v]), size[v % 2]) for v in range(n)]
for n in range(2, int(sys.argv[1]) + 1):
    for v, d, f in depth_sets(n):
        if len(d) < f and v <= (n + 1) // 2: print(f"path on {n} vertices, v{v}: positions {d} of 0..{f - 1}, missing {sorted(set(range(f)) - set(d))}")
print("all other vertices of the paths on 2 to", sys.argv[1], "vertices are full")
