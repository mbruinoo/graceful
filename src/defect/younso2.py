"""Part A, continued: counts over all bijections (Younso's convention), the shape of the 144 joint moves in our
band language, and the chain questions for his 12-vertex target.  python3 younso2.py"""
import sys
from functools import lru_cache
from collections import Counter
from younso import graceful_bijections, insert, is_graceful, lengths, band

names = ['A', 'B', 'C', 'D', 'u', 'r', 'l1', 'l2', 'l3', 'l4', 'x', 'y']
ix = {s: i for i, s in enumerate(names)}
E = [(ix[a], ix[b]) for a, b in [('A','B'), ('B','C'), ('B','D'), ('C','u'), ('D','r'),
                                  ('A','l1'), ('A','l2'), ('A','l3'), ('A','l4')]]
n = 10; r, x, y = ix['r'], ix['x'], ix['y']
E1 = E + [(r, x)]; E2 = E1 + [(x, y)]
B = graceful_bijections(n, E)
first = sec = joint_orders = 0; shapes = Counter()
for p in B:
    for g in range(n+1):
        q = insert(list(p), g) + [g]
        if is_graceful(q, E1):
            first += 1
            sec += sum(is_graceful(insert(q, h) + [h], E2) for h in range(n+2))
    ok = False
    for s1 in range(n+2):
        for s2 in range(n+2):
            if abs(s1 - s2) < 2: continue
            lo, hi = min(s1, s2), max(s1, s2)
            q = [s + (s >= lo) for s in p]; q = [s + (s >= hi) for s in q]
            fin = q + [s1, s2]
            if not is_graceful(fin, E2): continue
            ok = True
            # step 1: x alone, inserted into p at its gap; step 2: y inserted
            gx = s1 - (s2 < s1)              # x's slot on the 11-dot middle line
            mid = insert(list(p), gx) + [gx]
            dbl, mis = band(mid, E1)
            # shadow of x's gap in p: brackets passing over gap gx (between slots gx-1 and gx)
            shadow = sorted(abs(p[a]-p[b]) for a, b in E if min(p[a], p[b]) < gx <= max(p[a], p[b]))
            top = shadow == list(range(n - len(shadow), n))
            ex = abs(mid[x] - mid[r]); ey = abs(fin[y] - fin[x])
            shapes[(f"D={dbl} M={mis}", f"x-bracket {ex}", f"y-bracket {ey}",
                    f"shadow of x-gap {'= top set' if top else shadow}", f"slots {abs(s1-s2)} apart")] += 1
    joint_orders += ok
print(f"over all {len(B)} graceful bijections of the predecessor: first insertions {first}, second insertions {sec},"
      f" orders with a separated joint insertion {joint_orders}")
for k, v in sorted(shapes.items()): print(' ', v, ' | '.join(k))

# --- chain questions on the target, our conventions (lines up to automorphism = edge sets on slots) ---
def key(pos, edges): return frozenset((min(pos[a], pos[b]), max(pos[a], pos[b])) for a, b in edges)

@lru_cache(maxsize=None)
def reducible(es, m):
    """some chain of single graceful peels from this graceful line (edge set on slots 0..m-1) to one edge"""
    if m == 2: return True
    deg = Counter()
    for a, b in es: deg[a] += 1; deg[b] += 1
    for s in range(m):
        if deg[s] != 1: continue
        ne = frozenset((a - (a > s), b - (b > s)) for a, b in es if s not in (a, b))
        if len({b - a for a, b in ne}) == m - 2 and reducible(ne, m - 1): return True
    return False

BT = graceful_bijections(12, E2)
print(f"target: {len(BT)} graceful bijections, {len({key(p, E2) for p in BT})} lines up to automorphism")
red = [p for p in BT if reducible(key(p, E2), 12)]
print(f"  lines with a single-insert chain: {len({key(p, E2) for p in red})}")
lastleaf = Counter()
for p in red:
    for v in range(12):
        nb = [a if b == v else b for a, b in E2 if v in (a, b)]
        if len(nb) != 1: continue
        s = p[v]; Ev = [(a, b) for a, b in E2 if v not in (a, b)]
        q = [t - (t > s) for t in p]
        if is_graceful([q[i] for i in range(12)], Ev):
            # peeled line must itself be reducible
            if reducible(key(q, Ev), 11): lastleaf[names[v]] += 1
print("  leaves that can be the last single insert of a chain (count of target bijections):", dict(lastleaf))
# y last, any build of the 11-vertex tree P+x
cnt_y_peel = cnt_y_red = 0
for p in BT:
    s = p[y]; q = [t - (t > s) for t in p]
    if is_graceful(q, E1):
        cnt_y_peel += 1; cnt_y_red += reducible(key(q, E1), 11)
print(f"  target lines in which y peels: {cnt_y_peel}; of these, peeled line has a chain: {cnt_y_red}")
