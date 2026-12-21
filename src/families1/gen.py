"""Explicit build chains for T(a,b,L), L = 1 (mod 3), from the caterpillar core C1 (see WRITEUP.md).

Vertices: A, B, w, p1..pL, x1..xa (leaves of A), y1..yb (leaves of B).
C1(M) = the line  B A p1 p3 p5 ... p4 p2 w  : w on the top slot, the path w,p1..pM in zigzag order
        (p1 on slot 2, p2 on top-1, p3 on slot 3, ...), A on slot 1, B on slot 0.
        Built by end inserts (path from its far end, then A, then B, each on slot 0 or the top).

Family F1 (every L = 1 mod 3, L >= 4; a >= d, a = d mod 2, every b), h = (L-1)/3, d = ceil(h/2), s = h+2:
   C1(L-1); x's one at a time on slot s (d of them); p_L on slot s; then (a-d)/2 two-leaf steps that put one x
   on slot s (left of p_L) and one x right after the x-block; then the b y's on the top slot (end inserts on B).
   Line after the x part:  C1(L-1) with the word x^u p_L x^(u+d) inserted before core slot s.
Family R3 (L = 7 or 13 mod 15, every a <= b; L = 1 handled the same way): C1(L), then a two-leaf steps
   (x into the x-block, y into the y-block), blocks before fixed core slots gx, gy; then b-a y's on the top.
       L = 7 (mod 15):  gy = (L+8)/5,  gx = (L+2) - (2*gy - 4)
       L = 13 (mod 15): gx = (L+7)/5,  gy = (L+2) - (2*gx - 3)
       L = 1:           gx = 1, gy = 3
Family R4 (L = 1 mod 15, L >= 16; a even, every b): C1(L), then a/2 two-leaf steps adding one x to each of two
   x-blocks, before core slots g1 = (L+9)/5 and g2 = (L+2) - (2*g1 - 4); then b y's on the top.
For a > b swap the names of the two stars (build T(b,a,L) and rename).

The chain is emitted as the sequence of lines; the steps (new vertices and their slots in the new line) are read
off by comparing consecutive lines, and the whole chain is verified by ../families/check.py (independent checker).
Usage: python3 gen.py AMAX LMAX   (checks every covered open triple with a, b <= AMAX, L <= LMAX, L = 1 mod 3)
       python3 gen.py big         (a few triples with several hundred dots)
Writes gen.chain in src/peelreplay/replay.py format for a sample of triples."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'families'))
from check import check_chain, replay_text

def zig_top(names):
    """zigzag of the path names[0], names[1], ... with names[0] on the top slot, names[1] on slot 0, ..."""
    M = len(names); line = [None] * M
    for i, q in enumerate(names):
        line[M - 1 - i // 2 if i % 2 == 0 else i // 2] = q
    return line

def c1_lines(M):
    """lines of the C1(M) build: path w,p1..pM by end inserts from the far end, then A, then B."""
    P = ['w'] + ['p%d' % i for i in range(1, M + 1)]
    final = zig_top(P); pos = {v: i for i, v in enumerate(final)}
    lines = []
    for k in range(len(P) - 2, -1, -1):          # sub-path P[k:], placed in final relative order
        sub = set(P[k:]); lines.append([v for v in final if v in sub])
    z = lines[-1]
    lines.append(['A'] + z); lines.append(['B', 'A'] + z)
    return lines

def ins(core, gaps):
    """insert words into core: gaps = {core slot g: list of names placed before core[g]}."""
    out = []
    for g in range(len(core) + 1):
        out += gaps.get(g, [])
        if g < len(core): out.append(core[g])
    return out

def chain_lines(a, b, L):
    """lines of a chain for T(a,b,L), L = 1 mod 3, with A's leaves in the blocks; None if F1/R3/R4 do not apply."""
    X = ['x%d' % i for i in range(1, a + 1)]; Y = ['y%d' % i for i in range(1, b + 1)]
    h = (L - 1) // 3; d = (h + 1) // 2; s = h + 2
    lines = None
    if (L % 15 in (7, 13) or L == 1) and a <= b:
        core = c1_lines(L); C = core[-1]; T = len(C) - 1
        if L == 1: gx, gy = 1, 3
        elif L % 15 == 7: gy = (L + 8) // 5; gx = T - (2 * gy - 4)
        else: gx = (L + 7) // 5; gy = T - (2 * gx - 3)
        lines = core + [ins(C, {gx: X[:t][::-1], gy: Y[:t][::-1]}) for t in range(1, a + 1)]
        tail = Y[a:]
    elif L >= 4 and a >= d and (a - d) % 2 == 0:
        core = c1_lines(L - 1); C = core[-1]; pL = 'p%d' % L
        lines = core + [ins(C, {s: X[:t]}) for t in range(1, d + 1)]
        lines.append(ins(C, {s: [pL] + X[:d]}))
        u = 0; nxt = d
        while nxt < a:
            u += 1; left = X[nxt]; right = X[nxt + 1]; nxt += 2
            word = lines[-1][s:s + 2 * u + d - 1]      # current word x^(u-1) p_L x^(u-1+d)
            lines.append(ins(C, {s: [left] + word + [right]}))
        tail = Y
    elif L % 15 == 1 and L >= 16 and a % 2 == 0:
        core = c1_lines(L); C = core[-1]; T = len(C) - 1
        g1 = (L + 9) // 5; g2 = T - (2 * g1 - 4)
        lines = core + [ins(C, {g1: X[0:2 * t:2][::-1], g2: X[1:2 * t:2][::-1]}) for t in range(1, a // 2 + 1)]
        tail = Y
    if lines is None: return None
    for y in tail: lines.append(lines[-1] + [y])        # y on the top slot, B is on slot 0
    return lines

def to_chain(lines, a, b, L):
    edges = [('A', 'w'), ('B', 'w'), ('w', 'p1')] + [('p%d' % i, 'p%d' % (i + 1)) for i in range(1, L)]
    edges += [('A', 'x%d' % i) for i in range(1, a + 1)] + [('B', 'y%d' % i) for i in range(1, b + 1)]
    steps = []
    for prev, cur in zip(lines, lines[1:]):
        old = set(prev); st = [(v, i) for i, v in enumerate(cur) if v not in old]
        assert [v for v in cur if v in old] == prev, "old dots must keep their order"
        assert len(st) in (1, 2)
        steps.append(st)
    return edges, lines[0], steps

def build(a, b, L):
    """chain for T(a,b,L) with names A,B possibly swapped (a > b); returns (edges, start, steps) or None."""
    ls = chain_lines(a, b, L)
    if ls is not None: return to_chain(ls, a, b, L)
    ls = chain_lines(b, a, L)
    if ls is None: return None
    sw = {'A': 'B', 'B': 'A'}
    def ren(v):
        if v in sw: return sw[v]
        if v[0] == 'x': return 'y' + v[1:]
        if v[0] == 'y': return 'x' + v[1:]
        return v
    return to_chain([[ren(v) for v in l] for l in ls], a, b, L)

def is_open(a, b, L):
    return L % 3 == 1 and a >= 1 and b >= 1 and (abs(a - b) % 2 == 1 or abs(a - b) >= 4)

def numeric(edges, start, steps):
    """turn names into integers for check.py / replay.py"""
    names = sorted({v for e in edges for v in e}); idx = {v: i for i, v in enumerate(names)}
    return ([(idx[u], idx[v]) for u, v in edges], [idx[v] for v in start],
            [[(idx[v], s) for v, s in st] for st in steps])

if __name__ == "__main__":
    if sys.argv[1] == 'big':
        cases = [(150, 151, 301), (100, 103, 331), (40, 87, 199), (61, 60, 250), (8, 200, 103), (121, 7, 280)]
        for a, b, L in cases:
            r = build(a, b, L)
            if r is None: print((a, b, L), "not covered"); continue
            check_chain(*numeric(*r)); print((a, b, L), "n =", a + b + L + 3, "ok,", len(r[2]), "steps")
        sys.exit()
    AM, LM = int(sys.argv[1]), int(sys.argv[2]); ok = cov = tot = 0; fam = {}
    for L in range(1, LM + 1, 3):
        for a in range(1, AM + 1):
            for b in range(1, AM + 1):
                if not is_open(a, b, L): continue
                tot += 1
                r = build(a, b, L)
                if r is None: continue
                check_chain(*numeric(*r)); cov += 1
    print("open triples (a, b <= %d, L <= %d):" % (AM, LM), tot, "; chains built and checked:", cov)
    with open("gen.chain", "w") as f:
        for (a, b, L) in [(1, 2, 1), (2, 5, 4), (3, 2, 10), (2, 9, 13), (5, 4, 16), (3, 8, 22), (6, 11, 31)]:
            r = build(a, b, L)
            if r: f.write(replay_text("T%d_%d_%d" % (a, b, L), *numeric(*r)) + '\n')
