# negative controls for ref.check_tree / check_hyp, and brute-force P(k) solvability for small k
import random, sys, ref
from collections import Counter
random.seed(7)
rej = tot = 0
for k in [4, 8, 14, 17, 25, 26, 33]:
    J = 2*k; P = ref.Pk_table(k)
    for trial in range(40):
        Q = list(P); i, j = random.sample(range(len(Q)), 2)
        Q[i], Q[j] = (Q[i][0], Q[j][1]), (Q[j][0], Q[i][1])
        core = ref.skeleton(J, Q)
        m, E, _ = ref.tree_from_core(J, core, 3)
        tot += 1; rej += ref.check_tree(J, 3, m, E) != "ok"
        # perturb offset
        core2 = [list(c) for c in ref.skeleton(J, P)]
        a, b = random.sample(range(J), 2); core2[a][5], core2[b][5] = core2[b][5], core2[a][5]
        m, E, _ = ref.tree_from_core(J, [tuple(c) for c in core2], 4)
        tot += 1; rej += ref.check_tree(J, 4, m, E) != "ok"
print("negative controls rejected", rej, "of", tot)

def solvable(k):
    hubs, leaves, lens = ref.Pk_spec(k)
    need = dict(hubs); lens = set(lens); hs = sorted(need)
    used = set()
    def rec(fi):
        if fi == len(leaves): return True
        f = leaves[fi]
        for h in hs:
            l = abs(h - f)
            if need[h] and l in lens and l not in used:
                need[h] -= 1; used.add(l)
                if rec(fi + 1): return True
                need[h] += 1; used.discard(l)
        return False
    return rec(0)
for k in range(3, 11): print("P(%d) solvable:" % k, solvable(k))
