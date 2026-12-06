# build.py -- assemble core data for J = 8k (k even >= 6) from the explicit hub/leaf formulas (design.py)
# and a Skolem sequence with left-end set design.Pset(k) (found by skbool.py), then check it with check_tree.py.
import json
import sys
from design import hub, leaf_of_hub, Pset
from skbool import solve
from check_tree import full_check


def cores(k, sk):
    J = 8 * k
    H = hub(k)
    L = leaf_of_hub(k)
    q1 = [((sk[d], d, H[d]), [(True, L[H[d]])], J + d) for d in range(1, J + 1)]
    q2 = [((sk[d], d, H[d]), [(True, L[H[d]]), (False, J + d)], J + d) for d in range(1, J + 1)]
    return q1, q2


if __name__ == "__main__":
    t = float(sys.argv[1])
    out = open("certs_J16.jsonl", "a")
    for k in map(int, sys.argv[2:]):
        st, sol = solve(k, t)
        if not sol:
            print(k, 8 * k, st, flush=True)
            continue
        sk = {d: x for d, x in sol.items()}
        q1, q2 = cores(k, sk)
        r1 = full_check(q1, range(1, 21))
        r2 = full_check(q2, range(2, 21))
        print(k, 8 * k, st, "q1:", r1, "q2:", r2, flush=True)
        out.write(json.dumps({"J": 8 * k, "k": k, "skolem_left_end": {str(d): sk[d] for d in sorted(sk)}}) + "\n")
