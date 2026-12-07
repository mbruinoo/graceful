"""Random sample of long-armed trees: n vertices, L leaves (a spine path with L-2 extra legs hung at random interior
vertices).  Exact restricted search (beam TARGET mode).  Reports the margin = number of labellings of the tree reached.
usage: sample.py n L count seed [leg3]"""
import subprocess, sys, os, random, statistics
n, L, cnt, seed = map(int, sys.argv[1:5]); mode = sys.argv[5] if len(sys.argv) > 5 else ""; leg3 = mode == "leg3"; leafonly = mode == "leaf"
random.seed(seed * 1000 + n * 10 + L)
def rand_tree():
    # split n-1 edges: spine s edges, extra legs l_1..l_{L-2} >= 1
    while True:
        cuts = sorted(random.sample(range(1, n-1), L-2)); parts = [b-a for a, b in zip([0]+cuts, cuts+[n-1])]
        s = parts[0]; legs = parts[1:]
        if s < 2: continue
        E = [(i, i+1) for i in range(s)]; v = s+1
        for l in legs:
            at = random.randint(1, s-1); prev = at
            for _ in range(l): E.append((prev, v)); prev = v; v += 1
        return " ".join(f"{a} {b}" for a, b in E)
label = mode or "2 moves"
res = []; t_out = 0
for i in range(cnt):
    tree = rand_tree(); env = dict(os.environ, TARGET=tree)
    if leg3: env["LEG3"] = "1"
    try:
        out = subprocess.run(["./beam", "1000000", str(n)] + (["x"] if leafonly else []), env=env, capture_output=True, text=True, timeout=300).stdout.strip().splitlines()[-1]
        m = int(out.split("labellings")[1]) if out.startswith(f"{n} vertices") else 0
        res.append(m)
        if m == 0: print("   ZERO:", tree, flush=True)
    except subprocess.TimeoutExpired: t_out += 1
res.sort()
print(f"n={n} leaves={L} {label}: sampled {len(res)} (+{t_out} timed out); zero margin: {sum(1 for x in res if x == 0)}; margins min {res[0] if res else '-'} median {statistics.median(res) if res else '-'} max {res[-1] if res else '-'}", flush=True)
