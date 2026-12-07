#!/usr/bin/env python3
"""p = 3 thin legs, exact: effect vectors of all continuum walks; the C++ helper mitm3 (built from
mitm3.cpp) lists all triples hitting the target of each (c, residues) pattern; then ranks by
twophase.phase2.  Usage: mitm3.py CONTFILE MITM3BINARY [residues mod G, e.g. 0,1] [maxper]"""
import sys, json, itertools, subprocess
from collections import defaultdict
from disc import slots_of
from twophase import walks, phase2, to_sol
from effect import system
from mitm import build
from beta2 import report


def run(cont, binary, want=None, maxper=400, stop_first=True, quiet=False):
    G = len(cont); L = len(cont[0]); ws = [1] * G; p = 3
    ev = system(cont, ws, L)
    sl = {line: slots_of(cont, line) for line in "NP"}
    shares = [(line, lo, its) for line in "NP" for lo, d, its in sl[line] if d == 2]
    zero = {(l, lo): 0 for l, lo, _ in shares}
    base0 = ev({}, {}, [0] * G, zero)
    W = walks(cont, L, L * G)
    import os
    f = os.environ.get("WALKF", "")
    if "z" in f:   # zigzag thin legs only
        W = [w for w in W if all(s == (1 if k % 2 == 0 else -1) for k, s in enumerate(w[2]))]
    if "s" in f:   # strictly decreasing gaps only
        W = [w for w in W if all(w[0][k] > w[0][k + 1] for k in range(L - 1))]
    vec = defaultdict(list)
    for w in W:
        cN, cP = defaultdict(int), defaultdict(int)
        for x in w[0]: cN[x] += 1
        for y in w[1]: cP[y] += 1
        vec[tuple(a - b for a, b in zip(ev(cN, cP, [0] * G, zero), base0))].append(w)
    V = list(vec)
    targets = []
    for c in itertools.product((0, 1), repeat=G):
        if min(c) != 0:
            continue
        K = sum(c) + p
        if want is not None and K % G not in want:
            continue
        for rv in itertools.product((0, 1), repeat=len(shares)):
            rr, ok = {}, True
            for (line, lo, its), f in zip(shares, rv):
                (g1, _), (g2, _) = its
                if (f == 1 and c[g1] < c[g2]) or (f == 0 and c[g1] > c[g2]) or abs(c[g1] - c[g2]) > 1:
                    ok = False
                rr[line, lo] = f
            if ok:
                targets.append((c, rr, tuple(-x for x in ev({}, {}, list(c), rr))))
    inp = "%d %d\n" % (len(V), len(base0)) + "\n".join(" ".join(map(str, v)) for v in V)
    inp += "\n%d\n" % len(targets) + "\n".join(" ".join(map(str, t[2])) for t in targets) + "\n"
    out = subprocess.run([binary], input=inp, capture_output=True, text=True).stdout
    hits = [tuple(map(int, l.split())) for l in out.split("\n") if l.strip()]
    if not quiet:
        print("walks", len(W), "vectors", len(V), "targets", len(targets), "count-feasible triples", len(hits), flush=True)
    found = {}
    for q, i, j, k in hits:
        c, rr, _ = targets[q]
        K = sum(c) + p
        n = 0
        for wl in itertools.product(vec[V[i]], vec[V[j]], vec[V[k]]):
            n += 1
            if n > maxper:
                break
            s1 = build(cont, ws, L, list(c), rr, list(wl), ev)
            ranks = phase2(s1, L)
            if ranks:
                sol = to_sol(cont, ws, L, s1, ranks)
                val = report(sol, 0, 30)
                if len(val) >= 12:
                    if not quiet:
                        print("FOUND c", c, "K = %da+%d" % (G, K), "walks", wl, "valid a:", val, flush=True)
                    found.setdefault(K, sol)
                    if stop_first:
                        return found
    return found


if __name__ == "__main__":
    cont = json.loads(open(sys.argv[1]).readline())
    want = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
    maxper = int(sys.argv[4]) if len(sys.argv) > 4 else 400
    f = run(cont, sys.argv[2], want, maxper, stop_first=False)
    for K, sol in f.items():
        print("SOL K = %da+%d" % (len(cont), K), json.dumps(sol))
