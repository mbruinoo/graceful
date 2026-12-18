#!/usr/bin/env python3
"""Tree meet, moves table: the kit. One file, no dependencies.

A tree with n dots sits on a line of n slots, one dot per slot. Each edge gets a number: the
distance between its two ends. The line is FINISHED when every edge number is different.
One MOVE swaps two dots. The score is how many moves your rule needs, from a random start.

Your entry is a file rule.py with one function:

    def move(edges, slot):      # edges: list of (a, b); slot[d] = slot of dot d (do not modify)
        return (d1, d2)         # the two dots to swap next

It is called once per move until the line is finished. It may keep notes between calls and
use randomness. Each call must return within LIMIT seconds, and a tree is abandoned after
CAP*n moves; either way that tree scores CAP*n. Every swap you return counts as a move.

  python3 rulekit.py run rule.py              practice ladder (sizes 8 12 16 24 40), seed 1
  python3 rulekit.py run rule.py 7 12 40 60   seed 7, sizes 12 40 60
  python3 rulekit.py show rule.py 12          print every move of one 12-dot game
"""
import importlib.util, random, sys, time
LIMIT, CAP = 0.1, 30
def tree(n, seed):
    r = random.Random(seed * 1000 + n); E = [(r.randrange(i), i) for i in range(1, n)]
    s = list(range(n)); r.shuffle(s); return E, s
def clashes(E, s): return len(E) - len({abs(s[a] - s[b]) for a, b in E})
def play(path, n, seed, show=False):
    spec = importlib.util.spec_from_file_location("rule_%d_%d" % (n, seed), path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)   # fresh notes per tree
    E, s = tree(n, seed); k = 0; random.seed(seed)
    while clashes(E, s) and k < CAP * n:
        t = time.perf_counter(); a, b = m.move(list(E), list(s)); dt = time.perf_counter() - t
        if dt > LIMIT: return CAP * n, "over the time limit on move %d (%.2fs)" % (k + 1, dt)
        if not (0 <= a < n and 0 <= b < n and a != b): return CAP * n, "bad move %r" % ((a, b),)
        s[a], s[b] = s[b], s[a]; k += 1
        if show: print("move %d: swap dots %d and %d -> %d repeated" % (k, a, b, clashes(E, s)))
    return (k, "finished") if not clashes(E, s) else (CAP * n, "abandoned at the cap")
def main(a):
    if len(a) < 2 or a[0] not in ("run", "show"): print(__doc__); return
    if a[0] == "show": print(play(a[1], int(a[2]), int(a[3]) if len(a) > 3 else 1, True)); return
    seed = int(a[2]) if len(a) > 2 else 1; sizes = [int(x) for x in a[3:]] or [8, 12, 16, 24, 40]
    tot = 0
    for n in sizes:
        k, why = play(a[1], n, seed); tot += k; print("%3d dots: %5d moves  (%s)" % (n, k, why))
    print("total %d moves, seed %d" % (tot, seed))
if __name__ == "__main__": main(sys.argv[1:])
