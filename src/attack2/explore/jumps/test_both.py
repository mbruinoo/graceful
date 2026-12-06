# For each IS multiset (zero-free) and each pair (t in P, s in N): is there a
# realization with rho^{-1}(D) = D - t and rho(D) = D - s ?
import subprocess, sys, os
from collections import defaultdict
L1, L2 = int(sys.argv[1]), int(sys.argv[2])
lines = [l for l in subprocess.run(["python3", "gen_is.py", str(L1), str(L2)], capture_output=True, text=True).stdout.split("\n") if l]
groups = defaultdict(list)
for l in lines:
    xs = list(map(int, l.split()[1:]))
    for t in sorted(set(x for x in xs if x > 0)):
        for s in sorted(set(-x for x in xs if x < 0)):
            groups[(t, s)].append(l)
fails = defaultdict(list); n = 0
for (t, s), ls in groups.items():
    out = subprocess.run(["./jm"], input="\n".join(ls) + "\n", capture_output=True, text=True, env=dict(os.environ, FORCE_IN=str(t), FORCE_LAST=str(s))).stdout.split("\n")
    for l, o in zip(ls, out):
        n += 1
        if not o.startswith("YES"): fails[(t, s)].append(l)
print("queries", n, "fails", sum(len(v) for v in fails.values()))
for k in sorted(fails): print(k, len(fails[k]), fails[k][:3])
