"""cert.py FILE : tournament of candidate deadness certificates on exact classified lines.
A certificate is valid only if it flags no live line; for valid ones, the share of dead lines it flags."""
import sys, collections
from agg import rows
def parse(d):
    e = {k: (int(v) if v.lstrip("-").isdigit() else v) for k, v in d.items()}
    sg = [tuple(map(int, x.split(":"))) for x in d["sg"].split(",") if x]      # (k, g)
    offs = [tuple(map(int, x.split("/"))) for x in d["offs"].split(",") if x]  # (slot, kids, deg, best offset)
    e["inner_sg"] = sum(1 for k, g in sg if k > 0); e["ks"] = sorted({k for k, g in sg})
    e["noport"] = sum(1 for o in offs if o[3] != 0); e["kidsNoPort"] = sum(o[1] for o in offs if o[3] != 0)
    e["stuck"] = e["nT"] == 0 and e["nN"] == 0
    return e
C = {
 "stuck (no move)": lambda e: e["stuck"],
 "waiting parents without port > inner sorted gaps": lambda e: e["noport"] > e["inner_sg"],
 "children of portless parents > inner sorted gaps": lambda e: e["kidsNoPort"] > e["inner_sg"],
 "children of portless parents > all sorted gaps": lambda e: e["kidsNoPort"] > e["nsg"],
 "no end port, >=2 portless parents, no N": lambda e: e["kidsEnd"] == 0 and e["noport"] >= 2 and e["nN"] == 0,
 "portless parents >= 2 and no N and nT=1": lambda e: e["noport"] >= 2 and e["nN"] == 0 and e["nT"] == 1,
 "missing leaves > number of distinct counts k": lambda e: e["missLeaf"] > len(e["ks"]),
}
st = {k: collections.Counter() for k in C}
for d in (x for x in rows([sys.argv[1]]) if x.get("tag") != "SUMMARY"):
    e = parse(d)
    for k, f in C.items():
        if f(e): st[k][(e["r"], e["live"])] += 1
    for k in C: st[k][("tot", e["r"], e["live"])] += 1
for k in C:
    s = st[k]; rs = sorted({x[1] for x in s if x[0] == "tot"})
    kill = sum(s[(r, 1)] for r in rs)
    print("%-55s %s  %s" % (k, "VALID" if kill == 0 else "killed (%d live lines flagged)" % kill,
          " ".join("r%d: %d/%d dead flagged" % (r, s[(r, 0)], s[("tot", r, 0)]) for r in rs)))
