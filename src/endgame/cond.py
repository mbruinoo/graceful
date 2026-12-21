"""cond.py FILE EXPR... : P(live) and counts for lines split by the value of python expressions over the features."""
import sys, collections
from agg import rows
exprs = sys.argv[2:]
C = collections.Counter()
for d in (x for x in rows([sys.argv[1]]) if x.get("tag") != "SUMMARY"):
    env = {k: (int(v) if v.lstrip("-").isdigit() else v) for k, v in d.items()}
    key = (env["r"],) + tuple(eval(e, {}, env) for e in exprs)
    C[key + (env["live"],)] += 1
keys = sorted({k[:-1] for k in C})
print("| r | " + " | ".join(exprs) + " | live | dead | P(live) |"); print("|---" * (len(exprs) + 4) + "|")
for k in keys:
    l, dd = C[k + (1,)], C[k + (0,)]
    print("| " + " | ".join(str(x) for x in k) + " | %d | %d | %.3f |" % (l, dd, l / (l + dd)))
