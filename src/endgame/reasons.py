"""reasons.py FILE... : why a dead line is stuck. For every stuck line (no single insert, no near-miss move):
per waiting parent the nearest sorted gap (offset = actual distance - needed distance), and for the line the stage
at which the near-miss move fails (no one-short pair / no repair gap with the B1 shadow / no parent at D+2)."""
import sys, collections
from agg import rows
P = collections.Counter(); L = collections.Counter(); nl = collections.Counter()
for d in (x for x in rows(sys.argv[1:]) if x.get("tag") != "SUMMARY"):
    if d["live"] != "0" or d["nT"] != "0" or d["nN"] != "0": continue
    r = min(int(d["r"]), 4); nl[r] += 1
    sg = [tuple(map(int, x.split(":"))) for x in d["sg"].split(",") if x]
    inner = sum(1 for k, g in sg if k > 0)
    for o in [tuple(map(int, x.split("/"))) for x in d["offs"].split(",") if x]:
        if inner == 0: why = "only the two end gaps are sorted"
        elif o[3] == -1: why = "nearest sorted gap one dot short"
        elif o[3] == 1: why = "nearest sorted gap one dot too far"
        else: why = "every sorted gap off by 2 or more"
        P[(r, why)] += 1
    if "b4" not in d or r < 2: continue
    b4, sh, npar = int(d["b4"]), int(d["shad"]), int(d["npar"])
    L[(r, "N: no parent one dot short of a sorted gap (B4 fails)" if b4 == 0 else
          "N: one-short leaf possible, no repair gap with the B1 shadow" if sh == 0 else
          "N: repair gap exists, no waiting dot at distance D+2" if npar == 0 else "N: (generator mismatch)")] += 1
rs = sorted(nl)
print("stuck dead lines by r:", dict(nl))
for C, title in ((P, "per waiting parent: why no single insert"), (L, "per line: where the near-miss move fails")):
    print("\n| %s | " % title + " | ".join("r=%s%s" % (r, "+" if r == 4 else "") for r in rs) + " |"); print("|---" * (len(rs) + 1) + "|")
    for why in sorted({k[1] for k in C}):
        print("| %s | " % why + " | ".join("%d (%.0f%%)" % (C[(r, why)], 100 * C[(r, why)] / max(1, sum(v for k, v in C.items() if k[0] == r))) for r in rs) + " |")
