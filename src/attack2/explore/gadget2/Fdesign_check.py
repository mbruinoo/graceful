# Evidence for Conjecture F: for each p, q find a design (sigma, S) by CP-SAT (design.py), turn it
# into a permutation of [1, 2(p+q)] by Lemma 4 of REPORT.md, and check its jumps are F(p,q).
import sys
from design import design
from gadget2 import F_target, jumps, is_perm
def design_to_rho(p, q, sig, S):
    n = p + q; rho = {}
    for c in range(1, n + 1):
        t = sig[c - 1]
        rho[2*c - 1] = 2*(n + 1 - t) if c in S else 2*t - 1
    for x in list(rho): rho[2*n + 1 - x] = 2*n + 1 - rho[x]
    return [rho[x] for x in range(1, 2*n + 1)]
if __name__ == "__main__":
    P, Qm = int(sys.argv[1]), int(sys.argv[2]); fails = []
    for p in range(0, P + 1):
        for q in range(1, Qm + 1):
            r = design(p, q, time=60)
            if not isinstance(r, tuple): fails.append((p, q, r)); continue
            rho = design_to_rho(p, q, r[0], set(r[1]))
            if not (is_perm(rho) and jumps(rho) == F_target(p, q)): fails.append((p, q, "BAD"))
        print("p=%d done, failures so far %s" % (p, fails), flush=True)
    print("checked p<=%d, q<=%d, failures: %s" % (P, Qm, fails))
