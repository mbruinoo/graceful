# single.py: solve the index problem at one K (any block shape, CP-SAT feasibility) and save the
# arcs as a one-member "family" (D = 2, all slopes 0) so that cert.py / bp4 family.py can check it.
#   usage: python3 single.py K secs
import sys, json
from minblocks import solve

K, secs = int(sys.argv[1]), float(sys.argv[2])
st, sol, nc, lb = solve(K, secs, weight=lambda c: 0, workers=1)
print("K", K, st)
if sol:
    json.dump(dict(K0=K, D=2, blocks=[[p, s, v, n, 0, 0, 0] for p, s, v, n in sol]), open(f"single_{K}.json", "w"))
