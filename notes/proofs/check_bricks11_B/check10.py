# Reader B (bricks11): whole trees for the deeper-brick form of README 43.10 (first, second, third theorem, top node):
# rough labelling by the joining rule, cuts at letter boundaries, end places, stacking, test from the definition.
import sys, random, time
from multiprocessing import Pool
from common import *
from common import _dpair

# ---------------- branches
class N:
    def __init__(s, w=None, R=None, kids=None):
        s.w, s.R, s.kids = w, R, kids          # end stretch word, or parent word and two branches
        s.size = nodes(w) if kids is None else nodes(R) + kids[0].size + kids[1].size
    @property
    def end(s): return s.kids is None

def height(b): return 0 if b.end else 1 + max(height(k) for k in b.kids)
def count(b):
    if b.end: return 1, 0
    a, c = count(b.kids[0]); d, e = count(b.kids[1]); return a + d, c + e + 1

def set_margins(b, mu, above=0):
    b.m = mu + above
    if not b.end:
        for k in b.kids: set_margins(k, mu, above + nodes(b.R))

# ---------------- which root places are reached; a plan records how
class Rule:
    def __init__(s, rng, three): s.rng, s.three, s.memo = rng, three, {}
    def top(s, b, t):
        key = (id(b), t)
        if key not in s.memo: s.memo[key] = s._top(b, t)
        return s.memo[key]
    def _top(s, b, t):
        m = b.m
        if b.end:
            S = b.size
            if t == S: return ('one',)
            if m <= t <= (S - m) / 2 or (S + m) / 2 <= t <= S - m: return ('two', t)
            if s.three and 3 * m <= t <= S - 2 * m: return ('three', t)
            return None
        w = nodes(b.R)
        rows = [(p, a) for p in (0, 1) for a in (True, False)]
        s.rng.shuffle(rows)
        for p, above in rows:
            P, F = b.kids[p], b.kids[1 - p]
            if above: tP = t - w; x = P.size + w - tP
            else: tP = t - F.size - w; x = F.size - tP
            if not (0 < tP <= P.size and 0 < x < F.size): continue
            f = s.free(F, x)
            if f is None: continue
            q = s.top(P, tP)
            if q is None: continue
            return ('join', p, above, q, f)
        return None
    def free(s, b, x):
        m = b.m
        if b.end: return ('free1',) if m <= x <= b.size - m else None
        w = nodes(b.R)
        lo, hi = x + m, x + w - m
        if lo > hi: return None
        for t in (x + w // 2, lo, hi, x + w // 4, x + (3 * w) // 4):
            if lo <= t <= hi:
                p = s.top(b, t)
                if p is not None: return ('freeJ', p)
        return None

# ---------------- rough labellings
class RP:                                   # part [lo, hi] of the stretch 'key', word read from index 0
    def __init__(s, key, lo, hi): s.key, s.lo, s.hi, s.len = key, lo, hi, hi - lo
class RJ:
    def __init__(s, key): s.key, s.len = key, 0

class Rough:
    def __init__(s): s.line, s.cut, s.stat = [], {}, {}

def build(b, plan):
    r = Rough()
    if plan[0] == 'one':
        A = RP(id(b), 0, b.size); r.line = [A]; r.stat[A, 'f'] = 'top'; r.root = (A, 'f')
    elif plan[0] == 'two':
        t = plan[1]; A = RP(id(b), 0, t); B = RP(id(b), t, b.size); r.line = [A, B]; r.stat[A, 'f'] = 'top'
        if t > b.size / 2: r.stat[B, 'f'] = 'top'; r.stat[A, 'l'] = 'free'
        else: r.stat[A, 'l'] = 'bot'; r.stat[B, 'f'] = 'free'
        r.cut[A] = ((A, 'l'), (B, 'f')); r.root = (A, 'f')
    elif plan[0] == 'three':
        t = plan[1]; m = int(b.m + 0.999); S = b.size
        p0 = RP(id(b), 0, m); p1 = RP(id(b), m, m + S - t); p2 = RP(id(b), m + S - t, S)
        r.line = [p2, p0, p1]
        r.stat.update({(p0, 'f'): 'top', (p0, 'l'): 'bot', (p1, 'f'): 'free', (p1, 'l'): 'bot', (p2, 'f'): 'free'})
        r.cut[p2] = ((p1, 'l'), (p2, 'f')); r.cut[p0] = ((p0, 'l'), (p1, 'f')); r.root = (p0, 'f')
    else:
        _, p, above, q, f = plan
        P, F = b.kids[p], b.kids[1 - p]
        LP = build(P, q); LF = build_free(F, f)
        A = LP.root[0]; u = RJ(id(b)); R = RP(id(b), 0, nodes(b.R))
        i = LP.line.index(A); line = LP.line[:i + 1] + [u, R] + LP.line[i + 1:]
        r.cut.update(LP.cut); r.cut.update(LF.cut); r.stat.update(LP.stat); r.stat.update(LF.stat)
        if A in r.cut: r.cut[R] = r.cut.pop(A)
        r.cut[A] = (LP.root, (u, 'j')); r.cut[u] = ((u, 'j'), (R, 'f'))
        r.stat[R, 'f'] = 'bot'; r.stat[R, 'l'] = 'top'; r.stat[u, 'j'] = 'top'
        if above: r.cut[line[-1]] = ((u, 'j'), LF.root); r.line = line + LF.line
        else: r.cut[LF.line[-1]] = ((u, 'j'), LF.root); r.line = LF.line + line
        r.root = (R, 'l')
    return r

def build_free(b, plan):
    if plan[0] == 'free1':
        A = RP(id(b), 0, b.size); r = Rough(); r.line = [A]; r.stat[A, 'f'] = 'free'; r.root = (A, 'f'); return r
    r = build(b, plan[1]); r.stat[r.root] = 'free'; return r

def top_node(branches, rule, rng):
    order = sorted(range(3), key=lambda i: branches[i].size)
    P, F2, F3 = (branches[i] for i in order)
    if rng.random() < 0.5: F2, F3 = F3, F2
    cands = [rng.randrange(1, P.size) for _ in range(6000)]
    for t in cands:
        f3 = rule.free(F3, F3.size - t) if 0 < F3.size - t else None
        if f3 is None: continue
        f2 = rule.free(F2, P.size - t)
        if f2 is None: continue
        q = rule.top(P, t)
        if q is None: continue
        LP = build(P, q); L2 = build_free(F2, f2); L3 = build_free(F3, f3)
        A = LP.root[0]; u = RJ('top'); i = LP.line.index(A)
        line = LP.line[:i + 1] + [u] + LP.line[i + 1:]
        r = Rough()
        for L in (LP, L2, L3): r.cut.update(L.cut); r.stat.update(L.stat)
        if A in r.cut: r.cut[u] = r.cut.pop(A)
        r.cut[A] = (LP.root, (u, 'j')); r.stat[u, 'j'] = 'top'
        r.cut[L3.line[-1]] = ((u, 'j'), L3.root); r.cut[line[-1]] = ((u, 'j'), L2.root)
        r.line = L3.line + line + L2.line; r.root = None
        return r
    return None

def check_rough(r, mu):
    lo = {}; y = 0
    for b in r.line: lo[b] = y; y += b.len
    idx = {b: i for i, b in enumerate(r.line)}
    assert set(r.cut) == set(r.line[:-1]), 'one edge for each boundary'
    free_on = {}
    for k, b in enumerate(r.line[:-1]):
        ends = r.cut[b]; B = lo[b] + b.len
        a, z = sorted((idx[ends[0][0]], idx[ends[1][0]]))
        assert a <= k < z, 'edge does not cross its boundary'
        st = [r.stat[e] for e in ends]
        pt = [None if st[i] == 'free' else lo[ends[i][0]] + (ends[i][0].len if st[i] == 'top' else 0) for i in (0, 1)]
        assert st != ['free', 'free']
        for i in (0, 1):
            if pt[i] is None:
                p = 2 * B - pt[1 - i]; blk = ends[i][0]
                assert lo[blk] + mu <= p <= lo[blk] + blk.len - mu, ('free point', p - lo[blk], blk.len, mu)
                free_on[blk] = free_on.get(blk, 0) + 1
        if None not in pt: assert pt[0] + pt[1] == 2 * B, ('not halfway', pt, B)
    assert all(v == 1 for v in free_on.values())
    for b in r.line:
        if isinstance(b, RP):
            assert b.len >= mu, ('short piece', b.len)
            a, z = r.stat.get((b, 'f')), r.stat.get((b, 'l'))
            if a in ('top', 'bot') and z in ('top', 'bot'): assert a != z, 'same rim'
    return True

# ---------------- the real tree
def make_tree(branches):
    """branches: one (the whole tree) or three (top node). returns tree, {id(branch): letters}, {id: junction node}"""
    t = Tree(); lets = {}; junc = {}
    def add(b):                         # returns the root node
        if b.end:
            lets[id(b)] = t.stretch(b.w); return lets[id(b)][0][1][0]
        kids = [add(k) for k in b.kids]
        u = t.node(); junc[id(b)] = u
        L = t.stretch(b.R); lets[id(b)] = L
        for k in kids: t.edge(u, k)
        t.edge(u, L[0][1][0]); return L[-1][1][0]
    roots = [add(b) for b in branches]
    if len(branches) == 3:
        u = t.node(); junc['top'] = u
        for k in roots: t.edge(u, k)
    t.colour()
    return t, lets, junc

def realise(t, lets, junc, r, e, info, control=None):
    col = t.col
    parts = {}
    for b in r.line:
        if isinstance(b, RP): parts.setdefault(b.key, []).append(b)
    blk = {}
    for key, ps in parts.items():
        L = lets[key]; cum = [0]
        for c, _ in L: cum.append(cum[-1] + NN[c])
        near = lambda x: min(range(len(cum)), key=lambda k: abs(cum[k] - x))
        ps.sort(key=lambda b: b.lo)
        ks = [0] + [near(b.hi) for b in ps[:-1]] + [len(L)]
        for i, b in enumerate(ps):
            assert ks[i + 1] > ks[i]
            blk[b] = Block(L[ks[i]:ks[i + 1]])
            assert abs(len(blk[b].nodes) - b.len) <= (7 if len(ps) == 3 else 3.5) , ('rounding', len(blk[b].nodes), b.len)
    for b in r.line:
        if isinstance(b, RJ): blk[b] = Block([('0', [junc[b.key]])])
    line = [blk[b] for b in r.line]
    below = []; y = [0, 0]; E = 0
    for B in line:
        below.append(tuple(y)); c = B.counts(col); y[0] += c[0]; y[1] += c[1]; E += abs(c[0] - c[1])
    idx = {b: i for i, b in enumerate(r.line)}
    node = lambda end: blk[end[0]].first if end[1] == 'f' else (blk[end[0]].last if end[1] == 'l' else junc[end[0].key])
    req = {}                             # end -> place (per colour, inside its block)
    for k in range(len(r.line) - 1):
        ends = r.cut[r.line[k]]
        M = sum(below[k]) + len(line[k].nodes)
        st = [r.stat[x] for x in ends]
        both = 'free' not in st
        for i in (0, 1):
            if st[i] == 'free': continue
            blkx = blk[ends[i][0]]; v = node(ends[i])
            val = 0 if both else 1
            if isinstance(ends[i][0], RJ): req[ends[i]] = 0
            else: req[ends[i]] = val if st[i] == 'bot' else side_of(blkx, col, v) - 1 - val
        if both:
            vs = [node(x) for x in ends]
            total = sum(below[idx[ends[i][0]]][col[vs[i]]] + req[ends[i]] for i in (0, 1))
            assert total == M - 1, ('pinned-pinned sum', total, M - 1)
        else:
            i = st.index('free'); x, z = ends[1 - i], ends[i]
            vx, vz = node(x), node(z); ix, iz = idx[x[0]], idx[z[0]]
            if control == 'colour':
                q = (M - 1) - (sum(below[ix]) // 2 + req[x]) - sum(below[iz]) // 2
            else:
                q = (M - 1) - (below[ix][col[vx]] + req[x]) - below[iz][col[vz]]
            c = side_of(blk[z[0]], col, vz)
            if control is None: assert q >= 8 and c - 1 - q >= 7, ('free end near a rim', q, c - 1 - q)
            if not 0 <= q < c: return False, 'place does not exist'
            if control == 'one' and 'done' not in info: q += 1; info['done'] = 1
            req[z] = q
    labs = []
    for b, B in zip(r.line, line):
        if isinstance(b, RJ): labs.append({B.nodes[0]: 0}); continue
        have = {}
        for x in ('f', 'l'):
            if (b, x) in req: have[x] = req[b, x]
        for x, o, vx, vo in (('f', 'l', B.first, B.last), ('l', 'f', B.last, B.first)):
            if (b, x) in r.stat: continue
            st = r.stat.get((b, o))
            assert st is not None, 'both ends unused'
            if st == 'top': have[x] = 1
            elif st == 'bot': have[x] = side_of(B, col, vx) - 2
            else: have[x] = 1
        for x, v in (('f', B.first), ('l', B.last)):
            if x not in have:                          # the root of the whole tree: pinned at the top, on no edge
                assert r.stat.get((b, x)) == 'top', 'end with no place'
                have[x] = side_of(B, col, v) - 2
        p, q = have['f'], have['l']
        if control is None: assert _dpair(B, col, p, q), ('not a pair of the two statements', p, q, len(B.nodes))
        if B.w[0] not in DEEP and control is None: assert rich(B.w) and len(B.w) >= 14
        assert len(B.nodes) >= 22
        lb = label_block(B, col, p, q)
        if lb is None: return False, ('unlabelled', len(B.nodes), B.w[:10], p, q)
        labs.append(lb)
    pl = stack(t, line, labs)
    if control == 'swap': pl = swap_two(t, pl)
    info['E'] = E; info['pieces'] = sum(isinstance(b, RP) for b in r.line)
    info['junctions'] = sum(isinstance(b, RJ) for b in r.line)
    info['threes'] = sum(1 for ps in parts.values() if len(ps) == 3)
    return is_alpha(t, pl), None

# ---------------- shapes
def colour_e(w):
    s = [0, 0]; worst = 0
    for i, c in enumerate(w):
        a, b = OO[c]; s[i & 1] += a; s[1 - (i & 1)] += b; worst = max(worst, abs(s[0] - s[1]))
    return worst

def one(job):
    seed, shape, opt = job
    rng = random.Random(seed); t0 = time.time()
    e = opt.get('e', 2)
    def W(n):
        kind = rng.choice(('deep', 'lob'))
        return word(rng, int(n), kind, e=e)
    E_ = lambda n: N(w=W(n))
    Jn = lambda R, a, b: N(R=R, kids=[a, b])
    # margin mu = 4 Err + 2E + 20 from the counts of this shape
    ends, parents, per = {'first': (4, 3, 2), 'first-mixed': (3, 2, 2), 'second': (3, 2, 2), 'third': (3, 2, 3),
                          'top': (4, 1, 2), 'top2': (6, 3, 2), 'three-levels': (8, 7, 2)}[shape]
    J = parents + (1 if shape.startswith('top') else 0)
    Err = 3.5 * per * ends + J; Emax = 2 * e * (per * ends + parents) + J
    mu = int(4 * Err + 2 * Emax + 20)
    w1 = int(mu * rng.uniform(1.1, 1.3))           # parent next to the root
    w2 = int(max(2.3 * (mu + w1), 4 * w1))         # parents one level down
    ell = int(w2 * rng.uniform(5.5, 7))
    top3 = None
    if shape.startswith('top'):                    # a branch used with its root free needs w well above 2 margins
        w1 = int(mu * rng.uniform(2.8, 3.3)); w2 = int(max(2.3 * (mu + w1), 4 * w1)); ell = int(w2 * rng.uniform(2.2, 3))
    if shape == 'first':
        tree = Jn(W(w1), Jn(W(w2), E_(ell), E_(ell * rng.uniform(1, 1.6))), Jn(W(w2), E_(ell * rng.uniform(1, 1.6)), E_(ell * rng.uniform(1, 2))))
    elif shape == 'first-mixed':
        a = Jn(W(w2), E_(ell), E_(ell * rng.uniform(1, 1.5)))
        tree = Jn(W(w1), a, E_(a.size * rng.uniform(0.45, 2.5)))
    elif shape == 'second':
        # B - S >= 6W, B <= 2S - 10W, and B <= 1.5S - 6W over an end stretch
        S = 26 * w2; a = Jn(W(w2), E_(S), E_(S + 6.5 * w2))
        assert 6 * w2 <= a.kids[1].size - a.kids[0].size and a.kids[1].size <= 1.5 * a.kids[0].size - 6 * w2
        while True:
            end = E_(a.size * rng.uniform(0.72, 0.8))
            s_, b_ = sorted((a.size, end.size))
            if b_ - s_ >= 6 * w2 and b_ <= 1.5 * s_ - 6 * w2: break
        tree = Jn(W(w1), a, end)
    elif shape == 'third':
        S = 3 * ell; D = rng.randrange(2 * w2, max(2 * w2 + 1, S // 4))
        a = Jn(W(w2), E_(S), E_(S + D))
        tree = Jn(W(w1), a, E_(a.size + rng.randrange(-w1 // 4, w1 // 4)))
    elif shape == 'top':
        a = Jn(W(w1), E_(ell), E_(ell * rng.uniform(1, 1.6)))
        x = E_(ell * rng.choice((1, 3, 6))); y = E_(ell * rng.uniform(1, 2))
        top3 = [a, x, y]
    elif shape == 'top2':
        ell = int(w2 * 3.2)          # longer ends at three levels
        inner = Jn(W(w2), E_(ell * 1.2), E_(ell * rng.uniform(1.2, 1.7)))
        deep2 = Jn(W(w1), inner, E_(inner.size * rng.uniform(0.6, 1.6)))
        other = Jn(W(w1), E_(ell), E_(ell * rng.uniform(1, 1.5)))
        top3 = [deep2, other, E_(ell * rng.choice((1.2, 7)))]
    else:
        w3 = int(max(2.3 * (mu + w1 + w2), 4 * w2)); ell = int(w3 * 5.5)
        def low(): return Jn(W(w3), E_(ell), E_(ell * rng.uniform(1, 1.4)))
        def mid(): return Jn(W(w2), low(), low())
        tree = Jn(W(w1), mid(), mid())
    brs = top3 or [tree]
    for b in brs: set_margins(b, mu)
    # the third theorem uses three pieces; the others do not
    rule = Rule(rng, shape == 'third')
    info = {}
    if top3:
        r = top_node(top3, rule, rng)
    else:
        r = None
        for k in range(3000):
            z = rng.randrange(1, tree.size + 1)
            if shape == 'third':                    # prefer places that force an end stretch into three pieces
                rule.memo.clear()
            plan = rule.top(tree, z)
            if plan is not None:
                r = build(tree, plan)
                if shape != 'third' or k > 60 or len({b.key for b in r.line if isinstance(b, RP)}) + 2 <= sum(isinstance(b, RP) for b in r.line) - 1: break
    size = sum(b.size for b in brs) + sum(count(b)[1] for b in brs) + (1 if top3 else 0)
    if r is None: return ('noroot', shape, size)
    control = opt.get('control')
    try:
        check_rough(r, mu)
        t, lets, junc = make_tree(brs)
        for L in lets.values(): assert colour_e(''.join(c for c, _ in L)) <= e
        ok, why = realise(t, lets, junc, r, e, info, control)
    except AssertionError as ex:
        return ('assert', str(ex), size)
    if ok is False and why: return ('nolabel', why, size)
    if ok and control is None:
        assert info['E'] <= Emax and 4 * (3.5 * (info['pieces'] - parents) + info['junctions']) + 2 * info['E'] + 20 <= mu
    kinds = [b.w if b.end else b.R for b in all_branches(brs)]
    nd = sum(w[0] in DEEP for w in kinds)
    lev = max(height(b) for b in brs) + (1 if top3 else 0)
    return ('right' if ok else 'wrong', (shape, lev, mu, nd, len(kinds) - nd, info['threes'], round(time.time() - t0)), t.n)

def all_branches(bs):
    for b in bs:
        yield b
        if not b.end: yield from all_branches(b.kids)

def run(jobs, pool, name, control=False):
    res = []
    for r in pool.imap(one, jobs, chunksize=1): res.append(r)
    c = {}
    for r in res: c[r[0]] = c.get(r[0], 0) + 1
    sizes = [r[2] for r in res]
    print(f'{name}: {c}, nodes {min(sizes)}..{max(sizes)}', flush=True)
    for r in res:
        if r[0] == 'right':
            sh, lev, mu, nd, nl, th, sec = r[1]
            print(f'    {sh:12s} levels {lev}  margin {mu}  stretches deep {nd} lobster {nl}  in three pieces {th}  nodes {r[2]}  {sec}s')
        elif not control: print('    ', r)
    return c

if __name__ == '__main__':
    big = len(sys.argv) > 1 and sys.argv[1] == 'big'
    t0 = time.time(); bad = 0
    shapes = ['first'] * 7 + ['first-mixed'] * 8 + ['second'] * 3 + ['third'] * 6 + ['top'] * 9 + ['top2'] * 2
    if big: shapes = ['three-levels'] * 2 + ['second'] * 4 + ['third'] * 4
    jobs = [(100 + i + (7000 if big else 0), s, {'e': 1 if s in ('three-levels', 'second') else 2}) for i, s in enumerate(shapes)]
    jobs.sort(key=lambda j: ['three-levels', 'second', 'third', 'top2', 'first', 'first-mixed', 'top'].index(j[1]))
    with Pool(4) as pool:
        c = run(jobs, pool, '43.10, whole trees')
        bad += sum(v for k, v in c.items() if k != 'right')
        if c.get('right', 0) < (5 if big else 30): bad += 1
        if not big:
            for ctl in ('colour', 'one', 'swap'):
                cj = [(900 + i, 'top' if i % 2 else 'first-mixed', {'e': 2, 'control': ctl}) for i in range(3)]
                c = run(cj, pool, f'control "{ctl}" (must all fail)', control=True)
                if c.get('right', 0) or c.get('assert', 0) or not c.get('wrong', 0): bad += 1
    print(f'check10: {"PASSED" if not bad else "FAILED"}  ({time.time() - t0:.0f} s)')
    sys.exit(1 if bad else 0)
