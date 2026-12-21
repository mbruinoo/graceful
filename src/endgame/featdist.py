"""featdist.py FILE R : for lines with r = R, compare the distribution of each numeric feature on
live lines, dead extendable lines (dynamic) and dead non-extendable lines (static). Prints mean and P(feature=0)."""
import sys, collections
from agg import rows
R = int(sys.argv[2]); keys = ["nT", "nN", "nsg", "W", "Wok", "Wshort", "Wfar", "Wend", "kidsEnd", "missLeaf", "missDeep", "missHubLeaf", "missTip", "ch0", "chp", "chn"]
grp = collections.defaultdict(list)
for d in (x for x in rows([sys.argv[1]]) if x.get("tag") != "SUMMARY"):
    if int(d["r"]) != R: continue
    g = "live" if d["live"] == "1" else ("dyn" if d["ext"] == "1" else "static")
    grp[g].append([int(d[k]) for k in keys])
print("r=%d counts:" % R, {g: len(v) for g, v in grp.items()})
print("| feature | " + " | ".join("%s mean (P=0)" % g for g in ["live", "dyn", "static"]) + " |")
for i, k in enumerate(keys):
    cells = []
    for g in ["live", "dyn", "static"]:
        v = grp[g]; 
        if not v: cells.append("-"); continue
        cells.append("%.2f (%.2f)" % (sum(x[i] for x in v) / len(v), sum(1 for x in v if x[i] == 0) / len(v)))
    print("| %s | %s |" % (k, " | ".join(cells)))
