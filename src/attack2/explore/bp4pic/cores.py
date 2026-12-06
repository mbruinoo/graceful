# cores.py: for a family file, expand it at K = K0 + D*i (i = 0..imax), build the frame + dominoes
# BP_J solution and the A = 3 core with bp4's code (family.full, mkcore.verify; read-only import),
# and report whether the core verifies for M = 2..Mmax.   usage: python3 cores.py FAMILY.json imax Mmax
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bp4"))
from family import expand, check_idx, full
from mkcore import verify

F = json.load(open(sys.argv[1])); imax = int(sys.argv[2]); Ms = range(2, int(sys.argv[3]) + 1)
bad = []
for i in range(imax + 1):
    K = F["K0"] + i * F["D"]; sol = expand([tuple(b) for b in F["blocks"]], i)
    r = check_idx(K, sol)
    if r is not True: bad.append((K, "idx " + r)); continue
    J, prs, Q = full(K, sol); ok, C = verify(J, prs, Q, Ms)
    print("K", K, "J", J, "core", "verified" if ok is True else ok, flush=True)
    if ok is not True: bad.append(K)
print("bad", bad)
