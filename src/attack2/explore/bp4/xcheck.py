# xcheck.py: cross-check family cores with bp3's three checkers + hook test (certs.verify_core).
import sys, json
sys.path.insert(0, "../bp3")
from certs import verify_core
from family import expand, full, check_idx
from mkcore import build
D = json.load(open(sys.argv[1])); fam = [tuple(f) for f in D["blocks"]]
for i in range(int(sys.argv[2]) + 1):
    K = D["K0"] + i * D["D"]; sol = expand(fam, i); assert check_idx(K, sol) is True
    J, prs, Q = full(K, sol); C, r = build(J, prs, Q)
    print(K, J, verify_core(C, Ms=range(2, 9)), flush=True)
