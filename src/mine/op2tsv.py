#!/usr/bin/env python3
"""op2tsv.py CLASS < op --opening output > rows for feats (class live size line n tree); lines of full size dropped."""
import sys
c = sys.argv[1]
for l in sys.stdin:
    p = l.split()
    if p[0] == "T": n = p[2]; tr = " ".join(p[3:3 + int(n) - 1])
    elif p[2] != n: print("\t".join((c, p[3], p[2], p[4], n, tr)))
