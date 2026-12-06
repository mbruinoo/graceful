# Negative controls: random perturbations of each certificate must be rejected by both checks,
# and the two checks (hypotheses vs. tree at M=2..6) must agree on every perturbed core.
import json, random, copy, sys
from check_certs import hyps, tree_check
random.seed(1)
tot = rej_h = rej_t = disagree = 0
for line in open(sys.argv[1]):
    rec = json.loads(line); J = rec['J']; core = rec['core']
    for trial in range(40):
        c = copy.deepcopy(core); i, j = random.sample(range(J), 2); kind = trial % 4
        if kind == 0: c[i][0][1], c[j][0][1] = c[j][0][1], c[i][0][1]          # swap c2
        elif kind == 1: c[i][2], c[j][2] = c[j][2], c[i][2]                    # swap delta
        elif kind == 2: c[i][0][0], c[j][0][0] = c[j][0][0], c[i][0][0]        # swap c1
        else:                                                                    # swap a bottom leaf with a c2
            li = [k for k, (s, f) in enumerate(c[i][1]) if not s]
            if not li: continue
            k = li[0]; c[i][1][k][1], c[j][0][1] = c[j][0][1], c[i][1][k][1]
        if c == core: continue
        tot += 1
        h = bool(hyps(J, c)[0]); t = any(tree_check(J, c, M) for M in range(2, 7))
        rej_h += h; rej_t += t; disagree += (h != t)
print(f"perturbed cores {tot}; rejected by hyps {rej_h}; rejected by tree check {rej_t}; disagreements {disagree}")
