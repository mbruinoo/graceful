"""Targeted exact tests on long-armed trees: dumbbells D(a; f1,f2 | g1,g2) = path with a edges whose two ends carry
forks of legs (lengths f1,f2 and g1,g2).  For each: buildable with leaf + 2-leg?  with leaf + 2-leg + 3-leg?"""
import subprocess, sys, os, itertools
def dumbbell(a, F, G):
    E = []; n = 0
    path = list(range(a+1)); n = a+1
    for i in range(a): E.append((i, i+1))
    for end, legs in ((0, F), (a, G)):
        for L in legs:
            prev = end
            for _ in range(L): E.append((prev, n)); prev = n; n += 1
    return n, " ".join(f"{u} {v}" for u, v in E)
def run(tree, n, leg3):
    env = dict(os.environ, TARGET=tree)
    if leg3: env["LEG3"] = "1"
    try: out = subprocess.run(["./beam", "1000000", str(n)], env=env, capture_output=True, text=True, timeout=int(sys.argv[3]) if len(sys.argv) > 3 else 600).stdout.strip().splitlines()[-1]
    except subprocess.TimeoutExpired: return "timeout"
    return out.split("labellings")[1].strip() if out.startswith(f"{n} vertices") else "?"
lo, hi = int(sys.argv[1]), int(sys.argv[2])
for F, G in (((2, 2), (2, 2)), ((2, 2), (3, 3)), ((3, 3), (3, 3)), ((2, 3), (2, 3))):
    for a in range(2, 20):
        n, tree = dumbbell(a, F, G)
        if not lo <= n <= hi: continue
        r2 = run(tree, n, False); r3 = run(tree, n, True) if r2 in ("0", "timeout") else "-"
        print(f"dumbbell path {a:2d} forks {F}|{G}: {n} vertices; labellings reached with leaf+2-leg: {r2}; with 3-leg too: {r3}", flush=True)
