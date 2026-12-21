"""Chains for T(a,b,L) from two-port bases (WRITEUP.md).  A base is a chain of lines ending in a line with an
A-port and a B-port that are compatible (section 1); then the x's go in one by one at the A-port and the y's at the
B-port.  Bases:  F (fold, L = 1 or 2 mod 4, L >= 10 with L = 1, 10 mod 12 for two ports) at (a0,b0) = (0,0);
G (L = 4 mod 12, L >= 16) at (1,0); W (wrap, L = 25 mod 30) at (1,0); Z (zigzag plus one two-leaf step, L = 1 mod 15) at (1,0);
L = 19: two bases found by search at (4,1) and (3,2), and one fixed chain for T(1,2,19).  L = 4: a fixed base at (0,0) found by search.
build(a, b, L) returns the list of lines (names A B w p_i x_i y_i) or None.
Usage: python3 gen2.py AMAX LMAX   check every open triple covered, a, b <= AMAX, L <= LMAX (L = 1 mod 3)
       python3 gen2.py big        a few triples with several hundred dots
       python3 gen2.py replay     write all2.chain: every triple left open by families1 (a, b <= 30, L <= 40) and
                                  7 big ones, for ../peelreplay/replay.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'families'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'families1'))
from lines import tree_par, graceful, is_port, ports, compatible, shadow_size
from famF import fold_order, lines_from_order
from famG import G_order
from famW import W_order
from famZ import Z_lines
BASE4 = [['B', 'w'], ['B', 'p1', 'w'], ['B', 'p1', 'p2', 'w'], ['B', 'p1', 'p3', 'p2', 'w'],
         ['B', 'p1', 'A', 'p3', 'p2', 'p4', 'w']]
# L = 19: no two-port base with a0 + b0 <= 4 exists (pcs.cpp, exhaustive); two found by pcs.cpp (PORT=2, seed 1),
# and one direct chain for T(1,2,19) found by csearch.cpp (seed 1).  Format of csearch / pcs output.
CH19 = {(4, 1): "p3-p2 p4@2 p5@0 D(p1@1,p6@4) w@4 p7@1 D(A@2,p8@7) p9@2 D(B@8,p10@6) D(p11@6,y@7) p12@8 D(p13@7,x@12) "
                "p14@9 D(p15@8,x@14) p16@10 D(p17@9,x@17) p18@11 D(p19@10,x@21)",
        (3, 2): "p8-p7 p9@2 p6@1 p5@2 p10@0 p11@6 p4@3 p3@4 p2@4 D(p1@2,p12@4) p13@6 D(w@8,p14@5) B@7 D(p15@8,y@9) "
                "D(A@7,y@11) x@9 p16@9 D(p17@11,x@10) D(p18@9,x@14) p19@11"}
FIXED = {(1, 2, 19): "p8-p7 p9@1 p10@1 p6@0 p11@3 p5@6 p12@3 p4@0 p13@5 p3@10 p2@0 p14@6 p15@7 p16@7 p17@8 p18@8 p1@17 "
                     "w@0 B@19 A@19 D(p19@18,y@6) D(x@8,y@18)"}
def parse_chain(text):
    """lines of a chain written as by csearch.cpp / pcs.cpp; leaves are numbered x1, x2, ... in order of entry"""
    import re
    tok = text.split(); u, v = tok[0].split('-'); lines = [[u, v]]; cnt = {'x': 0, 'y': 0}
    def nm(t):
        if t in cnt: cnt[t] += 1; return '%s%d' % (t, cnt[t])
        return t
    for t in tok[1:]:
        st = re.findall(r'([A-Za-z]+\d*)@(\d+)', t); line = list(lines[-1])
        st = [(nm(a), int(b)) for a, b in st]
        for a, b in sorted(st, key=lambda q: q[1]): line.insert(b, a)
        lines.append(line)
    return lines
def bases(L):
    """list of (lines, a0, b0): two-port bases for T(a0,b0,L)"""
    if L == 19: return [(parse_chain(t), a0, b0) for (a0, b0), t in CH19.items()]
    b = base(L)
    return [b] if b else []
def base(L):
    """(lines, a0, b0) of a two-port base for T(a0,b0,L), or None"""
    if L == 4: return BASE4, 0, 0
    if L >= 10 and L % 12 in (1, 10):
        final, steps = fold_order(L); return lines_from_order(final, steps), 0, 0
    if L >= 16 and L % 12 == 4:
        final, steps = G_order(L); return lines_from_order(final, steps), 1, 0
    if L % 30 == 25:
        final, steps = W_order(L); return lines_from_order(final, steps), 1, 0
    if L % 15 == 1 and L >= 16:
        return Z_lines(L), 1, 0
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
    if (a, b, L) in FIXED: return parse_chain(FIXED[(a, b, L)])
    if (b, a, L) in FIXED: return swap(parse_chain(FIXED[(b, a, L)]))
    par = tree_par(L)
    for lines, a0, b0 in bases(L):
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
    if sys.argv[1] == 'replay':
        # every open triple left uncovered by families1 (a, b <= 30, L <= 40), plus the big cases, for replay.py
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'families1'))
        from gen import chain_lines
        n = 0
        with open("all2.chain", "w") as f:
            todo = [(a, b, L) for L in range(1, 41, 3) for a in range(1, 31) for b in range(1, 31)
                    if is_open(a, b, L) and chain_lines(a, b, L) is None and chain_lines(b, a, L) is None]
            todo += [(150, 151, 301), (2, 3, 235), (40, 1, 175), (5, 11, 211), (1, 7, 271), (100, 103, 334), (2, 9, 400)]
            for a, b, L in todo:
                ls = build(a, b, L); assert ls, (a, b, L)
                f.write(replay_text("T%d_%d_%d" % (a, b, L), *numeric(*to_chain(ls, a, b, L))) + '\n'); n += 1
        print("wrote", n, "chains to all2.chain"); sys.exit()
    if sys.argv[1] == 'big':
        cases = [(150, 151, 301), (2, 3, 235), (40, 1, 175), (5, 11, 211), (1, 7, 271), (3, 2, 19), (2, 1, 19), (30, 1, 19), (100, 103, 334), (3, 200, 157), (61, 60, 250), (8, 2, 241), (121, 7, 280), (2, 9, 400), (1, 2, 409)]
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
    with open("gen2.chain", "w") as f:       # a sample for ../peelreplay/replay.py, one per base family
        for (a, b, L) in [(2, 6, 4), (1, 5, 10), (2, 1, 19), (1, 2, 19), (4, 3, 19), (1, 2, 25), (6, 1, 34), (2, 5, 40),
                          (1, 4, 46), (3, 6, 55), (1, 5, 91), (3, 4, 100)]:
            ls = build(a, b, L)
            if ls: f.write(replay_text("T%d_%d_%d" % (a, b, L), *numeric(*to_chain(ls, a, b, L))) + '\n')
