"""Referee BK: buildable placements by forward closure, receivers classes,
counterexample table, W(P)-off-a-path, and Theorem G (graft + extra leaves).
Usage: python3 check_G.py NMAX SEEDMAX
"""
import sys, itertools
from collections import Counter, defaultdict
from bk_lib import *

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9
SEEDMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 6

# ---- buildable placements by forward closure (every graceful leaf insertion) ----
B = {2: {to_placement([(0, 1)])}}
for n in range(3, NMAX + 1):
    S = set()
    for E in B[n - 1]:
        for g, x, F, s in brute_insertions(E):
            S.add(F)
    B[n] = S
# cross-check: greedy removal reaches a single bracket (diamond lemma) for all placements
for n in range(2, min(NMAX, 9) + 1):
    allP = placements(n - 1)
    def core(E):
        while len(E) - 1 > 1:
            R = removable_leaves(E)
            if not R:
                return E
            E = to_placement(delete_vertex(E, R[0]))
        return E
    greedy = {E for E in allP if len(core(E)) - 1 == 1}
    print("n=%d placements %d buildable(closure) %d buildable(greedy) %d %s" % (
        n, len(allP), len(B[n]), len(greedy), "agree" if greedy == B[n] else "DISAGREE"))
for n in range(2, NMAX + 1):
    print("n=%d buildable placements %d" % (n, len(B[n])))
Bcls = {n: {canon(n, edges(E)) for E in B[n]} for n in B}
for n in range(2, NMAX + 1):
    print("n=%d buildable tree classes %d" % (n, len(Bcls[n])))

# ---- receivers by class (priority partition as in the report's table) ----
names = ["E(0 or m)", "T(nbr of removable leaf)", "RL(removable leaf)", "NL(other leaf)",
         "NB(nbr of 0 or m)", "I(other internal)"]
smallest = {}
for n in range(3, NMAX + 1):
    m = n - 1
    tot = Counter(); ok = Counter()
    for E in sorted(B[n]):
        nb = adj(E)
        R = set(removable_leaves(E))
        recv = {x for g, x, F, s in brute_insertions(E)}
        for v in range(n):
            T = any(w in R for w in nb[v])
            NBm = any(w in (0, m) for w in nb[v])
            if v in (0, m): c = 0
            elif T: c = 1
            elif v in R: c = 2
            elif len(nb[v]) == 1: c = 3
            elif NBm: c = 4
            else: c = 5
            tot[c] += 1
            if v in recv: ok[c] += 1
            elif c not in smallest:
                smallest[c] = (n, edges(E), v)
    print("n=%d receivers: " % n + "; ".join("%s %d/%d" % (names[c], ok[c], tot[c]) for c in range(6)))
for c in sorted(smallest):
    print("smallest non-receiver of class", names[c], smallest[c])

# ---- W(P) not on a path ----
def on_path(nb, S):
    S = set(S)
    if len(S) <= 1:
        return True
    n = len(nb)
    # some path contains S: check endpoints pairs
    def path(a, b):
        prev = {a: None}; st = [a]
        while st:
            x = st.pop()
            for y in nb[x]:
                if y not in prev:
                    prev[y] = x; st.append(y)
        p = []; x = b
        while x is not None:
            p.append(x); x = prev[x]
        return set(p)
    L = sorted(S)
    return any(S <= path(a, b) for a in L for b in L if a < b)
for n in range(3, NMAX + 1):
    bad = [E for E in sorted(B[n]) if not on_path(adj(E), {adj(E)[l][0] for l in removable_leaves(E)})]
    print("n=%d buildable placements with W(P) off every path: %d%s" % (n, len(bad), (" e.g. %s" % edges(bad[0])) if bad else ""))

# ---- Theorem G ----
def twin(E, w):
    nb = adj(E)
    for l in removable_leaves(E):
        if nb[l][0] == w:
            g = l + 1 if w > l else l
            res = insert(E, g, w)
            assert res is not None
            return res[0], (lambda y, g=g: y if y < g else y + 1)
    return None, None

def compositions(total):
    """caterpillar part at z: (c0, [c1..ck]) with c0 + k + sum(ci) == total."""
    out = []
    def spines(r):
        if r == 0:
            yield []
            return
        for ci in range(0, r):
            for rest in spines(r - 1 - ci):
                yield [ci] + rest
    for c0 in range(total + 1):
        for sp in spines(total - c0):
            out.append((c0, sp))
    return out

stats = Counter(); gfails = []
for n0 in range(2, SEEDMAX + 1):
    for P in sorted(B[n0]):
        m0 = n0 - 1
        nbP = adj(P)
        W = sorted({nbP[l][0] for l in removable_leaves(P)})
        z = 0
        budget = NMAX - n0
        for extra in itertools.product(range(0, 3), repeat=len(W)):
            ne = sum(extra)
            if ne > budget:
                continue
            for tot in range(0, budget - ne + 1):
                for c0, spine in compositions(tot):
                    # target tree (abstract)
                    tedges = list(edges(P)); nv = n0
                    for w, c in zip(W, extra):
                        for _ in range(c):
                            tedges.append((w, nv)); nv += 1
                    for _ in range(c0):
                        tedges.append((z, nv)); nv += 1
                    prevv = z
                    for ci in spine:
                        sv = nv; tedges.append((prevv, sv)); nv += 1
                        for _ in range(ci):
                            tedges.append((sv, nv)); nv += 1
                        prevv = sv
                    target = canon(nv, tedges)
                    stats["cases"] += 1
                    if target not in Bcls[nv]:
                        gfails.append(("not buildable", edges(P), extra, c0, spine)); continue
                    # constructive procedure of the proof
                    E = P; loc = {v: v for v in range(n0)}  # seed vertex -> current label
                    okp = True
                    for w, c in zip(W, extra):
                        for _ in range(c):
                            F, f = twin(E, loc[w])
                            if F is None:
                                okp = False; break
                            loc = {k: f(v) for k, v in loc.items()}; E = F
                        if not okp: break
                    if not okp:
                        stats["procedure: twin unavailable (seed n=%d)" % n0] += 1
                        if n0 > 2:
                            gfails.append(("twin unavailable", edges(P), extra, c0, spine))
                        continue
                    if loc[z] != 0:
                        gfails.append(("z moved", edges(P), extra)); continue
                    cur = 0  # label of current spine vertex, which is at an end
                    def endins(E, at):
                        m = len(E) - 1
                        if at == 0:
                            return insert(E, m + 1, 0)[0], m + 1, 0  # new label m+1; vertex 0 stays 0
                        else:
                            return insert(E, 0, m)[0], 0, m + 1       # new label 0; top becomes m+1
                    for _ in range(c0):
                        E, newv, cur = endins(E, cur)
                    for ci in spine:
                        E, newv, _ = endins(E, cur)
                        cur = newv
                        for _ in range(ci):
                            E, _, cur = endins(E, cur)
                    if canon(len(E), edges(E)) != target or not is_graceful_tree(edges(E), len(E)):
                        gfails.append(("procedure built wrong tree", edges(P), extra, c0, spine))
                    else:
                        stats["procedure ok"] += 1
                        if E not in B[len(E)]:
                            gfails.append(("built placement not buildable", edges(P)))
print("Theorem G:", dict(stats))
print("Theorem G failures:", len(gfails), gfails[:5])
