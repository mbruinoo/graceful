#!/usr/bin/env python3
"""Small branches at a junction, exact rule, no margin (WHAT_STOPS §2).
  junction.py TABLE MAXN
TABLE: output of  BAL=1 DEG=3 src/slots/sets 1 20  (name, nodes on the root's colour, slot set, balance set, join set).
For rooted branches X, Y and a parent stretch of k = 0..3 plain nodes above a junction u, the junction J = k nodes over u(X,Y).
Exact rule (Kotzig 1973, Lemma 5, for several blocks): X, Y whole blocks, u and every stretch node a block of one node, any
order of blocks, each tree edge between blocks takes its own level. Compare the root places this reaches with J's slot set."""
import sys, itertools
from functools import lru_cache

T = {}
for line in open(sys.argv[1]):
    nm, f, S, bal = line.split()[:4]
    T[nm] = (nm.count('('), int(f), int(S), int(bal))

def canon(kids): return '(' + ''.join(sorted(kids)) + ')'
def kids_of(nm):
    out = []; d = 0; s = 1
    for i in range(1, len(nm) - 1):
        d += 1 if nm[i] == '(' else -1
        if d == 0: out.append(nm[s:i+1]); s = i + 1
    return out
# table names are canonical in the program's own order: re-key by sorted form
def sform(nm): return canon([sform(c) for c in kids_of(nm)])
T = {sform(k): v for k, v in T.items()}

@lru_cache(maxsize=None)
def patterns(k, cx, cy, fx, fy):
    """all stackings for colour counts cx = (colour0, colour1) of X, cy of Y: list of (conditions, root place of J)"""
    # blocks: 0 = X, 1 = Y, 2 = u, 3.. = stretch nodes, going up from u
    col = {2: 0}
    for i in range(k): col[3 + i] = (i + 1) % 2
    counts = {0: cx, 1: cy}
    for b, c in col.items(): counts[b] = (1, 0) if c == 0 else (0, 1)
    endc = {0: 1, 1: 1}; endc.update(col)
    edges = [(0, 2), (1, 2)] + [(2 if i == 0 else 2 + i, 3 + i) for i in range(k)]
    root = 2 + k
    res = []
    n = 3 + k
    for order in itertools.permutations(range(n)):
        pos = {b: i for i, b in enumerate(order)}
        below = [(0, 0)]
        for b in order: below.append((below[-1][0] + counts[b][0], below[-1][1] + counts[b][1]))
        spans = [sorted((pos[a], pos[b])) for a, b in edges]
        def assign(level, used):
            if level == n - 1: yield []; return
            for e, (lo, hi) in enumerate(spans):
                if not used >> e & 1 and lo <= level < hi:
                    for rest in assign(level + 1, used | 1 << e): yield [(level, e)] + rest
        for a in assign(0, 0):
            conds = []; ok = True
            for i, e in a:
                x, y = edges[e]
                lo, hi = (x, y) if pos[x] < pos[y] else (y, x)
                p, q = pos[lo], pos[hi]
                # depth(lower end) + nodes of its colour in pieces p+1..i = place(upper end) + other colour in i+1..q-1
                c = endc[lo]; d = 1 - c
                const = (below[i + 1][c] - below[p + 1][c]) - (below[q][d] - below[i + 1][d])
                conds.append((lo, hi, const))
            res.append((tuple(conds), below[pos[root]][col.get(root, 0)], root))
    return res

@lru_cache(maxsize=None)
def solved(k, cx, cy, fx, fy):
    """each cut edge has at most one of X, Y on it, so a stacking fixes their root places: set of (px, py, place of J's root)"""
    out = set()
    for conds, base, root in patterns(k, cx, cy, fx, fy):
        need = {0: None, 1: None}; ok = True
        for lo, hi, const in conds:
            if lo in (0, 1): v, p = lo, fx if lo == 0 else fy; p = p - 1 + const          # depth of v + const = 0
            elif hi in (0, 1): v, p = hi, const                                           # 0 + const = place of v
            else:
                if const != 0: ok = False; break
                continue
            if need[v] is not None and need[v] != p: ok = False; break
            need[v] = p
        if ok: out.add((need[0], need[1], base))
    return tuple(out)

def reach(k, X, Y):
    nx, fx, Sx, _ = T[X]; ny, fy, Sy, _ = T[Y]
    out = 0
    for a, b, base in solved(k, (nx - fx, fx), (ny - fy, fy), fx, fy):
        if 0 <= a < fx and 0 <= b < fy and Sx >> a & 1 and Sy >> b & 1: out |= 1 << base
    return out

def jname(k, X, Y):
    nm = canon([X, Y])
    for _ in range(k): nm = canon([nm])
    return nm

def pop(m): return bin(m).count('1')

if __name__ == '__main__':
    MAXN = int(sys.argv[2])
    # branches usable as X: at most 2 children at the root (all in the table)
    small = sorted((s for s in T if T[s][0] <= MAXN - 2), key=lambda s: (T[s][0], s))
    for k in range(4):
        sys.stdout.flush()
        rows = {}
        for i, X in enumerate(small):
            for Y in small[i:]:
                nj = T[X][0] + T[Y][0] + 1 + k
                if nj > MAXN: continue
                J = jname(k, X, Y)
                S = T[J][2]; R = reach(k, X, Y)
                assert R & ~S == 0, (k, X, Y, R, S)
                r = rows.setdefault(nj, [0, 0, 0, 0, 0, 0])
                r[0] += 1; r[1] += pop(S); r[2] += pop(R); r[3] += (R == S and S != 0); r[4] += (R == 0 and S != 0)
                fj = T[J][1]
                if S == (1 << fj) - 1: r[5] += (R == S)
        print(f"parent stretch {k}: nodes of J | junctions | share of J's root places reached | J with all reached | J with none reached")
        for nj in sorted(rows):
            r = rows[nj]
            if nj >= 8: print(f"  {nj:3d} {r[0]:7d}  {r[2]/max(r[1],1):.3f}  {r[3]:6d}  {r[4]:6d}")
