#!/usr/bin/env python3
"""three.py: c with three stars, one spare. For each pattern of 3 / 4 leaves (and the small ones with a 2) one line where every star has a clean single or pair of its own; writes bases3.txt and re-checks it in plain Python.
By the clone lemma the lines (3|4, 3|4, 3|4) cover all (a, b, c) >= 3 and any number of spares >= 1."""
import subprocess, itertools, sys
sys.argv = ["x", "none"]; exec(open("bases.py").read().split("if sys.argv[1]")[0])
st = lambda k: "(" + "()"*k + ")"; P = [t for t in itertools.combinations_with_replacement((2, 3, 4), 3)]
inp = "".join("%d,%d,%d (()(%s))\n" % (t + ("".join(st(k) for k in reversed(t)),)) for t in P)
out = subprocess.run(["out/clean", "2"], input=inp, env={"SHOW": "1"}, capture_output=True, text=True).stdout; got = {}
for l in out.splitlines():
    if not l.startswith("   "): cur = l.split()[0]; continue
    got.setdefault(cur, l.strip().split("  own")[0])
with open("bases3.txt", "w") as f:
    for k in got: f.write("%s\t%s\n" % (k, got[k]))
for l in open("bases3.txt"):
    k, t = l.rstrip("\n").split("\t"); E = rd(t); assert graceful(E); A = info(E); c = [y for y in A[0] if len(A[y]) > 1]; assert len(c) == 1 and len(A[0]) == 2; H = sorted(A[c[0]]-{0})
    n = sorted(len(A[h])-1 for h in H); assert ",".join(map(str, n)) == k; T = types(E, A, H); assert set(T) <= {"s", "p"}; print(k, " ".join("%d%s" % (len(A[h])-1, t) for h, t in zip(H, T)), "buildable" if build(E) else "graceful only", "|", t)
print("no such line:", [",".join(map(str, t)) for t in P if ",".join(map(str, t)) not in got])
