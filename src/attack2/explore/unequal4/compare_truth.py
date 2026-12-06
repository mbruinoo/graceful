# compare_truth.py -- for J = 3..7: truth (truth*.jsonl, CP-SAT on the whole tree) vs. what the written
# theorems cover (U.6* for odd J with the 22.8 core / J=3 stored core; U.7-type windows for the stored
# q=1 cores at J = 4, 6) vs. exact Deal-Lemma coverage with the known cores (computer).
import json, glob
from collections import Counter, defaultdict
from coverage import deal_cover
from rules import star_rule
from lib import *
truth = {}
for fn in sorted(glob.glob("truth*.jsonl")):
    for l in open(fn):
        r = json.loads(l); key = (r["J"], tuple(r["sizes"]))
        if r["status"] != "timeout" or key not in truth: truth[key] = r["status"]
q1 = stored("stems3/certs_A4.jsonl")
cores = {3: [q1[3]], 4: [q1[4]], 5: [core_odd(5), q1[5]], 6: [q1[6]], 7: [core_odd(7), q1[7]]}
from rules import consec_rows
consec = {}
for l in open("consec_cores.jsonl"):
    Cc = json.loads(l); consec[Cc["J"]] = Cc; cores[Cc["J"]].append(Cc)
def windows_cert(J, sz):
    """rows {hub of shift 0} and all hubs (stored q=1 cores, J = 4, 6 also the size-4 row of J = 6)."""
    Ns = {4: (1, 4), 6: (1, 4, 6)}[J]
    vs = sorted(set(sz), reverse=True); N = 0
    for v in vs:
        N += sz.count(v)
        if N not in Ns: return False
    return min(sz) >= 1
rows = defaultdict(Counter); miss = defaultdict(list)
for (J, sz), st in sorted(truth.items()):
    sz = list(sz); c = rows[J]; c["vectors"] += 1; c["truth_" + st] += 1
    if J in (3, 5, 7):
        C = q1[3] if J == 3 else core_odd(J); th = star_rule(sz, C["q"], (J - 1) // 2) is not None
    else: th = windows_cert(J, sz)
    c["theorem(U.5-U.7)"] += th
    cs = Cc_ok = (J in consec and consec_rows(consec[J], sz) is not None)
    c["+consec cores (21.5 argument)"] += bool(th or cs)
    ex = any(deal_cover(C, sz)[0] for C in cores[J])
    c["deal_exact"] += ex
    if st == "yes" and not ex: miss[J].append(sz)
for J in sorted(rows): print("J=%d" % J, dict(rows[J]))
for J in sorted(miss): print("J=%d: placement exists but no known core's Deal covers it, e.g." % J, miss[J][:8], "(%d)" % len(miss[J]))
