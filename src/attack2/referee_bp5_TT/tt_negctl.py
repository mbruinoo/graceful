# Referee TT: negative controls for tt_cert.certify and the exact check.
# Every single-entry perturbation (+-1 on s, v, n, a_s, a_v, a_n; and flipping the part) of every
# block must be rejected by the symbolic walk, and by the exact check for some i <= 40.
import sys, json
from tt_cert import certify, exact
tot = sym_acc = ex_acc = 0
for path in sys.argv[1:]:
    F = json.load(open(path)); fam = [tuple(b) for b in F["blocks"]]
    kind = F.get("kind", "J3"); K0, D = F["K0"], F["D"]
    for bi, b in enumerate(fam):
        muts = []
        for k in range(1, 7):
            for dlt in (-1, 1):
                nb = list(b); nb[k] += dlt; muts.append(tuple(nb))
        nb = list(b); nb[0] = "o" if b[0] == "e" else "e"; muts.append(tuple(nb))
        for nb in muts:
            g = fam[:bi] + [nb] + fam[bi+1:]
            tot += 1
            try: ok, _ = certify(g, K0, D, kind)
            except AssertionError: ok = False
            if ok: sym_acc += 1; print("SYMBOLIC ACCEPTED", path, bi, nb)
            if all(exact(g, K0, D, i, kind) for i in range(41)):
                ex_acc += 1; print("EXACT ACCEPTED", path, bi, nb)
print(f"perturbations={tot} accepted_symbolic={sym_acc} accepted_exact={ex_acc}")
