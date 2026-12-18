#!/usr/bin/env python3
"""Leaf repair baseline. Take a graceful line of a tree T on n dots, hang one new dot off any dot v
and put it in the new slot n. How few swaps turn that into a graceful line of the bigger tree?
Exact: the fewest swaps between two lines is (dots) - (cycles of the permutation between them),
minimised over every graceful line of the bigger tree.
  python3 leafrepair.py N [SAMPLE]   all trees on 4..N dots, every leaf position;
                                     every graceful start, or SAMPLE random ones per tree
"""
import sys, random
from collections import Counter
import networkx as nx
def graceful(n, E):
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    out = []; s = [-1] * n; used = [0] * n; seen = [0] * n
    def go(i):
        if i == n: out.append(tuple(s)); return
        for p in range(n):
            if used[p]: continue
            ds = [abs(p - s[w]) for w in adj[i] if w < i]
            if any(seen[d] for d in ds) or len(set(ds)) < len(ds): continue
            used[p] = 1; s[i] = p
            for d in ds: seen[d] = 1
            go(i + 1)
            for d in ds: seen[d] = 0
            used[p] = 0; s[i] = -1
    go(0); return out
def dist(a, b):
    n = len(a); to = [0] * n
    for d in range(n): to[a[d]] = b[d]
    seen = [0] * n; c = 0
    for i in range(n):
        if not seen[i]:
            c += 1
            while not seen[i]: seen[i] = 1; i = to[i]
    return n - c
def main():
    N = int(sys.argv[1]); S = int(sys.argv[2]) if len(sys.argv) > 2 else 0; R = random.Random(1)
    for n in range(4, N + 1):
        hist = Counter(); worst = None
        for T in nx.nonisomorphic_trees(n):
            E = list(T.edges()); starts = graceful(n, E)
            if S and len(starts) > S: starts = R.sample(starts, S)
            for v in range(n):
                G = graceful(n + 1, E + [(v, n)])
                for st in starts:
                    a = st + (n,); d = min(dist(a, g) for g in G); hist[d] += 1
                    if worst is None or d > worst[0]: worst = (d, E, v, st)
        tot = sum(hist.values())
        print("n=%d -> %d dots: %d cases; swaps needed: %s; worst %d (tree %s, leaf on dot %d, start %s)" % (
            n, n + 1, tot, " ".join("%d:%.0f%%" % (k, 100 * hist[k] / tot) for k in sorted(hist)), worst[0], worst[1], worst[2], worst[3]), flush=True)
if __name__ == "__main__": main()
