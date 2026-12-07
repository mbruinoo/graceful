#!/usr/bin/env python3
"""sweep3.py CONTJSONL MITM3BIN start step [n] : mitm3 (p = 3 thin legs) over continuum solutions;
walk filter from env WALKF.  Prints realised residue classes."""
import sys, json
import mitm3
lines = [l for l in open(sys.argv[1]) if l.startswith("[")]
binary, start, step = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
n = int(sys.argv[5]) if len(sys.argv) > 5 else len(lines)
done = 0
for i in range(start, len(lines), step):
    if done >= n:
        break
    done += 1
    cont = json.loads(lines[i])
    f = mitm3.run(cont, binary, None, 50, stop_first=False, quiet=True)
    print(i, "classes", sorted(f), flush=True)
    for K, sol in f.items():
        print("SOL", i, K, json.dumps(sol), flush=True)
