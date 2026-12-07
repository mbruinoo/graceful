#!/usr/bin/env python3
"""Exact search for p thin legs (p = 1, 2, 3) over a continuum fat deal: meet in the middle on the
effect vectors of continuum walks (fat beta equations), then rank assignment (twophase.phase2).
Prints every residue class K = G a + sum(c) + p that is realised, with the solution.
Usage: mitm.py CONTFILE p [maxper]"""
import sys, json, itertools
from collections import defaultdict
from disc import slots_of
from twophase import walks, phase2, to_sol
from effect import system
from beta2 import report


def run(cont, p, maxper=200, want=None, quiet=False):
    G = len(cont); L = len(cont[0]); ws = [1] * G
    ev = system(cont, ws, L)
    sl = {line: slots_of(cont, line) for line in "NP"}
    shares = [(line, lo, its) for line in "NP" for lo, d, its in sl[line] if d == 2]
    zero = {(l, lo): 0 for l, lo, _ in shares}
    base0 = ev({}, {}, [0] * G, zero)
    W = walks(cont, L, L * G)
    vec = defaultdict(list)
    for w in W:
        cN, cP = defaultdict(int), defaultdict(int)
        for x in w[0]: cN[x] += 1
        for y in w[1]: cP[y] += 1
        vec[tuple(a - b for a, b in zip(ev(cN, cP, [0] * G, zero), base0))].append(w)
    V = list(vec); Vset = set(V)

    def combos(tgt):
        if p == 1:
            if tgt in Vset: yield (tgt,)
            return
        for i, v in enumerate(V):
            t1 = tuple(t - x for t, x in zip(tgt, v))
            if p == 2:
                if t1 in Vset and V.index(t1) >= i if False else t1 in Vset:
                    yield (v, t1)
            else:
                for w in V[i:]:
                    t2 = tuple(t - x for t, x in zip(t1, w))
                    if t2 in Vset:
                        yield (v, w, t2)
    found = {}
    for c in itertools.product((0, 1), repeat=G):
        if min(c) != 0:
            continue
        K = sum(c) + p
        if want is not None and K % G not in want:
            continue
        for rv in itertools.product((0, 1), repeat=len(shares)):
            rr = {}
            ok = True
            for (line, lo, its), f in zip(shares, rv):
                (g1, _), (g2, _) = its
                if f == 1 and c[g1] < c[g2]: ok = False
                if f == 0 and c[g1] > c[g2]: ok = False
                if abs(c[g1] - c[g2]) > 1: ok = False
                rr[line, lo] = f
            if not ok:
                continue
            tgt = tuple(-x for x in ev({}, {}, list(c), rr))
            n = 0
            for cb in combos(tgt):
                for wl in itertools.product(*[vec[v] for v in cb]):
                    n += 1
                    if n > maxper:
                        break
                    s1 = build(cont, ws, L, list(c), rr, list(wl), ev)
                    ranks = phase2(s1, L)
                    if ranks:
                        sol = to_sol(cont, ws, L, s1, ranks)
                        val = report(sol, 0, 30)
                        if not quiet:
                            print("FOUND c", c, "K = %da+%d" % (G, K), "walks", wl, "valid a:", val, flush=True)
                        if len(val) > 20:
                            found.setdefault(K, sol)
                            return_now = want is not None
                            if return_now:
                                return found
                if n > maxper:
                    break
    return found


def build(cont, ws, L, c, rr, wl, ev):
    """phase-1 structure for fixed c, residues, walks (no solver)."""
    G = len(cont)
    cnt = {"N": defaultdict(int), "P": defaultdict(int)}
    for w in wl:
        for x in w[0]: cnt["N"][x] += 1
        for y in w[1]: cnt["P"][y] += 1
    s1 = dict(c=c, W=wl, chosen={i: 1 for i in range(len(wl))})
    vals = {}
    M = L * sum(ws)
    for line in "NP":
        sl = slots_of(cont, line)
        gx = [lo for lo, d, its in sl] + [M]
        Cs, T = 0, 0
        base = {}
        for i, x in enumerate(gx):
            base[x] = 1 + Cs + T
            T += cnt[line][x]
            if i < len(sl):
                lo, d, its = sl[i]
                bs = 1 + Cs + T
                if d == 1:
                    (g, j), = its
                    vals[line, g, j] = (2 * lo + ws[g], 2 * bs + c[g] - 1)
                else:
                    (g1, j1), (g2, j2) = its
                    f = rr[line, lo]
                    for (g, j), r in (((g1, j1), 1 - f), ((g2, j2), f)):
                        vals[line, g, j] = (2 * lo + 2 * ws[g], 2 * bs + 2 * r + 2 * c[g] - 2)
                Cs += sum(c[g] for g, j in its)
        s1["base" + line] = base
        s1["cnt" + line] = {x: cnt[line][x] for x in gx}
    s1["vals"] = vals
    return s1


if __name__ == "__main__":
    cont = json.loads(open(sys.argv[1]).readline())
    p = int(sys.argv[2]); maxper = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    f = run(cont, p, maxper)
    for K, sol in f.items():
        print("SOL K = %da+%d" % (len(cont), K), json.dumps(sol))
