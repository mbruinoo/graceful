"""Referee BN: buildable placements of the corona of K_{1,k} with the centre at label 0 (k=3,4,5), versus Theorem D's."""
import sys
sys.argv = [sys.argv[0], "12"]
import bsearch as B
from thmd import run_conveyor, Mof
for k in (3, 4, 5):
    nv = 2 * k + 2
    lev = B.levels[nv - 2]
    hits = [P for P in lev if B.dia4_params(P, nv) == (1, (1,) * k)]
    ok, msg, lab2v, edges = run_conveyor(1, (1,) * k, Mof((1,) * k) + 1)
    pos = {v: i for i, v in enumerate(lab2v)}
    D = frozenset(tuple(sorted((pos[u], pos[v]))) for u, v in edges)
    print(f"k={k}: buildable placements with centre at 0: {len(hits)}; Theorem D placement among them: {D in hits}; D = {sorted(D)}")
