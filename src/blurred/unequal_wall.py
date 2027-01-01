"""UNEQUAL.md, section 2: the row inequality, tested in every row of random beginnings and of random labellings in rows.
For each row: S numbers so far, p nodes with exactly one edge upwards, c = sum of (2 - edges upwards) over the row,
l leaves and b = sum(d-2) in the rows above, eta = S/2 - number.  (I) identity;  (II) p^2 <= 2S+(Q^2+l^2)/2+c+l+4*sum of (d-2)*eta, Q = l-b."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'notes', 'proofs', 'check_below_root_B'))
import numpy as np
from fractions import Fraction as Fr
from rows import Part, copies, grow, two, branch, plain
def check(rows, stages):
    """rows: list of (first number, size), alternately on the two sides; stages: lists of (position up, position down)"""
    deg = [[0]*n for _, n in rows]; ups = [[0]*n for _, n in rows]; F = 0; tight = 9.0
    for i, E in enumerate(stages):
        for x, y in E: deg[i][x] += 1; deg[i+1][y] += 1; ups[i+1][y] += 1
    for r in range(1, len(rows)):
        F += len(stages[r-1]); X = sum(n for _, n in rows[r::-2]); Y = sum(n for _, n in rows[r-1::-2]); S = X+Y; d = X-Y
        up = ups[r]; c = sum(2-u for u in up); p = sum(u == 1 for u in up); B = c; lhs = Fr(0); l = b = 0; bad = Fr(0)
        for y, u in enumerate(up): lhs += (2-u)*(Fr(S, 2)-rows[r][0]-y)
        for i in range(r):
            for x, g in enumerate(deg[i]):
                eta = Fr(S, 2)-rows[i][0]-x; B += 2-g; lhs += (2-g)*eta
                if g == 1: l += 1
                if g > 2: b += g-2; bad += (g-2)*eta
        assert B == 2*(S-F) and lhs == Fr(S, 2)+Fr(B*B, 8)+Fr(B, 4)-Fr(d*d, 2), 'identity'
        if max(up) <= 2:
            right = 2*S+Fr((l-b)**2+l*l, 2)+c+l+4*bad; assert p*p <= right, 'inequality'; tight = min(tight, float(right)/max(1, p*p))
    return tight
class Rec(Part):
    def __init__(s, side): super().__init__(side); s.R = [(0, 1)]; s.E = []
    def plain(s, th): s.E.append([(i, int(y)) for i, y in enumerate(th)]); super().plain(th); s.R.append((s.A, s.n))
    def stage(s, E, n2):
        r = super().stage(E, n2); more = max(x for x, y in E)+1-s.R[-1][1]
        if more > 0: s.R[-1] = (s.R[-1][0], s.R[-1][1]+more)
        s.E.append(E); s.R.append((s.A, s.n)); return r
rng = np.random.default_rng(3); t = []
for u, d, case in ((9, 3, 'O'), (9, 3, 'X'), (9, 4, 'X'), (27, 5, 'O'), (27, 4, 'X')):
    for g in (1, 3):
        p = Rec(0); p.fan(u*g); p.run([(plain(u*g), u*g)]); a = check(p.R, p.E); S, use = copies(*grow(u, d, case), g)
        q = p.arcs()
        try: p.special_row(S, use, None, rng)
        except AssertionError as e:
            if str(e) != 'too few arcs': raise
            continue
        t.append((round(a, 3), round(check(p.R, p.E), 3)))
print('beginnings: right; smallest quotient right/left side (fan alone, with a growing step):', t)
# every alpha-labelling of a small tree in all its ways of being in rows is too many; random stages with contiguous sums instead
random.seed(1); n = 0; best = 9
while n < 20000:
    rows = [(0, random.randint(1, 3))]; free = [rows[0][1], 0]; side = 0; F = 0; st = []; ups = [0]*rows[0][1]
    for _ in range(random.randint(2, 7)):
        m = random.randint(1, 7); D = F-rows[-1][0]-free[1-side]; k = rows[-1][1]; E = []; e = random.randint(1, k+m-1)
        for z in range(D, D+e):
            c = [(x, z-x) for x in range(k) if 0 <= z-x < m]
            if not c: break
            E.append(random.choice(c))
        dn = [0]*k; up = [0]*m
        for x, y in E: dn[x] += 1; up[y] += 1
        if len(E) < e or min(a+b for a, b in zip(ups, dn)) < 1 or max(up) > 2: break
        F += e; st.append(E); rows.append((free[1-side], m)); free[1-side] += m; side = 1-side; ups = up
    if len(st) >= 2: best = min(best, check(rows, st)); n += 1
print('random labellings in rows:', n, 'right; smallest quotient', round(best, 3))
