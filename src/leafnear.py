#!/usr/bin/env python3
"""How many dots must move to absorb one new leaf? For the stored finished lines in
tools/meet/leafkit.py, hang a leaf on a dot, and search (leafnear.cpp) for the graceful line of the
bigger tree that keeps the most dots where they were. Prints an upper bound per game.
  python3 leafnear.py SIZE [ITERS] [RESTARTS] [LEAVES]     e.g.  python3 leafnear.py 40
"""
import sys, os, subprocess
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "tools", "meet")); import leafkit as K
n = int(sys.argv[1]); it = sys.argv[2] if len(sys.argv) > 2 else "20000000"; rs = sys.argv[3] if len(sys.argv) > 3 else "8"
L = int(sys.argv[4]) if len(sys.argv) > 4 else 5; out = []
import random
for v in random.Random(n).sample(range(n), L):
    E, s = K.start(n, v)
    inp = "%d\n" % (n + 1) + "".join("%d %d\n" % e for e in E) + " ".join(map(str, s)) + "\n"
    r = subprocess.run([os.path.join(here, "leafnear"), it, rs, os.environ.get("SEED", "1")], input=inp, capture_output=True, text=True).stdout.split("\n")
    if r[0] == "none": print("%d dots, leaf on dot %d: no graceful line found" % (n, v), flush=True); continue
    t = [int(x) for x in r[1].split()]
    assert K.repeats(E, t) == 0 and sum(a != b for a, b in zip(s, t)) == int(r[0])
    out.append(int(r[0])); print("%d dots, leaf on dot %d: %d dots moved" % (n, v, int(r[0])), flush=True)
if out: print("%d dots: moved %s; least %d, most %d of %d" % (n, sorted(out), min(out), max(out), n + 1))
