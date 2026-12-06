"""Contrast for legs longer than 2: with the centre at label 0, is every ordered graceful (OGL) labelling of a spider
a zigzag deal (growth placement)?  Brute force over all labellings with the centre at 0 (spiders on <= 10 vertices).
Counts are of labellings, not up to leg symmetry.

Usage: python3 longer_legs.py
"""
import itertools


def spider(legs):
    edges, v = [], 1
    for L in legs:
        prev = 0
        for _ in range(L):
            edges.append((prev, v)); prev = v; v += 1
    return v, edges


def props(lab, edges, nv):
    m = nv - 1
    if sorted(abs(lab[a] - lab[b]) for a, b in edges) != list(range(1, m + 1)):
        return None
    nb = [[] for _ in range(nv)]
    for a, b in edges:
        nb[a].append(b); nb[b].append(a)
    ogl = all(all(lab[y] > lab[x] for y in nb[x]) or all(lab[y] < lab[x] for y in nb[x]) for x in range(nv))
    es = sorted(edges, key=lambda e: -abs(lab[e[0]] - lab[e[1]]))
    used = set(es[0]); growth = True
    for a, b in es[1:]:
        if (a in used) + (b in used) != 1:
            growth = False; break
        used |= {a, b}
    return ogl, growth


for legs in [(2, 2, 2), (2, 2, 2, 2), (3, 2, 2), (3, 3), (3, 3, 2), (3, 3, 3), (4, 3, 2), (4, 4)]:
    nv, edges = spider(legs)
    tot = og = gr = both = 0
    for perm in itertools.permutations(range(1, nv)):
        lab = (0,) + perm
        r = props(lab, edges, nv)
        if r is None: continue
        tot += 1; og += r[0]; gr += r[1]; both += r[0] and r[1]
    print(f"legs {legs}: centre-0 graceful {tot}, OGL {og}, growth {gr}, OGL&growth (= zigzag deals) {both}, OGL not growth {og - both}")
