# a6 section 1 reduction, case of top (opposite) leaves.  A = 6, q = 1, one top leaf per hub (nt = 1),
# so qb = 0, s = 0, B = 3J: "partition + pairing" as written says only that B2, B4, B6 are disjoint
# (hence fill [1, 3J]).  Lemma 22.1 additionally needs top-leaf coordinates [3J, 4J-1] with
# co-lengths [6J, 7J-1], i.e. a permutation pi with {pi(c) + z(c) - c} = [0, J-1].
# Count the partitions for which that extra condition fails, and check one against the tree definition.
import itertools, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from core import hyp, tree_ok

def disp_ok(J):
    return [p for p in itertools.permutations(range(J)) if len({p[c] - c for c in range(J)}) == J]

for J in range(2, 7):
    perms = disp_ok(J)
    good = bad = 0; ex_bad = ex_good = None
    for r in perms:
        B2 = {J + r[c] - c for c in range(J)}
        for w in perms:
            B4 = {2 * J + w[c] - c for c in range(J)}
            if B2 & B4: continue
            for z in perms:
                B6 = {3 * J + z[c] - c for c in range(J)}
                if B6 & (B2 | B4) or (B2 | B4 | B6) != set(range(1, 3 * J + 1)): continue
                match = next((pi for pi in itertools.permutations(range(J))
                              if sorted(pi[c] + z[c] - c for c in range(J)) == list(range(J))), None)
                if match is None:
                    bad += 1; ex_bad = ex_bad or (r, w, z)
                else:
                    good += 1; ex_good = ex_good or (r, w, z, match)
    print("J", J, "partitions (r,w,z): B2,B4,B6 disjoint and filling [1,3J]:", good + bad,
          " with top-leaf matching:", good, " without:", bad, " example without:", ex_bad, flush=True)
    if ex_good:
        r, w, z, pi = ex_good
        core = [[[c, J + r[c] - c, J + c, 2 * J + w[c] - c, 2 * J + c, 3 * J + z[c] - c],
                 [[False, 3 * J + pi[c]]], 1 + c] for c in range(J)]
        h = hyp(J, 6, 1, core)
        print("   positive example", (r, w, z, pi), {k: h[k] for k in "TBSKOP"},
              "trees M=1..4:", all(tree_ok(J, 6, 1, core, M) for M in range(1, 5)))
    if ex_bad:
        r, w, z = ex_bad
        # best attempt: any pi; show that (K) must fail for each pi
        fails = 0
        for pi in itertools.permutations(range(J)):
            core = [[[c, J + r[c] - c, J + c, 2 * J + w[c] - c, 2 * J + c, 3 * J + z[c] - c],
                     [[False, 3 * J + pi[c]]], 1 + c] for c in range(J)]
            h = hyp(J, 6, 1, core)
            if not (h["K"] and h["T"]): fails += 1
        print("   negative example: (T)&(K) fail for all", fails, "choices of top-leaf cells in [3J,4J-1]")
