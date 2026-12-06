# For each IS multiset (zero-free) of size L, and each negative value -s in it,
# test whether some realization has rho(D) = D - s.
import subprocess, sys, os
L1, L2 = int(sys.argv[1]), int(sys.argv[2])
lines = subprocess.run(["python3", "gen_is.py", str(L1), str(L2)], capture_output=True, text=True).stdout.split("\n")
lines = [l for l in lines if l]
qs = []
for l in lines:
    xs = list(map(int, l.split()[1:]))
    for s in sorted(set(-x for x in xs if x < 0)):
        qs.append((s, l))
fails = 0
bys = {}
for s in sorted(set(q[0] for q in qs)):
    inp = "\n".join(l for (t, l) in qs if t == s) + "\n"
    out = subprocess.run(["./jm"], input=inp, capture_output=True, text=True, env=dict(os.environ, FORCE_LAST=str(s))).stdout.split("\n")
    for l, o in zip([l for (t, l) in qs if t == s], out):
        if not o.startswith("YES"):
            fails += 1
            if fails <= 15: print("fail s=%d" % s, l)
print("queries", len(qs), "fails", fails)
