# small.py: single-K solutions of the index problem (idx.py) for small K, written as a "family" with
# zero slopes (one block per domino) so that check5.py / prove.py / family.py can read them.
import sys, json
from idx import solve
for K in [int(a) for a in sys.argv[1].split(",")]:
    st, sol = solve(K, secs=float(sys.argv[2]))
    print(K, 4 * K + 3, st, flush=True)
    if sol: json.dump(dict(K0=K, D=2, blocks=[(p, u, v, 1, 0, 0, 0) for u, p, v in sol]), open(f"single_K{K}.json", "w"))
