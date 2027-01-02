#!/usr/bin/env python3
"""Every way a large tree can look near v  ->  a start with v on left 0 or right 0.

Left i is the number i, right j is N-j, an edge between them has place i+j.
A start puts v on left 0 or right 0, the first feeder f on left p (p = X), and a few
other nodes, such that
  * the places 0..h-1 are each paid once (by an edge between two placed nodes, or by a
    slot: a right number y that f fills with one of its own neighbours pays y+p);
  * left 0..p-1 and right 0..h-p-1 are all used, no right number beyond.
Options (one run each):
  parity : the nodes of even degree (set W) get numbers with an even sum, or one of them is
           not in the start (then it is a site whose parity is free);
  spare  : a node on the right has a neighbour that is still unplaced;
  far    : f is known to be next to no node on the right;
  endhub : f has only leaves besides its neighbour towards v.
Nothing is assumed about the tree: the program asks for the kind of one more node, only if
it finds no start, and follows every answer.

Kinds of a node (degree counts v's side too):
  leaf; d2 (degree 2); d3 (degree >= 3, odd if parity); d4 (even, >= 4; parity only);
  bad (many neighbours that are small and no leaves; must stay on the left);  f.
"""
import sys, itertools

MAXH = 7                      # largest place tried at first; 9 when the questions run out

class S:                      # partial knowledge of the tree
    def __init__(s):
        s.par, s.kind, s.even, s.ch, s.nof = [], [], [], [], []
        s.f = None; s.f_even = None
    def copy(s):
        t = S(); t.par = s.par[:]; t.kind = s.kind[:]; t.even = s.even[:]
        t.ch = [c[:] for c in s.ch]; t.nof = s.nof[:]; t.f = s.f; t.f_even = s.f_even
        return t
    def add(s, par, kind=None, even=None, nof=False):
        i = len(s.par); s.par.append(par); s.kind.append(kind); s.even.append(even)
        s.ch.append([]); s.nof.append(nof)
        if par is not None: s.ch[par].append(i)
        return i
    def nb(s, x):
        return s.ch[x] + ([s.par[x]] if s.par[x] is not None else [])

def give(s, x, kind, opt):
    """Set the kind of x and list the neighbours this guarantees."""
    even = None
    if opt['parity']:
        even = {'leaf': False, 'd2': True, 'd3': False, 'd4': True, 'bad0': False, 'bad1': True}[kind]
    k = 'bad' if kind.startswith('bad') else kind
    s.kind[x] = k; s.even[x] = even
    total = {'leaf': 1, 'd2': 2, 'd3': 3, 'd4': 4, 'bad': 0}[k]
    if k == 'bad':
        for _ in range(4):                     # small neighbours, away from f and from W
            c = s.add(x, 'small', False if opt['parity'] else None, True)
            for _ in range(2 if opt['parity'] else 1):
                s.add(c, 'any', False if opt['parity'] else None, True)
    else:
        for _ in range(total - (0 if s.par[x] is None else 1)):
            s.add(x)

def kinds(opt):
    return ['leaf', 'd2', 'd3', 'd4', 'bad0', 'bad1'] if opt['parity'] else ['leaf', 'd2', 'd3', 'bad0']

def high_ok(s, x):            # may x stand on the right?
    return s.kind[x] in ('leaf', 'd2', 'd3', 'd4', 'small')

def f_known(s, x, opt):       # do we know whether f is a neighbour of x?
    return opt['far'] or s.f is not None or s.nof[x] or s.kind[x] == 'leaf'

def parity_ok(s, pos, opt, N_of=None):
    if not opt['parity']: return True
    used = dict(pos)
    unk = [x for x in used if x != 'f' and x != s.f and s.even[x] is None]
    kn = [x for x in range(len(s.par)) if s.even[x]]
    if any(x not in used for x in kn if x != s.f): return True
    if s.f is None: used['f'] = pos['f']
    for fl in itertools.product([0, 1], repeat=len(unk)):
        W = [x for x in kn if x != s.f] + [x for x, b in zip(unk, fl) if b]
        if s.f_even: W = W + [s.f if s.f is not None else 'f']
        N = len(W) + 1
        t = 0
        for x in W:
            side, a = pos[x]
            t += a if side == 'L' else N - a
        if t % 2: return False
    return True

def search(s, opt, maxh=MAXH):
    """Look for a start; return (pos, p, h, slots) or None."""
    F = s.f if s.f is not None else 'f'
    res = []
    def nbr(x): return s.nb(x) if x != 'f' else []
    def go(h, p, pos, L, R, paid, slots):
        # all places below h are paid
        if h >= 1:
            y0 = h - p
            if y0 >= 1 and F in pos and all(i in L for i in range(p)) and \
               all(j in R for j in range(y0)) and max(R) < y0 and max(paid) < h:
                if 0 in pos and pos[0][1] == 0 and final(pos, R, slots):
                    res.append((dict(pos), p, h, list(slots))); return True
        if h > maxh: return False
        if h in paid: return go(h + 1, p, pos, L, R, paid, slots)
        # a slot of f
        y = h - p
        if F in pos and y >= 0 and y not in R:
            R[y] = 'slot'; paid.add(h); slots.append(y)
            if go(h + 1, p, pos, L, R, paid, slots): return True
            slots.pop(); paid.discard(h); del R[y]
        for i in range(h + 1):
            j = h - i
            a, b = L.get(i), R.get(j)
            if b == 'slot' or (a is not None and b is not None): continue
            cands = []
            if a is not None: cands = [(None, x) for x in nbr(a) if x not in pos]
            elif b is not None: cands = [(x, None) for x in nbr(b) if x not in pos]
            elif not pos or h == 0:
                cands = [(0, x) for x in nbr(0)] + [(x, 0) for x in nbr(0)]
            for u, w in cands:
                new = []
                ok = True
                if u is not None:
                    if u == s.f: ok = False            # f is placed beforehand
                    new.append((u, 'L', i))
                if w is not None:
                    if w == s.f or not high_ok(s, w) or not f_known(s, w, opt): ok = False
                    new.append((w, 'R', j))
                if not ok: continue
                P2 = dict(pos); L2 = dict(L); R2 = dict(R); pd = set(paid)
                good = True
                for x, sd, k in new:
                    P2[x] = (sd, k); (L2 if sd == 'L' else R2)[k] = x
                # edges between placed nodes that now appear
                for x, sd, k in new:
                    for z in nbr(x):
                        if z in P2 and (z, x) not in [(q[0], x) for q in new if q[0] > x]:
                            s2, k2 = P2[z]
                            if s2 != sd:
                                if k + k2 in pd: good = False
                                pd.add(k + k2)
                            elif sd == 'R': good = False
                if not good: continue
                if not (h in pd): continue
                if go(h + 1, p, P2, L2, R2, pd, slots): return True
        return False
    def final(pos, R, slots):
        # lengths between two nodes on the left must differ
        ls = []
        for x in pos:
            if x == 'f': continue
            for z in nbr(x):
                if z in pos and z > x and pos[x][0] == pos[z][0] == 'L':
                    ls.append(abs(pos[x][1] - pos[z][1]))
        if len(set(ls)) < len(ls): return False
        if s.f is None:                       # f may still be next to a node on the left
            p = pos['f'][1]
            for x in pos:
                if x != 'f' and pos[x][0] == 'L' and abs(pos[x][1] - p) in ls and \
                   not s.nof[x] and s.kind[x] != 'leaf' and (not opt['far'] or s.kind[x] == 'bad'):
                    return False
        if opt['spare']:
            if not any(pos[x][0] == 'R' and any(z not in pos for z in s.nb(x)) for x in pos if x != 'f'):
                return False
        return parity_ok(s, pos, opt)
    if s.f == 0:
        if opt['endhub'] and s.kind[1] in ('bad', 'leaf'): return None
        pos = {0: ('L', 0)}
        if go(0, 0, pos, {0: 0}, {}, set(), []): return res[0]
        return None
    for p in range(0, 6):
        pos = {F: ('L', p)}
        if go(0, p, pos, {p: F}, {}, set(), []): return res[0]
    return None

# go() above starts with h = 0: the pair (left 0, right 0) must be v and a neighbour.
# If f sits on left 0 the partner on right 0 is v, or (v = f) any neighbour.

def branch(s, opt):
    """All answers to the next question."""
    # question 1: nearest node of unknown kind; question 2: is f next to x?
    def depth(x):
        d = 0
        while s.par[x] is not None: x = s.par[x]; d += 1
        return d
    # the kind of x is asked only when it is settled that x is not f
    xs = [(depth(x), 0, x) for x in range(len(s.par)) if s.kind[x] is None and
          (opt['far'] or s.f is not None or s.par[x] is None or s.nof[s.par[x]])]
    if s.f is None and not opt['far']:
        xs += [(depth(x) + 0.5, 1, x) for x in range(len(s.par))
               if s.kind[x] in ('d2', 'd3', 'd4') and not s.nof[x]]
    xs.sort()
    best = None
    for _, q, x in xs[:5]:                     # the question whose answers settle most
        b = answers(s, opt, q, x)
        r = [cached(t, opt) for _, t in b]
        bad = sum(1 for (_, t), a in zip(b, r) if a is None and not dead(t, opt))
        if best is None or bad < best[0]: best = (bad, b)
        if bad == 0: break
    return best and best[1]

CACHE = {}
def with_centre(s, opt):
    """One start with a far-away small node c* on the right, without an edge in its slot, and
    a neighbour x* of it (route B only): v = R0, u = L0, f = L1 next to v, c* = R1, s = R2, x* = L2."""
    if not (opt['spare'] and s.f is not None and s.f in s.nb(0) and high_ok(s, 0)): return None
    for u in s.nb(0):
        if u == s.f: continue
        for x in s.ch[u]:
            if high_ok(s, x):
                pos = {0: ('R', 0), u: ('L', 0), s.f: ('L', 1), x: ('R', 2)}
                if parity_ok(s, pos, opt):
                    pos['c*'] = ('R', 1); pos['x*'] = ('L', 2)
                    return pos, 1, 4, []
    return None

def cached(s, opt):
    key = repr((s.par, s.kind, s.even, s.nof, s.f, s.f_even, sorted(opt.items())))
    if key not in CACHE: CACHE[key] = search(s, opt) or with_centre(s, opt)
    return CACHE[key]

def answers(s, opt, q, x):
    out = []
    if q == 1:
        t = s.copy(); t.nof[x] = True; out.append(('f not next to %d' % x, t))
        un = [c for c in s.ch[x] if s.kind[c] is None]
        kn = [c for c in s.ch[x] if s.kind[c] is not None]
        # f is one of the neighbours: if not listed yet, it replaces nothing but is added
        t = s.copy()
        if un: c = un[0]
        elif s.kind[x] == 'd2': return out
        else: c = t.add(x)
        t.kind[c] = 'f'; t.even[c] = t.f_even; t.f = c
        out.append(('f = %d, next to %d' % (c, x), t))
        return out
    sib = s.ch[s.par[x]] if s.par[x] is not None else []
    only_leaf = any(s.kind[c] == 'leaf' for c in sib)     # listed in order: no leaf before a non-leaf
    for k in kinds(opt):
        if only_leaf and k != 'leaf': continue
        if opt['endhub'] and s.f == 0 and x == 1 and k in ('leaf', 'bad0', 'bad1'): continue
        t = s.copy(); give(t, x, k, opt); out.append(('%d is %s' % (x, k), t))
    return out

def dead(s, opt):
    """Only finitely many shapes of nodes and nothing open: then the tree is not a large tree
    with many non-leaves (every listed or unlisted branch ends in leaves)."""
    for x in range(len(s.par)):
        k = s.kind[x]
        if k is None or k == 'bad': return False
        if s.f is None and not opt['far'] and k in ('d2', 'd3', 'd4') and not s.nof[x]: return False
        if k == 'f' and not opt['endhub']: return False
        if k in ('d3', 'd4') and s.ch[x] and not any(s.kind[c] == 'leaf' for c in s.ch[x]): return False
    return True

def run(opt, show=False):
    leaves = []; to_far = [0]; worst = [0]; fails = []
    def rec(s, hist, d):
        worst[0] = max(worst[0], d)
        r = cached(s, opt)
        if r: leaves.append((hist, s, r)); return
        if opt['endhub'] and 'bad' in s.kind: to_far[0] += 1; return   # then B1 or B3 applies
        if dead(s, opt): return
        b = branch(s, opt)
        if d >= 13 or b is None:
            r = search(s, opt, 9)
            if r: leaves.append((hist, s, r))
            else: fails.append((hist, s))
            return
        for q, t in b: rec(t, hist + [q], d + 1)
    for fe in ([False, True] if opt['parity'] else [None]):
        for k in kinds(opt):
            if k == 'leaf': continue
            s = S(); s.f_even = fe; s.add(None); give(s, 0, k, opt)
            rec(s, ['f even=%s' % fe, 'v is ' + k], 0)
        if not opt['far']:                    # v = f
            for k in (['d3', 'd4'] if opt['parity'] else ['d3']):
                if opt['parity'] and (k == 'd4') != fe: continue
                s = S(); s.f_even = fe; s.add(None); give(s, 0, k, opt); s.f = 0
                rec(s, ['f even=%s' % fe, 'v is f'], 0)
    return leaves, fails, worst[0], to_far[0]

def describe(r):
    pos, p, h, slots = r
    inv = {}
    for x, (sd, k) in pos.items(): inv.setdefault(sd, []).append((k, str(x)))
    return 'L:' + ' '.join('%d=%s' % a for a in sorted(inv.get('L', []))) + \
        ' | R:' + ' '.join('%d=%s' % a for a in sorted(inv.get('R', []))) + \
        ' | f=L%d, slots so far %s, next slot %d pays %d' % (p, slots, h - p, h)

RUNS = [('A / B1, parity', dict(parity=True, spare=False, far=False, endhub=False)),
        ('A / B1, no parity', dict(parity=False, spare=False, far=False, endhub=False)),
        ('B2, parity', dict(parity=True, spare=True, far=False, endhub=True)),
        ('B2, no parity', dict(parity=False, spare=True, far=False, endhub=True)),
        ('B3, parity', dict(parity=True, spare=True, far=True, endhub=False)),
        ('B3, no parity', dict(parity=False, spare=True, far=True, endhub=False))]

if __name__ == '__main__':
    show = '-v' in sys.argv
    for name, opt in RUNS:
        lv, fl, w, tf = run(opt)
        print('%-20s shapes with a start: %4d   handed to B1/B3: %d   without: %d   questions at most %d' % (name, len(lv), tf, len(fl), w), flush=True)
        for h, s in fl[:12]: print('   NO START:', '; '.join(h))
        if show:
            for h, s, r in lv: print('   ', '; '.join(h), '->', describe(r))
