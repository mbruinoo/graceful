"""Chains for T(a,b,L) from two-port bases (WRITEUP.md).  A base is a chain of lines ending in a line with an
A-port and a B-port that are compatible (section 1); then the x's go in one by one at the A-port and the y's at the
B-port.  Bases:  F (fold, L = 1 or 2 mod 4, L >= 10 with L = 1, 10 mod 12 for two ports) at (a0,b0) = (0,0);
G (L = 4 mod 12, L >= 16) at (1,0); W (wrap, L = 25 mod 30) at (1,0);  L = 4: a fixed base at (0,0) found by search.
build(a, b, L) returns the list of lines (names A B w p_i x_i y_i) or None.
Usage: python3 gen2.py AMAX LMAX   check every open triple covered, a, b <= AMAX, L <= LMAX (L = 1 mod 3)
       python3 gen2.py big        a few triples with several hundred dots"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'families'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'families1'))
from lines import tree_par, graceful, is_port, ports, compatible, shadow_size
from famF import fold_order, lines_from_order
from famG import G_order
from famW import W_order
BASE4 = [['B', 'w'], ['B', 'p1', 'w'], ['B', 'p1', 'p2', 'w'], ['B', 'p1', 'p3', 'p2', 'w'],
         ['B', 'p1', 'A', 'p3', 'p2', 'p4', 'w']]
def base(L):
    """(lines, a0, b0) of a two-port base for T(a0,b0,L), or None"""
    if L == 4: return BASE4, 0, 0
    if L >= 10 and L % 12 in (1, 10):
        final, steps = fold_order(L); return lines_from_order(final, steps), 0, 0
    if L >= 16 and L % 12 == 4:
        final, steps = G_order(L); return lines_from_order(final, steps), 1, 0
    if L % 30 == 25:
        final, steps = W_order(L); return lines_from_order(final, steps), 1, 0
    return None
def two_ports(line, par):
    for ga in ports(line, par, 'A'):
        for gb in ports(line, par, 'B'):
            if compatible(line, par, ga, gb): return ga, gb
    return None
def grow(lines, par, a0, b0, a, b):
    """add a-a0 x's at the A-port, then b-b0 y's at the B-port"""
    line = lines[-1]; gp = two_ports(line, par); assert gp
    g = {'A': gp[0], 'B': gp[1]}; out = list(lines); cnt = {'A': a0, 'B': b0}
    for hub, want, nm in (('A', a, 'x'), ('B', b, 'y')):
        while cnt[hub] < want:
            cnt[hub] += 1; v = '%s%d' % (nm, cnt[hub]); gg = g[hub]
            pos = {u: i for i, u in enumerate(line)}; h = pos[hub]
            assert is_port(line, par, gg, hub)
            line = line[:gg] + [v] + line[gg:]
            g[hub] = gg if gg <= h else gg + 1
            other = 'B' if hub == 'A' else 'A'
            if g[other] > gg: g[other] += 1
            out.append(line)
    return out
def swap(lines):
    sw = {'A': 'B', 'B': 'A'}
    def ren(v):
        if v in sw: return sw[v]
        if v[0] == 'x': return 'y' + v[1:]
        if v[0] == 'y': return 'x' + v[1:]
        return v
    return [[ren(v) for v in l] for l in lines]
def build(a, b, L):
    bs = base(L)
    if bs is None: return None
    lines, a0, b0 = bs; par = tree_par(L)
    if a >= a0 and b >= b0: return grow(lines, par, a0, b0, a, b)
    if b >= a0 and a >= b0: return swap(grow(lines, par, a0, b0, b, a))
    return None
def to_chain(lines, a, b, L):
    edges = [('A', 'w'), ('B', 'w'), ('w', 'p1')] + [('p%d' % i, 'p%d' % (i + 1)) for i in range(1, L)]
    edges += [('A', 'x%d' % i) for i in range(1, a + 1)] + [('B', 'y%d' % i) for i in range(1, b + 1)]
    steps = []
    for prev, cur in zip(lines, lines[1:]):
        old = set(prev); st = [(v, i) for i, v in enumerate(cur) if v not in old]
        assert [v for v in cur if v in old] == prev, "old dots must keep their order"
        assert len(st) in (1, 2); steps.append(st)
    return edges, lines[0], steps
def numeric(edges, start, steps):
    names = sorted({v for e in edges for v in e}); idx = {v: i for i, v in enumerate(names)}
    return ([(idx[u], idx[v]) for u, v in edges], [idx[v] for v in start], [[(idx[v], s) for v, s in st] for st in steps])
def is_open(a, b, L):
    return L % 3 == 1 and a >= 1 and b >= 1 and (abs(a - b) % 2 == 1 or abs(a - b) >= 4)
if __name__ == "__main__":
    from check import check_chain, replay_text
    if sys.argv[1] == 'big':
        cases = [(150, 151, 301), (2, 3, 235), (40, 1, 175), (100, 103, 334), (3, 200, 157), (61, 60, 250), (8, 2, 241), (121, 7, 280), (2, 9, 400), (1, 2, 409)]
        for a, b, L in cases:
            ls = build(a, b, L)
            if ls is None: print((a, b, L), "no base"); continue
            check_chain(*numeric(*to_chain(ls, a, b, L))); print((a, b, L), "n =", a + b + L + 3, "ok,", len(ls) - 1, "steps")
        sys.exit()
    AM, LM = int(sys.argv[1]), int(sys.argv[2]); tot = cov = 0
    for L in range(1, LM + 1, 3):
        for a in range(1, AM + 1):
            for b in range(1, AM + 1):
                if not is_open(a, b, L): continue
                tot += 1; ls = build(a, b, L)
                if ls is None: continue
                check_chain(*numeric(*to_chain(ls, a, b, L))); cov += 1
    print("open triples (a, b <= %d, L <= %d): %d; built and checked by the two-port bases: %d" % (AM, LM, tot, cov))
