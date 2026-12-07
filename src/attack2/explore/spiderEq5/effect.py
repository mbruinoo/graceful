#!/usr/bin/env python3
"""Effect vectors: the fat beta equations are linear in the thin-cell counts per gap; each continuum
walk of a thin leg adds a fixed integer vector to the left-hand sides.  Counts distinct vectors and
which constant targets (from c and residues) are reachable as sums of p effect vectors.
Usage: effect.py CONTFILE p"""
import sys, json, itertools
from collections import defaultdict
from disc import slots_of
from twophase import walks


def system(cont, ws, L):
    """returns (eqfun) : given counts dicts cntN, cntP and c list and residue dict -> list of values"""
    G = len(cont); M = L * sum(ws)
    def ev(cntN, cntP, c, rr):
        al, be = {}, {}
        for line, cnt in (("N", cntN), ("P", cntP)):
            sl = slots_of(cont, line)
            Cs, T = 0, 0
            for i, (lo, d, its) in enumerate(sl):
                T += cnt.get(lo, 0)
                bs = 1 + Cs + T
                if d == 1:
                    (g, j), = its
                    al[line, g, j] = 2 * lo + ws[g]; be[line, g, j] = 2 * bs + c[g] - 1
                else:
                    (g1, j1), (g2, j2) = its
                    f = rr[line, lo]
                    for (g, j), r in (((g1, j1), 1 - f), ((g2, j2), f)):
                        al[line, g, j] = 2 * lo + 2 * ws[g]; be[line, g, j] = 2 * bs + 2 * r + 2 * c[g] - 2
                Cs += sum(c[g] for g, j in its)
        out = []
        for g in range(G):
            for j in range(1, L + 1):
                if j == 1:
                    out.append(be["P", g, 1] - be["N", g, 1]); continue
                A0, A1, A2 = al["P", g, j - 1], al["N", g, j], al["P", g, j]
                s = 1 if A2 == A0 + A1 else -1
                out.append(be["P", g, j] - be["P", g, j - 1] - s * be["N", g, j])
        return out
    return ev


if __name__ == "__main__":
    cont = json.loads(open(sys.argv[1]).readline())
    p = int(sys.argv[2])
    G = len(cont); L = len(cont[0]); ws = [1] * G
    ev = system(cont, ws, L)
    shares = [(line, lo) for line in "NP" for lo, d, its in slots_of(cont, line) if d == 2]
    zero = {k: 0 for k in shares}
    base0 = ev({}, {}, [0] * G, zero)
    W = walks(cont, L, L * G)
    vec = defaultdict(list)
    for w in W:
        cN, cP = defaultdict(int), defaultdict(int)
        for x in w[0]: cN[x] += 1
        for y in w[1]: cP[y] += 1
        v = tuple(a - b for a, b in zip(ev(cN, cP, [0] * G, zero), base0))
        vec[v].append(w)
    print("walks", len(W), "distinct effect vectors", len(vec))
    # targets: for each c pattern and residues, need sum of effects = -base(c, r)
    V = list(vec)
    Vset = set(V)
    def nsol(tgt):
        """number of multisets of p effect vectors summing to tgt (p = 1, 2, 3)"""
        if p == 1:
            return int(tgt in Vset)
        if p == 2:
            return sum(1 for v in V if tuple(t - x for t, x in zip(tgt, v)) in Vset)
        cnt = 0
        for i, v in enumerate(V):
            t1 = tuple(t - x for t, x in zip(tgt, v))
            for w in V[i:]:
                if tuple(t - x for t, x in zip(t1, w)) in Vset:
                    cnt += 1
        return cnt
    from itertools import product
    for c in product((0, 1), repeat=G):
        if min(c) != 0:
            continue
        found = 0
        for rv in product((0, 1), repeat=len(shares)):
            rr = dict(zip(shares, rv))
            ok = True
            for (line, lo) in shares:
                (g1, _), (g2, _) = [its for l2, d, its in [(lo, 2, it) for lo2, d2, it in slots_of(cont, line) if lo2 == lo]][0]
                # item1 at residue 0 (f=1) needs c1 >= c2; f=0 needs c1 <= c2
                if rr[line, lo] == 1 and c[g1] < c[g2]: ok = False
                if rr[line, lo] == 0 and c[g1] > c[g2]: ok = False
                if abs(c[g1] - c[g2]) > 1: ok = False
            if not ok:
                continue
            b = ev({}, {}, list(c), rr)
            tgt = tuple(-x for x in b)
            found += nsol(tgt)
        print("c", c, "K = %da+%d" % (G, sum(c) + p), "count-feasible combos:", found)
