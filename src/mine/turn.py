#!/usr/bin/env python3
"""turn.py < rows > rows: keep the lines with a gap under every bracket, and turn them over (reverse the two blocks)."""
import sys
for l in sys.stdin:
    c, live, s, line, n, tr = l.rstrip("\n").split("\t"); at = line.split(","); pos = {v: i for i, v in enumerate(at)}
    B = [sorted((pos[a], pos[b])) for a, b in (e.split("-") for e in tr.split()) if a in pos and b in pos]; lo = max(a for a, b in B) + 1; hi = min(b for a, b in B)
    if lo <= hi: print("\t".join((c, live, s, ",".join(at[:lo][::-1] + at[lo:][::-1]), n, tr)))
