# runall.py -- re-check every stored certificate: Core Lemma hypotheses (verify_core) and the realised
# placements against the definition (check3) for M = q..Mmax.
#   python3 runall.py certs_A3.jsonl [Mmax]
import sys, json
from verify_core import verify
from coresat import realise
from check3 import check

fn = sys.argv[1]; Mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 50
seen = {}
for line in open(fn):
    C = json.loads(line); C["core"] = [(p, [tuple(x) for x in l], d) for p, l, d in C["core"]]
    seen[C["J"]] = C
bad = []
for J in sorted(seen):
    C = seen[J]
    v = verify(C)
    r = {check(J, C["A"], M, realise(C, M)) for M in range(C["q"], Mmax + 1)}
    if v != "ok" or r != {"ok"}: bad.append((J, v, r))
print(fn, "J =", sorted(seen), "M = q..%d" % Mmax, "failures:", bad)
