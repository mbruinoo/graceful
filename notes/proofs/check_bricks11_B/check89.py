# Reader B (bricks11): whole trees for the deeper-brick forms of 43.8 and 43.9, built by the rules of
# bricks11_B_30dec.md sections 3 and 4 and tested from the definition of an alpha-labelling.
import sys, random, time
from multiprocessing import Pool
from common import *

# ---------------- 43.8
LOBTAB = {'0': (0, 0), '1': (0, 0), '2': (1, 0), '3': (1, 0), '00': (0, 0), '01': (0, 0), '02': (0, 1), '03': (3, 1),
          '10': (0, 0), '11': (0, 0), '12': (0, 1), '13': (0, 2), '20': (1, 0), '21': (1, 0), '22': (0, 0),
          '23': (2, 0), '30': (1, 0), '31': (1, 0), '32': (1, 1), '33': (0, 0)}     # (place of u, depth of x)

class J:                     # a junction: two child branches (letters of the stretch read outwards, J or None)
    pass

def bsides(br):              # nodes of the branch: [colour of its root, the other]
    w, j = br
    s = sides(w)
    if j:
        uc = len(w) & 1
        s[uc] += 1
        for k in j.kids:
            a, b = bsides(k); s[1 - uc] += a; s[uc] += b
    return s

def stretch_word(rng, st, kind, need, ends):
    """ends: list of (position 0 or -1, branch B) at which this stretch is chosen"""
    lo = st['min']
    exc = False
    if kind == 'deep' and len(ends) == 1 and rng.random() < st['exc']: exc = True
    target = max(lo, need) + rng.choice((0, 0, rng.randrange(20)))
    while True:
        first = last = None
        if kind == 'deep':
            for pos, B in ends:
                c = rng.choice('ij') if exc else rng.choice('dg')
                if pos == 0: first = c
                else: last = c
        w = word(rng, target - (NN[last] if last else 0), kind, first=first, last=last)
        if nodes(w) < target: continue
        if exc:
            pos, B = ends[0]
            r = w if pos == 0 else w[::-1]
            if sides(r)[0] < bsides(B)[1] + 6: target += 10; continue
        return w

def make_tree_spec(rng, height, st):
    """returns (junction, nodes asked of its parent stretch, position data)"""
    j = J()
    kids = []
    for i in range(2):
        h = height - 1 if (i == 0 and st['deepest']) else rng.randrange(height)
        kids.append(make_tree_spec(rng, h, st) if h > 0 else None)
    kind = lambda: st['kind'] if st['kind'] != 'mix' else rng.choice(('deep', 'lob'))
    def finish(k, extra, chosen_by=None):
        sub = kids[k]
        need = extra; ends = []
        if sub:
            need += sub.ask
            if sub.case == 'a': ends.append((-1, sub.kids[sub.b]))
        if chosen_by is not None: ends.append((0, chosen_by))
        return (stretch_word(rng, st, kind(), need, ends), sub)
    j.case = rng.choice('ab'); j.b = rng.randrange(2)
    if j.case == 'a':
        j.kids = [finish(0, 0), finish(1, 0)]
        j.ask = sum(bsides(j.kids[j.b])) + 22
    else:
        o = finish(1 - j.b, 0)
        s = finish(j.b, sum(bsides(o)) + 22, chosen_by=o)
        j.kids = [None, None]; j.kids[j.b] = s; j.kids[1 - j.b] = o
        j.s = j.b; j.b = 1 - j.b       # b = the outweighed branch
        j.ask = 0
    return j

def add_branch(t, br, parent):
    w, j = br
    lets = t.stretch(w)
    t.edge(parent, lets[0][1][0])
    if j: add_junction(t, j, lets)

def add_junction(t, j, lets):
    j.u = t.node()
    t.edge(lets[-1][1][0], j.u)
    j.klets = []
    for w, sub in j.kids:
        kl = t.stretch(w)
        t.edge(j.u, kl[0][1][0]); j.klets.append(kl)
        if sub: add_junction(t, sub, kl)

class B38:
    def __init__(s, t, rng, opt): s.t, s.rng, s.opt = t, rng, opt
    def bcount(s, br_letters, j, colour):     # nodes of a colour in the branch hanging by br_letters
        col = s.t.col
        tot = sum(col[v] == colour for _, vs in br_letters for v in vs)
        if j:
            tot += col[j.u] == colour
            for kl, (w, sub) in zip(j.klets, j.kids): tot += s.bcount(kl, sub, colour)
        return tot
    def child(s, lets, j, e):                 # child branch, its node next to u at depth e
        if j is None: return [Req(Block(lets), first=('D', e), last=('D', 5))]
        return s.P(j, lets, e)
    def split(s, j, S):
        """U, A and data for the stretch S (read from u) with outweighed branch kids[j.b]"""
        col = s.t.col
        Bl, Bj = j.klets[j.b], j.kids[j.b][1]
        uc = col[j.u]
        beta1, beta0 = s.bcount(Bl, Bj, 1 - uc), s.bcount(Bl, Bj, uc)
        allS = Block(S)
        sig1 = sum(col[v] != uc for v in allS.nodes); sig0 = len(allS.nodes) - sig1
        deep = S[0][0] in DEEP
        if deep:
            can0 = sig1 >= beta0 + 6; can1 = S[0][0] in 'dg' and sig0 >= beta1 + 8
            assert can0 or can1, ('no rule', sig0, sig1, beta0, beta1, S[0][0])
            if can1 and (not can0 or s.rng.random() < s.opt['m1']): m, d, delta = 1, 2, 0
            else: m, d, delta = 0, 0, 0
        else:
            m = 1 if sig0 >= beta1 + 7 else 2
            d, delta = LOBTAB[''.join(c for c, _ in S[:m])]
        U = Block([('0', [j.u])] + S[:m]); A = S[m:]
        x = U.letters[-1][1][0]
        beta = s.bcount(Bl, Bj, col[x])
        p = side_of(U, col, j.u) - 1 - d
        assert 0 <= p <= 4
        Ureq = Req(U, first=('P', d), last=('D', delta))
        Breq = flip(s.child(Bl, Bj, p))
        return Ureq, Breq, Block(A), delta + beta + s.opt.get('off', 0) * beta * -1, d
    def P(s, j, Rlets, e):                    # R (outward letters) and all below u, the upper end of R at depth e
        if j.case == 'a':
            T = 1 - j.b
            Ureq, Breq, A, apl, d = s.split(j, Rlets[::-1])
            Treq = s.child(j.klets[T], j.kids[T][1], d)
            return Treq + [Ureq] + Breq + [Req(A, first=('P', apl), last=('D', e))]
        Q, d = s.Q(j)
        R = Req(Block(Rlets[::-1]), first=('D', d), last=('P', e))
        return flip([R] + Q)
    def Q(s, j):
        assert j.case == 'b'
        S = j.klets[j.s]; sub = j.kids[j.s][1]
        Y = []; dA = 1; lower = None
        if sub and sub.case == 'a':           # chosen at both ends: cut
            need = sum(bsides(j.kids[j.b])) + 22
            tot = 0
            for k, (c, _) in enumerate(S):
                tot += NN[c]
                if tot >= need: break
            S, lower = S[:k + 1], S[k + 1:]
            assert nodes([c for c, _ in lower]) >= sum(bsides(sub.kids[sub.b])) + (16 if S[0][0] in DEEP else 19)
            s.opt['cuts'] = s.opt.get('cuts', 0) + 1
        Ureq, Breq, A, apl, d = s.split(j, S)
        if lower is not None: Y = flip(s.P(sub, lower, 1))
        elif sub:
            Y, dA = s.Q(sub)
        return [Ureq] + Breq + [Req(A, first=('P', apl), last=('D', dA))] + Y, d

def one38(job):
    seed, kind, height, opt = job
    rng = random.Random(seed); opt = dict(opt)
    st = {'kind': kind, 'min': 29 if kind == 'deep' else 75, 'exc': opt.get('exc', 0.4), 'deepest': opt.get('deepest', True)}
    while True:
        j = make_tree_spec(rng, height, st)
        rk = kind if kind != 'mix' else rng.choice(('deep', 'lob'))
        ends = [(-1, j.kids[j.b])] if j.case == 'a' else []
        root = stretch_word(rng, st, rk, j.ask, ends)
        size = sum(bsides((root, j)))
        if size <= opt.get('cap', 3000): break
    t = Tree()
    lets = t.stretch(root)
    add_junction(t, j, lets)
    t.colour()
    b = B38(t, rng, opt)
    e = rng.randrange(5)
    try:
        reqs = b.P(j, lets, e)
    except AssertionError as ex:
        return ('assert', str(ex), size)
    spoil = None
    if opt.get('control') == 'swap': spoil = swap_two
    ok, pl, why = run_reqs(t, reqs, spoil)
    if why: return ('nolabel', why, size)
    if ok:
        r = lets[0][1][0]; blk = Block(lets)
        col = t.col
        if col.count(col[r]) - 1 - pl[r] != e: return ('wrong', 'root depth', size)
    nj = sum(1 for _ in junctions(j))
    return ('right' if ok else 'wrong', (nj, b.opt.get('cuts', 0)), size)

def junctions(j):
    yield j
    for w, sub in j.kids:
        if sub: yield from junctions(sub)

# ---------------- 43.9
def arm(rng, kind, n, first=None):
    while True:
        w = word(rng, n, kind, first=first)
        if kind == 'deep' or nodes(w) >= n: return w

def spider(arms):
    t = Tree(); u = t.node(); lets = []
    for w in arms:
        L = t.stretch(w); t.edge(u, L[0][1][0]); lets.append(L)
    t.colour()
    return t, u, lets

def find_delta(t, U, place, upto=8):
    """a depth of the last spine node of U when its first node is on `place`"""
    col = t.col
    s = side_of(U, col, U.last)
    for d in range(min(upto, s)):
        if lab(U.w, place, s - 1 - d) is not None: return d
    return None

def mixed_window(w):
    t = w[5:-4] if len(w) >= 10 else ''
    if len(t) < 2: return False
    s = ''.join(t)
    return not (set(s) <= set('13') or all(c == ('02'[i & 1]) for i, c in enumerate(s)) or all(c == ('20'[i & 1]) for i, c in enumerate(s)))

def longarm(rng, extra):
    while True:
        w = word(rng, 96 + extra, 'lob')
        k = 12
        while nodes(w[:k]) < 25: k += 2
        if '00' != w[:2] and mixed_window('0' + w[:k]) and nodes(w[k:]) >= 32 and mixed_window(w[k:]):
            return w, k

def one9(job):
    seed, case, opt = job
    rng = random.Random(seed)
    off = opt.get('off', 0)
    size = lambda lo: lo + rng.choice((0, rng.randrange(12), rng.randrange(120)))
    kind = lambda: rng.choice(('deep', 'lob'))
    low = {'deep': 22, 'lob': 67}
    spoil = swap_two if opt.get('control') == 'swap' else None
    for attempt in range(400):
        if case in ('I0', 'II2', 'I1'):
            xf = rng.choice('dg' if case == 'I1' else 'dgij')
            X = arm(rng, 'deep', size(36), first=xf)
            kY, kG = kind(), kind()
            Y = arm(rng, kY, size(low[kY])); G = arm(rng, kG, size(low[kG]))
            rX, oX = sides(X); rY, oY = sides(Y)
            if case == 'I0' and not rX >= oY + 1: continue
            if case == 'II2' and not oX <= rY + 2: continue
            if case == 'I1' and not oX >= rY + 3: continue
            t, u, (LX, LY, LG) = spider([X, Y, G])
            col = t.col
            U0 = Block([('0', [u])])
            if case == 'I0':
                reqs = [Req(Block(LG), first=('D', 0)), Req(U0), Req(Block(LY), first=('P', 0)),
                        Req(Block(LX), first=('P', oY + off))]
            elif case == 'II2':
                U = Block([('0', [u])] + LX[:2]); d = find_delta(t, U, 3)
                if d is None: return ('assert', 'u on 3 ' + U.w, t.n)
                reqs = [Req(Block(LG), first=('D', 3)), Req(U, first=('P', 3), last=('D', d)),
                        Req(Block(LX[2:]), first=('P', d)), Req(Block(LY), first=('P', oX - 3 + off))]
            else:
                U = Block([('0', [u]), LX[0]])
                reqs = [Req(Block(LG), first=('D', 2)), Req(U, first=('P', 2), last=('D', 0)),
                        Req(Block(LY), first=('P', 0)), Req(Block(LX[1:]), first=('P', rY + off))]
        elif case == 'F':                       # lobster long arm X, deep Y and G
            X, k = longarm(rng, rng.choice((0, 30, 150)))
            Y = arm(rng, 'deep', size(22)); G = arm(rng, 'deep', size(22))
            if rng.random() < 0.5: Y = arm(rng, 'deep', size(200))
            rY, oY = sides(Y); rX, oX = sides(X)
            t, u, (LX, LY, LG) = spider([X, Y, G])
            col = t.col
            if oX <= rY + 3:
                U = Block([('0', [u])] + LX[:k])
                reqs = [Req(Block(LG), first=('D', 4)), Req(U, first=('P', 4), last=('D', 1)),
                        Req(Block(LX[k:]), first=('P', 1)), Req(Block(LY), first=('P', oX - 4 + off))]
                case_done = 'F-II'
            else:
                U = Block([('0', [u]), LX[0]])
                d = {'0': 0, '1': 0, '2': 1, '3': 1}[X[0]]
                p = side_of(U, col, u) - 1 - d
                A = Block(LX[1:])
                a = A.first
                last = ('D', 1) if side_of(A, col, a) - 1 - rY > 1 else ('D', 5)
                reqs = [Req(Block(LG), first=('D', d)), Req(U, first=('P', d), last=('D', 0)),
                        Req(Block(LY), first=('P', p)), Req(A, first=('P', rY + off), last=last)]
                case_done = 'F-I'
        elif case == 'G':                       # deep Z grafted: T, U, B, A; B may itself be a graft (rule G again)
            def B_of(depth):
                if depth == 0: return ('S', arm(rng, 'deep', size(22)))
                return ('G', ('S', arm(rng, 'deep', size(22))), B_of(depth - 1), None)
            T = arm(rng, 'deep', size(22))
            Bsp = B_of(rng.choice((0, 0, 1)))
            def count(sp): return nodes(sp[1]) if sp[0] == 'S' else 1 + count(sp[1]) + count(sp[2]) + nodes(sp[3])
            def fill(sp):
                if sp[0] == 'S': return sp
                Bk = fill(sp[2]); Tk = sp[1]
                nb = count(Bk)
                exc = rng.random() < 0.35
                n = max(44, nb + 18) + rng.choice((0, 0, rng.randrange(40)))
                while True:
                    Z = arm(rng, 'deep', n, first=rng.choice('ij' if exc else 'dg'))
                    if exc:
                        # sig1 >= beta0 + 6
                        def cnt(s):
                            if s[0] == 'S': return sides(s[1])
                            # root = last spine node of Z
                            t_, r_ = Tree(), None
                            r_ = build(t_, s); t_.colour(); c = t_.col[r_]
                            return [sum(x == c for x in t_.col), sum(x != c for x in t_.col)]
                        if sides(Z)[0] < cnt(Bk)[1] + 6: n += 8; continue
                    return ('G', Tk, Bk, Z)
            def build(tr, sp):                   # returns the root node
                if sp[0] == 'S':
                    L = tr.stretch(sp[1]); sp_nodes[id(sp)] = L; return L[0][1][0]
                _, Tk, Bk, Z = sp
                rT = build(tr, Tk); rB = build(tr, Bk); u = tr.node(); L = tr.stretch(Z)
                tr.edge(u, rT); tr.edge(u, rB); tr.edge(u, L[0][1][0])
                sp_nodes[id(sp)] = (u, L)
                return L[-1][1][0]
            sp_nodes = {}
            spec = fill(('G', ('S', T), Bsp, None))
            sp_nodes = {}
            t = Tree(); root = build(t, spec); t.colour(); col = t.col
            def nodes_of(sp):
                if sp[0] == 'S': return [v for _, vs in sp_nodes[id(sp)] for v in vs]
                u, L = sp_nodes[id(sp)]
                return nodes_of(sp[1]) + nodes_of(sp[2]) + [u] + [v for _, vs in L for v in vs]
            m1used = []
            def R(sp, e):                        # sp with its root at depth e
                if sp[0] == 'S': return [Req(Block(sp_nodes[id(sp)]), first=('D', e), last=('D', 5))]
                _, Tk, Bk, Z = sp; u, L = sp_nodes[id(sp)]
                bn = nodes_of(Bk); uc = col[u]
                beta1 = sum(col[v] != uc for v in bn); beta0 = len(bn) - beta1
                sig1 = sum(col[v] != uc for _, vs in L for v in vs); sig0 = nodes(Z) - sig1
                can0 = sig1 >= beta0 + 6
                can1 = Z[0] in 'dg' and sig0 >= beta1 + 10        # room for m = 1; m = 1 is forced when m = 0 fails
                assert can0 or can1, ('rule G: no case', sig0, sig1, beta0, beta1, Z[0])
                if can0 and not (can1 and rng.random() < 0.3): m, d, delta = 0, 0, 0
                else: m, d, delta = 1, 0, {'d': 1, 'g': 2}[Z[0]]
                U = Block([('0', [u])] + L[:m]); A = Block(L[m:])
                if m == 1: m1used.append(1); assert find_delta(t, U, 0) is not None
                x = U.letters[-1][1][0]
                beta = sum(col[v] == col[x] for v in bn)
                p = side_of(U, col, u) - 1 - d
                assert p <= 4
                return (R(Tk, d) + [Req(U, first=('P', d), last=('D', delta))] + flip(R(Bk, p))
                        + [Req(A, first=('P', delta + beta + off), last=('D', e))])
            e = rng.randrange(5)
            reqs = R(spec, e)
        elif case == 'H':
            kR = kind()
            R = arm(rng, kR, size(22 if kR == 'deep' else 67))
            xf = rng.choice(('d', 'g', 'i', 'j', None, 'i'))
            X = arm(rng, 'deep', size(46), first=xf)
            if xf == 'i' and rng.random() < 0.7: X = 'id' + X[1:]
            if nodes(X) < 46: continue
            kY = kind()
            Y = arm(rng, kY, max(low[kY], rng.choice((size(low[kY]), size(int(nodes(X) * 1.1))))))
            special = X[:2] == 'id'
            oX = sides(X)[1]; rY = sides(Y)[0]
            pu = 3 if special else 4
            if not 0 <= oX - pu <= rY - 1: continue
            t, u, (LR, LX, LY) = spider([R, X, Y])
            col = t.col
            U = Block([('0', [u])] + LX[:2]); d = find_delta(t, U, pu)
            if d is None: return ('assert', 'u on 4 ' + U.w, t.n)
            Rb = Block(LR)
            c = side_of(Rb, col, Rb.last)
            q = rng.randrange(c - 5)
            reqs = [Req(Rb, first=('D', pu), last=('P', q)), Req(U, first=('P', pu), last=('D', d)),
                    Req(Block(LX[2:]), first=('P', d)), Req(Block(LY), first=('P', oX - pu + off))]
            case_done = 'H-id' if special else 'H'
        try:
            ok, pl, why = run_reqs(t, reqs, spoil)
        except AssertionError as ex:
            return ('assert', str(ex), t.n)
        if why: return ('nolabel', why, t.n)
        if ok and case == 'H' and pl[Rb.last] != q: return ('wrong', 'root place', t.n)
        if ok and case == 'G' and col.count(col[root]) - 1 - pl[root] != e: return ('wrong', 'root depth', t.n)
        tag = locals().get('case_done', case)
        if case == 'G' and m1used: tag = 'G-m1'
        return ('right' if ok else 'wrong', tag, t.n)
    return ('skipped', case, 0)

def report(name, res, expect_wrong=False):
    c = {}
    for r in res: c[r[0]] = c.get(r[0], 0) + 1
    sizes = [r[2] for r in res if r[2]]
    extra = {}
    for r in res:
        if r[0] == 'right': extra[str(r[1])] = extra.get(str(r[1]), 0) + 1
    print(f'{name}: {c}, nodes {min(sizes)}..{max(sizes)}', flush=True)
    for r in res:
        if r[0] in ('assert', 'nolabel', 'wrong') and not expect_wrong: print('   ', r[:2]); break
    return c, extra

if __name__ == '__main__':
    scale = float(sys.argv[1]) if len(sys.argv) > 1 else 1
    N = lambda k: max(1, int(k * scale))
    bad = 0; t0 = time.time()
    with Pool(4) as pool:
        runs = [('43.8 deep, heights 1-3', [(1000 + i, 'deep', 1 + i % 3, {'m1': 0.0, 'cap': 1500}) for i in range(N(150))]),
                ('43.8 deep, m = 1 where allowed', [(2000 + i, 'deep', 1 + i % 3, {'m1': 1.0, 'exc': 0.0, 'cap': 1500}) for i in range(N(60))]),
                ('43.8 deep and lobster mixed', [(3000 + i, 'mix', 1 + i % 2, {'m1': 0.5, 'cap': 1800}) for i in range(N(60))]),
                ('43.8 deep, up to 5 levels', [(4000 + i, 'deep', 4 + i % 2, {'m1': 0.5, 'cap': 6000, 'deepest': False}) for i in range(N(12))])]
        for name, jobs in runs:
            c, ex = report(name, pool.map(one38, jobs, chunksize=1))
            bad += c.get('wrong', 0) + c.get('assert', 0) + c.get('nolabel', 0)
            js = [eval(k) for k in ex]
            print(f'    junctions up to {max((a for a, b in js), default=0)}, trees with a cut stretch {sum(v for k, v in ex.items() if eval(k)[1])}', flush=True)
        jobs = [(10000 + 1000 * n + i, case, {}) for n, case in enumerate(('I0', 'II2', 'I1', 'F', 'G', 'H')) for i in range(N(80))]
        res = pool.map(one9, jobs, chunksize=4)
        c, ex = report('43.9 three arms and arms on arms', res)
        bad += c.get('wrong', 0) + c.get('assert', 0) + c.get('nolabel', 0)
        print('    right by case:', ex, flush=True)
        ctl = [('control 43.8, two places exchanged', pool.map(one38, [(5000 + i, 'deep', 2, {'m1': 0.5, 'control': 'swap', 'cap': 1500}) for i in range(N(20))])),
               ('control 43.8, a on place delta instead of delta + beta', pool.map(one38, [(6000 + i, 'deep', 2, {'m1': 0.5, 'off': 1, 'cap': 1500}) for i in range(N(20))])),
               ('control 43.9, one place off by one', pool.map(one9, [(20000 + 100 * n + i, case, {'off': 1}) for n, case in enumerate(('I0', 'II2', 'I1', 'F', 'G', 'H')) for i in range(N(8))]))]
        for name, res in ctl:
            c, ex = report(name, res, expect_wrong=True)
            passed = c.get('right', 0)
            if passed: print(f'    CONTROL: {passed} passed', flush=True); bad += passed
    print(f'check89: {"PASSED" if not bad else "FAILED %d" % bad}  ({time.time() - t0:.0f} s)')
    sys.exit(1 if bad else 0)
