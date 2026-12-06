import sys, subprocess, itertools
Dmax = int(sys.argv[1]); m = int(sys.argv[2])
def parts(total, maxpart, k):  # partitions of total into exactly k parts each <= maxpart
    if k == 0:
        if total == 0: yield []
        return
    for p in range(min(total, maxpart), 0, -1):
        if p * k < total: break
        for rest in parts(total - p, p, k - 1): yield [p] + rest
cands = []
for D in range(2, Dmax + 1):
    for ns in itertools.product(range(D + 1), repeat=m):   # counts of -1..-m
        nneg = sum(ns)
        if nneg == 0 or nneg >= D: continue
        s = sum((i + 1) * n for i, n in enumerate(ns))
        k = D - nneg
        for P in parts(s, D - 1, k):
            X = P + [-(i + 1) for i, n in enumerate(ns) for _ in range(n)]
            cands.append(X)
inp = "".join(f"{len(X)} " + " ".join(map(str, X)) + "\n" for X in cands)
out = subprocess.run(["./jm"], input=inp, capture_output=True, text=True).stdout.split("\n")
nos = [X for X, o in zip(cands, out) if not o.startswith("YES")]
print(len(cands), "candidates,", len(nos), "not JM")
def maj(X):
    D = len(X); s = sorted(X, reverse=True); t = 0
    for j in range(1, D + 1):
        t += s[j - 1]
        if t > j * (D - j): return False
    return True
nm = [X for X in nos if maj(X)]
print("not JM but majorization holds:", len(nm))
for X in nm[:40]: print(X)
