"""Exact map of three-legged spiders S(a,b,c), a<=b<=c, a+b+c=n-1: number of labellings reached from one edge by
leaf + two-edge-leg insertions (beam TARGET mode, exact restricted search).  usage: spider3.py nmin nmax [leg3]"""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
lo, hi = int(sys.argv[1]), int(sys.argv[2]); leg3 = len(sys.argv) > 3
def run(t):
    n, a, b, c = t; E = []; v = 1
    for l in (a, b, c):
        prev = 0
        for _ in range(l): E.append((prev, v)); prev = v; v += 1
    env = dict(os.environ, TARGET=" ".join(f"{x} {y}" for x, y in E))
    if leg3: env["LEG3"] = "1"
    out = subprocess.run(["./beam", "1000000", str(n)], env=env, capture_output=True, text=True).stdout.strip().splitlines()[-1]
    return t, (int(out.split("labellings")[1]) if out.startswith(f"{n} vertices") else 0)
for n in range(lo, hi + 1):
    T = [(n, a, b, n-1-a-b) for a in range(1, n) for b in range(a, n) if n-1-a-b >= b]
    with ThreadPoolExecutor(4) as ex: R = list(ex.map(run, T))
    z = [t[1:] for t, m in R if m == 0]
    print(f"n={n}: {len(T)} spiders, {len(z)} not reached: {z}", flush=True)
    print("   margins:", " ".join(f"{a},{b},{c}:{m}" for (_, a, b, c), m in R), flush=True)
