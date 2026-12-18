#!/usr/bin/env python3
"""Exact least number of dots that must move to absorb a leaf, up to K (see leafexact.cpp).
  python3 leafexact.py SIZE K [LEAVES]      same games as leafnear.py"""
import sys, os, subprocess, random
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "tools", "meet")); import leafkit as K
n = int(sys.argv[1]); L = int(sys.argv[3]) if len(sys.argv) > 3 else 5
for v in random.Random(n).sample(range(n), L):
    E, s = K.start(n, v)
    inp = "%d\n" % (n + 1) + "".join("%d %d\n" % e for e in E) + " ".join(map(str, s)) + "\n"
    r = subprocess.run([os.path.join(here, "leafexact"), sys.argv[2]], input=inp, capture_output=True, text=True).stdout.strip()
    print("%d dots, leaf on dot %d: least dots moved = %s" % (n, v, r), flush=True)
