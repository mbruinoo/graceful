#!/usr/bin/env python3
"""Leaf repair with a free gap. Take a graceful line of T. Open a gap anywhere (old dots keep their order; those at
or right of the gap shift one slot), put the new leaf in the gap, then count the fewest dots that must still change
slot to make the line graceful (leafchase, exact up to K). Reports the best gap per game, next to the old measure
(leaf at the far end = gap N).
  python3 leafgap.py N SEED_FROM SEED_TO K [LEAVES] [JOBS]      SHAPE=path etc. as in leafsweep.py
"""
import sys, os, subprocess, random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__))
N, A, B, K = (int(x) for x in sys.argv[1:5]); L = int(sys.argv[5]) if len(sys.argv) > 5 else 10; J = int(sys.argv[6]) if len(sys.argv) > 6 else 4
def run(prog, args, inp): return subprocess.run([os.path.join(here, prog)] + args, input=inp, capture_output=True, text=True).stdout.strip().split("\n")
def inst(E, s): return "%d\n" % len(s) + "".join("%d %d\n" % e for e in E) + " ".join(map(str, s)) + "\n"
def one(seed):
    r = random.Random(seed * 100003 + N); E = [(r.randrange(i), i) for i in range(1, N)]; s = list(range(N)); r.shuffle(s)
    sh = os.environ.get("SHAPE", "")
    if sh == "path": E = [(i - 1, i) for i in range(1, N)]
    elif sh == "binary": E = [((i - 1) // 2, i) for i in range(1, N)]
    elif sh == "spider": E = [(0 if i <= 3 else i - 3, i) for i in range(1, N)]
    elif sh == "caterpillar": E = [(i - 1, i) for i in range(1, N // 2)] + [(i - N // 2, i) for i in range(N // 2, N)]
    line = None
    for t in range(6):
        o = run("leafnear", [str(4000000 * (t + 1) * max(1, N // 40)), "4", str(seed + t)], inst(E, s))
        if o[0] != "none": line = [int(x) for x in o[1].split()]; break
    if line is None: return [], []
    rows, res = [], []
    for v in r.sample(range(N), min(L, N)):
        E2 = E + [(v, N)]; best, bg, end = K + 1, None, None
        for g in list(range(N, -1, -1)):
            s2 = [x + 1 if x >= g else x for x in line] + [g]
            o = run("leafchase", [str(min(K, best - 1) if g != N else K)], inst(E2, s2))[0]
            d = None if o.startswith("more") else int(o.split()[0])
            if g == N: end = d
            if d is not None and d < best: best, bg = d, g
            if best == 0: break
        rows.append("N=%d seed %d leaf on %d: far end %s; best gap %s -> %s" % (N, seed, v, end if end is not None else ">%d" % K, bg, best if bg is not None else ">%d" % K))
        res.append((end, best if bg is not None else None))
    return rows, res
te, tg = Counter(), Counter()
with ThreadPoolExecutor(J) as ex:
    for rows, res in ex.map(one, range(A, B + 1)):
        if rows: print("\n".join(rows), flush=True)
        for e, g in res: te[e if e is not None else 99] += 1; tg[g if g is not None else 99] += 1
f = lambda t: "  ".join("%s:%d" % (k if k != 99 else ">%d" % K, t[k]) for k in sorted(t))
print("TALLY N=%d %s games %d\n  leaf at the far end: %s\n  leaf in the best gap: %s" % (N, os.environ.get("SHAPE", "random"), sum(te.values()), f(te), f(tg)))
