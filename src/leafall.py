#!/usr/bin/env python3
"""Kill test for bounded leaf repair: EVERY tree on n dots, EVERY graceful line of it, EVERY leaf position.
Fewest dots that must change slot (leaf starts on the new end slot), by comparing with every graceful line of
the bigger tree.   python3 leafall.py N      (all n from 4 to N; n = 9 takes a few minutes)
"""
import sys
from collections import Counter
import networkx as nx
from leafrepair import graceful
for n in range(4, int(sys.argv[1]) + 1):
    hist = Counter(); worst = None
    for T in nx.nonisomorphic_trees(n):
        E = list(T.edges()); starts = graceful(n, E)
        for v in range(n):
            G = graceful(n + 1, E + [(v, n)])
            # index goals by (dot, slot) for speed: count agreements
            for st in starts:
                a = st + (n,); best = n + 1
                for g in G:
                    d = 0
                    for x, y in zip(a, g):
                        if x != y:
                            d += 1
                            if d >= best: break
                    if d < best:
                        best = d
                        if best == 0: break
                hist[best] += 1
                if worst is None or best > worst[0]: worst = (best, E, v, st)
    tot = sum(hist.values())
    print("n=%d: %d games; dots moved: %s; worst %d (tree %s, leaf on dot %d, line %s)" % (n, tot, " ".join("%d:%d" % (k, hist[k]) for k in sorted(hist)), worst[0], worst[1], worst[2], worst[3]), flush=True)
