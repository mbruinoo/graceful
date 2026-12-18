#!/usr/bin/env python3
"""Breadth pass for leaf repair. For each seed: a random tree on N dots (dot i joins a random earlier dot),
a graceful line of it (found by leafnear from a random start), then for LEAVES random leaf positions the exact
fewest dots that must move to absorb the leaf, up to K (leafchase, the damage-following exact check). One line per game, then a tally.
  python3 leafsweep.py N SEED_FROM SEED_TO K [LEAVES] [JOBS]     needs ./leafnear and ./leafchase built
SHAPE=path|binary|spider|caterpillar|lobster python3 leafsweep.py ...   that one tree instead of random ones
LEAVES=1 python3 leafsweep.py ...   only dots of degree 1 (tree leaves, the new one included) may move
"""
import sys, os, subprocess, random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__))
N, A, B, K = (int(x) for x in sys.argv[1:5]); L = int(sys.argv[5]) if len(sys.argv) > 5 else 10; J = int(sys.argv[6]) if len(sys.argv) > 6 else 4
def run(prog, args, inp): return subprocess.run([os.path.join(here, prog)] + args, input=inp, capture_output=True, text=True).stdout.strip().split("\n")
def inst(E, s): return "%d\n" % len(s) + "".join("%d %d\n" % e for e in E) + " ".join(map(str, s)) + "\n"
def repeats(E, s): return len(E) - len({abs(s[a] - s[b]) for a, b in E})
def one(seed):
    r = random.Random(seed * 100003 + N); E = [(r.randrange(i), i) for i in range(1, N)]; s = list(range(N)); r.shuffle(s)
    sh = os.environ.get("SHAPE", "")     # same tree for every seed; the seed then only changes the starting line and the leaves
    if sh == "path": E = [(i - 1, i) for i in range(1, N)]
    elif sh == "binary": E = [((i - 1) // 2, i) for i in range(1, N)]
    elif sh == "spider": E = [(0 if i <= 3 else i - 3, i) for i in range(1, N)]
    elif sh == "caterpillar": E = [(i - 1, i) for i in range(1, N // 2)] + [(i - N // 2, i) for i in range(N // 2, N)]
    elif sh == "lobster": E = [(i - 1, i) for i in range(1, N // 3)] + [(i - N // 3, i) for i in range(N // 3, 2 * (N // 3))] + [(i - N // 3, i) for i in range(2 * (N // 3), N)]
    line = None
    for t in range(6):
        o = run("leafnear", [str(4000000 * (t + 1) * max(1, N // 40)), "4", str(seed + t)], inst(E, s))
        if o[0] != "none": line = [int(x) for x in o[1].split()]; break
    if line is None or repeats(E, line): return ["N=%d seed %d: no graceful line found, skipped" % (N, seed)], []
    rows, res = [], []
    for v in r.sample(range(N), min(L, N)):
        o = run("leafchase", [str(K)] + (["leaves"] if os.environ.get("LEAVES") else []), inst(E + [(v, N)], line + [N]))[0]
        res.append(o.split()[0] if not o.startswith("more") else ">%d" % K)
        rows.append("N=%d seed %d leaf on %d (degree %d before): %s" % (N, seed, v, sum(v in e for e in E), o))
    return rows, res
tally = Counter()
with ThreadPoolExecutor(J) as ex:
    for rows, res in ex.map(one, range(A, B + 1)):
        print("\n".join(rows), flush=True); tally.update(res)
tot = sum(tally.values())
print("TALLY N=%d seeds %d..%d K=%d games %d: %s" % (N, A, B, K, tot, "  ".join("%s:%d" % (k, tally[k]) for k in sorted(tally, key=lambda x: (x[0] == ">", int(x.strip(">")))))))
