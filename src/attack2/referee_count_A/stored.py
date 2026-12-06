# Test the claimed identities on every stored core.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from core import hyp, updown, tree_ok, load

E = os.path.join(os.path.dirname(__file__), "..", "explore")
files = ["stems3/certs_A3.jsonl", "stems3/certs_A3q1.jsonl", "stems3/certs_A4.jsonl",
         "a4even/certs_A4even.jsonl", "m1a4/certs_m1.jsonl"]

for fn in files:
    cores = load(os.path.join(E, fn))
    nbad = 0; lines = []
    for J, A, q, core in cores:
        noP = core[0][2] is None
        h = hyp(J, A, q, core, needP=not noP)
        good = all(v for k, v in h.items() if k in "TBSKOP")
        trees = all(tree_ok(J, A, q, core, M) for M in ([q] if noP else [q, q + 1, q + 3]))
        U, Dn = updown(core)
        s = h["s"]; onesided = (s == q * J)
        info = dict(J=J, q=q, s=s, ok=good and trees, U=U, Dn=Dn)
        if A == 4 and q == 1 and onesided:
            Sb2 = sum(p[1] for p, _, _ in core); Sh = sum(p[3] for p, _, _ in core)
            info["a1"] = (2 * Sb2 + Sh == 4 * J * J)
            info["a2"] = (2 * 2 * Dn == 3 * Sh - 4 * J * J - 2 * J)   # 2Dn = 1.5 Sh - 2J^2 - J, times 2
            info["Sh"] = Sh
            if not noP: info["Up=J"] = (U == J)
        if A == 3:
            info["s>=(J-1)/2"] = (2 * s >= J - 1)
        if not info["ok"]: nbad += 1
        lines.append(info)
    print("==", fn, len(cores), "cores; failing hypotheses/tree:", nbad)
    for i in lines: print("  ", i)
