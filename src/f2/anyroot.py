#!/usr/bin/env python3
"""anyroot.py N: all trees on N dots, over all roots on slot 0 (class A, out/lfam): is there a root with a line on which every leaf not hanging on the root (and not the root) is last, up to symmetry? Also: can that root be a leaf? Stars left out."""
import sys, subprocess, collections
N = int(sys.argv[1]); LEAF = len(sys.argv) > 2; K, M = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1); inp = [l.split()[1] for l in subprocess.run([sys.executable, "allgen.py", str(N), "-1"], capture_output=True, text=True).stdout.splitlines()]
def adj(t):
    A = {}; st = []; k = 0
    for ch in t:
        if ch == "(":
            A[k] = []
            if st: A[k].append(st[-1]); A[st[-1]].append(k)
            st.append(k); k += 1
        else: st.pop()
    return A
def enc(A, r, p=-1): return "(" + "".join(sorted(enc(A, y, r) for y in A[r] if y != p)) + ")"
def free(t): A = adj(t); return min(enc(A, r) for r in A)
if LEAF: inp = [t for t in inp if len(adj(t)[0]) == 1]   # second argument: leaf roots only; then shard K of M (by free tree)
if M > 1: import zlib; inp = [t for t in inp if zlib.crc32(free(t).encode()) % M == K]
G = collections.defaultdict(lambda: [0, 0, 0]); w = subprocess.run(["out/lfam"], input="\n".join(inp), capture_output=True, text=True).stdout
for l in w.splitlines():
    t = l.split()[0]; u = " orb 0 " not in l; g = G[free(t)]; leaf = len(adj(t)[0]) == 1; g[0] += u; g[1] += u and leaf; g[2] += u and not leaf
print("n=%d trees %d (rooted %d) | no root works: %d | no leaf root works: %d %s | no inner root works: %d %s" % (N, len(G), len(inp), sum(not g[0] for g in G.values()), sum(not g[1] for g in G.values()), [t for t, g in G.items() if not g[1]][:3], sum(not g[2] for g in G.values()), [t for t, g in G.items() if not g[2]][:3]))
