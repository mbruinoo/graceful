#!/usr/bin/env python3
"""Build drawings ("panels") of spider placements for the progress page, so a question can be looked at, not only read.

A placement of a spider with the centre at label 0 is a list of legs; each leg is the list of its labels walking out
from the centre, e.g. [[3, 1, 2], [6, 4, 5]] (the format used in src/attack2/explore/leaflast/stuck.py).

    from panels import spider_panel
    p = spider_panel(legs, "stuck", new=None, chips=[("3", "no"), ("4", "ok")], caption="next leg:", note="...")
    json.dump([p, ...], open("panels.json", "w"));  then  say.py "Card" "Testing: ..." --panels @panels.json

Each leg gets its own colour; `new` = index of a leg to draw in red (the one just inserted).

Demo (also a self-test):  python3 tools/relay/panels.py demo L K > panels.json
  every placement of K legs of length L reachable leg by leg from the zigzag, stuck ones first, each with the next-leg
  lengths 1..2L it accepts (green) or refuses (red, struck through)."""
import sys, json
from itertools import combinations

def spider_panel(legs, title, new=None, chips=None, caption=None, note=None):
    edges = []
    for i, leg in enumerate(legs):
        prev = 0
        for v in leg: edges.append([prev, v, 1 if i == new else 2 + i % 6]); prev = v
    p = {"t": title, "edges": edges}
    if chips: p["chips"] = [list(c) for c in chips]
    if caption: p["c"] = caption
    if note: p["n"] = note
    return p

def inserts(f, L, first_only=False):
    """All placements after inserting one whole leg of L labels at the centre (old labels shift, order kept)."""
    m = sum(len(l) for l in f); M = m + L; out = []
    for ns in combinations(range(1, M + 1), L):
        s = set(ns); p = [0] + [v for v in range(1, M + 1) if v not in s]
        g = [tuple(p[v] for v in l) for l in f]; used = set(); ok = True
        for l in g:
            prev = 0
            for v in l:
                d = abs(v - prev)
                if d in used: ok = False; break
                used.add(d); prev = v
            if not ok: break
        if not ok: continue
        def rec(path, left, need):
            if not left: out.append(tuple(g) + (tuple(path[1:]),)); return True
            for v in left:
                d = abs(v - path[-1])
                if d in need and rec(path + [v], left - {v}, need - {d}) and first_only: return True
            return False
        if rec([0], frozenset(s), set(range(1, M + 1)) - used) and first_only: return out
    return out

if __name__ == "__main__" and len(sys.argv) > 3 and sys.argv[1] == "demo":
    L, K = int(sys.argv[2]), int(sys.argv[3])
    level = {(tuple((L - i // 2) if i % 2 == 0 else (i + 1) // 2 for i in range(L)),)}
    for _ in range(K - 1): level = {g for f in level for g in inserts(f, L)}
    rows = []
    for f in sorted(level):
        acc = [(str(x), "ok" if inserts(f, x, True) else "no") for x in range(1, 2 * L + 1)]
        rows.append((dict(acc)[str(L)] == "ok", f, acc))
    rows.sort(key=lambda r: r[0])
    out = [spider_panel(f, ("takes" if e else "STUCK for") + " another leg of %d" % L, new=len(f) - 1, chips=acc, caption="next leg of length:")
           for e, f, acc in rows[:12]]
    json.dump(out, sys.stdout)
