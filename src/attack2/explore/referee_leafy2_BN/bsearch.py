"""Referee BN: all buildable placements (edge sets in labels) up to n vertices, by BFS over insertions
(Lemma IC applied directly).  Then: diameter<=4 trees 'centre c with b leaves and arms s_i' having a buildable
placement with c at label 0, compared with Theorem D's hypothesis."""
import sys
from thmd import Mof, multiset_perms
N = int(sys.argv[1])
def ins_all(P, m):
    # P: frozenset of (x,y) labels, m edges
    out = []
    for g in range(0, m + 2):
        c = sorted(y - x for x, y in P if x < g <= y)
        r = m + 1 - len(c)
        if c != list(range(r, m + 1)): continue
        sh = lambda t: t if t < g else t + 1
        base = [(sh(x), sh(y)) for x, y in P]
        for u in (g - r, g + r - 1):
            if 0 <= u <= m:
                un = sh(u)
                out.append(frozenset(base + [tuple(sorted((un, g)))]))
    return out
level = {frozenset([(0, 1)])}
counts = [1]
levels = [level]
for m in range(1, N - 1):
    nxt = set()
    for P in level:
        nxt.update(ins_all(P, m))
    level = nxt; levels.append(level); counts.append(len(level))
print("buildable placements n=2..%d:" % N, counts)
def dia4_params(P, nv):
    adj = [[] for _ in range(nv)]
    for x, y in P: adj[x].append(y); adj[y].append(x)
    b = 0; arms = []
    for w in adj[0]:
        ch = [z for z in adj[w] if z != 0]
        if any(len(adj[z]) > 1 for z in ch): return None
        if ch: arms.append(len(ch))
        else: b += 1
    return (b, tuple(sorted(arms, reverse=True)))
for m, lev in enumerate(levels, start=1):
    nv = m + 1
    found = set()
    for P in lev:
        t = dia4_params(P, nv)
        if t: found.add(t)
    D = {t for t in found if any(t[0] + len(o) >= 2 * Mof(o) + 1 for o in multiset_perms(t[1]))}
    # all params of this size covered by D:
    from thmd import arm_multisets
    allD = set()
    for b in range(0, nv):
        for arms in arm_multisets(nv - 1 - b):
            if 1 + b + sum(s + 1 for s in arms) == nv and b + len(arms) > 0:
                if any(b + len(o) >= 2 * Mof(o) + 1 for o in multiset_perms(arms)): allD.add((b, arms))
    missing = allD - found
    extra = sorted(found - allD)
    print(f"n={nv}: (b,arms) with centre at 0 in some buildable placement: {len(found)}; Theorem D covers {len(allD)}; "
          f"D-covered but not found: {len(missing)}; found but not D-covered: {len(extra)} e.g. {extra[:6]}")
# even spiders with legs of length 2: centre at 0 in some buildable placement?
for m, lev in enumerate(levels, start=1):
    nv = m + 1
    if (nv - 1) % 2 == 0 and ((nv - 1) // 2) % 2 == 0:
        k = (nv - 1) // 2
        hit = any(dia4_params(P, nv) == (0, (1,) * k) for P in lev)
        print(f"spider with {k} legs of length 2 (n={nv}): centre at 0 in a buildable placement: {hit}")
