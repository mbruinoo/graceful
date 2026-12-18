#!/usr/bin/env python3
"""Leaf repair with other moves. Start: a graceful line of T plus one new leaf in the new end slot.
Moves compared: swap (two dots trade slots), flip (reverse a stretch of consecutive slots),
shift (take one dot out and put it back elsewhere, the dots between sliding one slot).
  python3 leafflip.py small N    exact fewest moves, all trees on 4..N dots, every graceful line,
                                 every leaf position (breadth-first from every graceful line)
  python3 leafflip.py big        the stored 24- and 40-dot lines of tools/meet/leafkit.py:
                                 can one or two moves absorb the leaf? (exact)
"""
import sys, os, itertools
from collections import Counter, deque
def moves(m, kind):
    out = []
    for i, j in itertools.combinations(range(m), 2):
        p = list(range(m))
        if kind == "swap": p[i], p[j] = j, i
        elif kind == "flip": p[i:j + 1] = p[i:j + 1][::-1]
        else:
            q = list(range(m)); q.insert(j, q.pop(i)); out.append(tuple(q))      # i moved up to j
            q = list(range(m)); q.insert(i, q.pop(j)); p = q                      # j moved down to i
        out.append(tuple(p))
    return sorted(set(out))        # each p: new line[k] = old line[p[k]]  (line = dot in each slot)
def ok(E, line):
    pos = {d: k for k, d in enumerate(line)}; return len({abs(pos[a] - pos[b]) for a, b in E}) == len(E)
def small(N):
    import networkx as nx
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from leafrepair import graceful
    kinds = {"swap": ["swap"], "flip": ["flip"], "shift": ["shift"], "swap+flip": ["swap", "flip"], "all three": ["swap", "flip", "shift"]}
    for n in range(4, N + 1):
        m = n + 1; hist = {k: Counter() for k in kinds}; mv = {k: sorted(set(sum((moves(m, x) for x in v), []))) for k, v in kinds.items()}
        for T in nx.nonisomorphic_trees(n):
            E = list(T.edges()); starts = graceful(n, E)
            for v in range(n):
                goals = []
                for g in graceful(m, E + [(v, n)]):
                    line = [0] * m
                    for d, s in enumerate(g): line[s] = d
                    goals.append(tuple(line))
                want = set()
                for st in starts:
                    line = [0] * m
                    for d, s in enumerate(st): line[s] = d
                    line[n] = n; want.add(tuple(line))
                for k in kinds:
                    dist = {g: 0 for g in goals}; q = deque(goals); left = set(want) - set(goals)
                    while q and left:
                        x = q.popleft()
                        for p in mv[k]:
                            y = tuple(x[i] for i in p)
                            if y not in dist: dist[y] = dist[x] + 1; q.append(y); left.discard(y)
                    for w in want: hist[k][dist[w]] += 1
        for k in kinds:
            tot = sum(hist[k].values())
            print("n=%d+leaf %-9s cases %d: %s; worst %d" % (n, k, tot, " ".join("%d:%.0f%%" % (d, 100 * hist[k][d] / tot) for d in sorted(hist[k])), max(hist[k])), flush=True)
def big():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "meet")); import leafkit as K
    for n in (24, 40):
        m = n + 1; sets = {"swap": moves(m, "swap"), "flip": moves(m, "flip"), "shift": moves(m, "shift")}
        for v in K.leaves(n, 1):
            E, s = K.start(n, v); line = [0] * m
            for d, p in enumerate(s): line[p] = d
            res = []
            for k, mv in sets.items():
                best = None
                if ok(E, line): best = 0
                if best is None:
                    one = [tuple(line[i] for i in p) for p in mv]
                    if any(ok(E, y) for y in one): best = 1
                if best is None:
                    for y in one:
                        if any(ok(E, tuple(y[i] for i in p)) for p in mv): best = 2; break
                res.append("%s: %s" % (k, best if best is not None else "more than 2"))
            print("%d dots, leaf on dot %d -> %s" % (n, v, "; ".join(res)), flush=True)
if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "small": small(int(sys.argv[2]))
    elif len(sys.argv) > 1 and sys.argv[1] == "big": big()
    else: print(__doc__)
