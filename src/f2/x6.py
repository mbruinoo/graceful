#!/usr/bin/env python3
"""x6.py: X(6) (src/mine/universal.py, 15 dots) from every root: buildable lines and universal ones (out/lfam); then with a leaf on the end, every graceful line (out/fam)."""
import subprocess
from anyroot_lib import enc, adjs
t = [l.split("\t")[2] for l in subprocess.run(["python3", "../mine/universal.py", "70"], capture_output=True, text=True).stdout.splitlines() if l.startswith("X(6)\t")][0]; A = adjs(t); W = {}
for r in A: W.setdefault(enc(A, r), r)
for l in subprocess.run(["out/lfam"], input="\n".join(W), capture_output=True, text=True).stdout.splitlines(): w = l.split(); print("root", W[w[0]], "degree", len(A[W[w[0]]]), "lines", w[4], "universal", w[6], "last kinds", l.split("LASTorbits ")[1], "of", l.split(" LASTorbits")[0].split()[-1])
r = [r for r in A if len(A[r]) == 1][0]
try: print("leaf root:", subprocess.run(["out/fam"], input="X6 "+enc(A, r), capture_output=True, text=True, timeout=50).stdout.strip())
except subprocess.TimeoutExpired: print("leaf root, all graceful lines: not finished in 50 s")
