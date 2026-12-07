"""Negative controls for zz_index.check: perturbed tables must fail; K = 11 (i = -1)."""
import json, copy, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from zz_index import check

tab = json.load(open(sys.argv[1]))
print("i = -1 (K = %d):" % (tab["K0"] - tab["D"]), check(tab, "J3", -1)[0] if all(
    b[3] - b[6] >= 1 for b in tab["blocks"]) else "a block is empty at i = -1")
caught = 0; tot = 0
for r in range(len(tab["blocks"])):
    for col in (1, 2, 4, 5, 6):
        for d in (-1, 1):
            t = copy.deepcopy(tab); t["blocks"][r][col] += d
            tot += 1
            if any(not check(t, "J3", i)[0] for i in range(0, 6)):
                caught += 1
print(f"perturbations rejected: {caught}/{tot}")
