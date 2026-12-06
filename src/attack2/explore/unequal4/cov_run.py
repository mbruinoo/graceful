# cov_run.py -- coverage tables for small J: Deal Lemma with each available core vs. windows rule.
import sys, json
from itertools import combinations_with_replacement as cwr
from coverage import *
def windows_rule(J, sizes, kind):
    """kind 'odd': all partial multiplicity sums N_j odd; 'even': N_j in {1,4,6,...}"""
    vs = sorted(set(sizes), reverse=True); N = 0; ok = True
    for v in vs:
        N += sizes.count(v)
        if kind == "odd" and N % 2 == 0: ok = False
        if kind == "even" and not (N == 1 or (N % 2 == 0 and N >= 4)): ok = False
    return ok
cores = {}
for J in (5, 7): cores.setdefault(J, []).append(core_odd(J))
q1 = stored("stems3/certs_A4.jsonl")
for J in (3, 4, 5, 6, 7, 8): cores.setdefault(J, []).append(q1[J])
cores.setdefault(8, []).append(stored("a4even/certs_A4even.jsonl")[8])
rng = {3: 7, 4: 5, 5: 4, 6: 3, 7: 3, 8: 3}
out = []
for J in sorted(cores):
    for sz in cwr(range(rng[J], 0, -1), J):
        sz = list(sz); rec = {"J": J, "sizes": sz}
        for C in cores[J]:
            key = "%s_q%d" % ("thm" if C["src"].startswith("Thm") else "cert" if "stems3" in C["src"] else "ev", C["q"])
            r, d = deal_cover(C, sz); rec[key] = r
        out.append(rec)
with open("coverage.jsonl", "w") as f:
    for r in out: f.write(json.dumps(r) + "\n")
for J in sorted(cores):
    rs = [r for r in out if r["J"] == J]
    keys = [k for k in rs[0] if k not in ("J", "sizes")]
    print("J=%d vectors=%d" % (J, len(rs)), {k: sum(1 for r in rs if r[k]) for k in keys},
          "union", sum(1 for r in rs if any(r[k] for k in keys)), "unknown", sum(1 for r in rs for k in keys if r[k] is None))
