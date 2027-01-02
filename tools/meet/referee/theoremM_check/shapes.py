#!/usr/bin/env python3
"""Referee A's own enumeration of the shapes behind Lemma S (notes/zero_middle_case.md, section 2).
Written from the page's text only; src/glue/middle_zero/ was not open.

usage: shapes.py MODE W SPARE [-v]
  MODE  A   (routes A and B1: f anywhere, no spare asked)
        B2  (f an end hub, or v itself; a spare is asked for)
        B3  (f next to no node of the start, save a bad one; f is not v; a spare)
  W     w   (all but < 20 nodes of odd degree: parity is judged)
        n   (W ignored)
  SPARE any    an unplaced neighbour of a high node (of odd degree or leaf when W is judged)
        safe   only a neighbour known to be a leaf, or the second spare of a far centre
               (so the spare can not be a site, whatever E and the feeders are)

A start: v on left 0 or right 0, f on a left number af.  The places 0..h-1 are paid once
each, by edges between a left and a right node (tree edges near v, edges to f, one pair
far centre / spare) and by the slots of f (a free right number y pays af+y).  Left
0..af-1 are all used, right 0..h-af-1 are all used, no bad node on the right, the lengths
of edges with both ends on one side are different.  Questions are asked only when a
start would need the answer.
"""
import sys, itertools, time

MODE, WM, SPARE = sys.argv[1], sys.argv[2], sys.argv[3]
VERBOSE = '-v' in sys.argv
SAMESIDE = '-s' in sys.argv
WPAR = WM == 'w'
HMAX = 10

# knowledge: dict key -> value.  Node = tuple path from v (); f-child is the node ('F', parent).
# keys: ('d',node) in {'L','2','O','E'} (n-mode: 'L','2','O' where O means >=3)
#       ('b',node) in {True,False};   'fpar' = parent of f, or None = still unknown
#       ('nf',node) = True: f is not next to node;  'farf' = True: f is next to nothing known
F = 'F'

def parent(x):
    return x[:-1]

def reservoir(x):
    return x != F and any(i >= 10 for i in x)

def canon(K, x):
    """the spare supply of small neighbours of a bad node (index >= 10) are copies of one another."""
    if x == F or not x or max(x) < 10:
        return x
    return tuple(10 if i >= 10 else i for i in x)

def deg(K, x):
    if x == F:
        return K.get(('d', F))
    d = K.get(('d', canon(K, x)))
    if d is None and WPAR and x and x[-1] >= 10:
        return 'O'          # a small neighbour of a bad node: odd degree >= 3
    return d

def bad(K, x):
    """True / False / None"""
    if deg(K, x) in ('L', '2'):
        return False
    if x != F and x and x[-1] >= 10:
        return False        # degree <= D*
    return K.get(('b', canon(K, x)))

def kids(K, x):
    """tree children of x (not f): list of (node, needs); needs = question if existence unknown."""
    d = deg(K, x)
    root = x == ()
    has_f = K.get('fpar') == x
    if d is None:
        n, q = 3 if root else 2, ('d', canon(K, x))
    else:
        n = {'L': 0, '2': 1, 'O': 2, 'E': 3}[d] + (1 if root else 0)
        q = None
        if has_f:
            n -= 1
    out = [(x + (i,), q) for i in range(n)]
    if K.get(('b', canon(K, x))) is True:
        out += [(x + (i,), None) for i in (10, 11, 12)]
    return out

class S:
    pass

INFO = {}

def prepare(K):
    touched, even = set(), []
    for k, val in K.items():
        if isinstance(k, tuple) and k[0] == 'd':
            x = k[1]
            if x != F:
                for i in range(len(x) + 1):
                    touched.add(x[:i])
            if val in ('E', '2') and not reservoir(x):
                even.append(x)
    INFO['touched'], INFO['even'] = touched, even

def search(K, optimistic, hmax):
    """yield (start, needed questions)"""
    for side, af in itertools.product(('L', 'R'), (0, 1, 2, 3)):
        fpar = K.get('fpar')
        v_is_f = K.get('vf') is True
        if v_is_f and (side != 'L' or af != 0):
            continue
        st = S()
        st.hmax = hmax
        st.af = af
        st.pos = {}
        st.left = {af}
        st.right = set()
        st.paid = set()
        st.short = set()
        st.need = []
        st.centre = False
        st.slots = []
        st.moves = []
        st.start = (side, af)
        fnode = () if v_is_f else F
        st.pos[fnode] = ('L', af)
        if not v_is_f:
            if side == 'R' and bad(K, ()) is True:
                continue
            if not place(K, st, (), side, 0, None, optimistic, fnode):
                continue
        res = extend(K, st, 0, optimistic, hmax, fnode)
        if res is not None:
            return res
    return None

def snapshot(st):
    return (dict(st.pos), set(st.left), set(st.right), set(st.paid), set(st.short),
            list(st.need), st.centre, list(st.slots), list(st.moves))

def restore(st, s):
    st.pos, st.left, st.right, st.paid, st.short, st.need, st.centre, st.slots, st.moves = (
        dict(s[0]), set(s[1]), set(s[2]), set(s[3]), set(s[4]), list(s[5]), s[6], list(s[7]), list(s[8]))

def need(st, q, optimistic):
    if not optimistic:
        return False
    if q not in st.need:
        st.need.append(q)
    return True

def edge(st, a, b):
    sa, na = a
    sb, nb = b
    if sa != sb:
        p = na + nb
        if p in st.paid or p >= st.hmax:
            return False
        st.paid.add(p)
    else:
        l = abs(na - nb)
        if l in st.short:
            return False
        st.short.add(l)
    return True

def place(K, st, x, side, num, via, optimistic, fnode):
    used = st.left if side == 'L' else st.right
    if num in used or num > 9 or (side == 'R' and num >= st.hmax - st.af):
        return False
    if side == 'R':
        b = bad(K, x)
        if b is True:
            return False
        if b is None and not need(st, ('b', x), optimistic):
            return False
    # adjacency to f
    fadj = False
    if fnode == F and x != F:
        fpar = K.get('fpar')
        if fpar == x:
            fadj = True
        elif fpar is None and not K.get('farf'):
            if not K.get(('nf', canon(K, x))) and not (x and x[-1] >= 10):
                if not need(st, ('f', x), optimistic):
                    return False
    used.add(num)
    st.pos[x] = (side, num)
    if fadj and not edge(st, (side, num), st.pos[F]):
        return False
    if via is not None and not edge(st, (side, num), st.pos[via]):
        return False
    return True

def neighbours(K, st, x, fnode):
    """unplaced tree neighbours of a placed node x: (node, question)"""
    if x == F:
        p = K.get('fpar')
        return [] if p is None or p in st.pos else [(p, None)]
    out = []
    if len(x) > 0 and parent(x) not in st.pos:
        out.append((parent(x), None))
    seen_unasked = False
    for c, q in kids(K, x):
        if c in st.pos:
            continue
        # unexplored brothers are alike: try one only
        blank = (K.get(('d', c)) is None and K.get(('b', c)) is None and not K.get(('nf', c))
                 and K.get('fpar') != c and c not in INFO['touched'])
        if blank:
            if seen_unasked:
                continue
            seen_unasked = True
        out.append((c, q))
    return out

def extend(K, st, h, optimistic, hmax, fnode):
    while h in st.paid:
        h += 1
    res = finished(K, st, h, optimistic, fnode)
    if res is not None:
        return res
    if h >= hmax:
        return None
    s = snapshot(st)
    # a slot of f
    y = h - st.af
    if y >= 0 and y not in st.right and h < hmax:
        st.right.add(y)
        st.paid.add(h)
        st.slots.append(y)
        st.moves.append(('slot',))
        r = extend(K, st, h + 1, optimistic, hmax, fnode)
        if r is not None:
            return r
        restore(st, s)
    # an edge from a placed node
    for p, (side, num) in list(s[0].items()):
        other = 'R' if side == 'L' else 'L'
        m = h - num
        if m < 0:
            continue
        for x, q in neighbours(K, st, p, fnode):
            if x == F:
                continue
            if q is not None and not need(st, q, optimistic):
                continue
            if place(K, st, x, other, m, p, optimistic, fnode):
                st.moves.append(('edge', p, x, other, m))
                r = extend(K, st, h + 1, optimistic, hmax, fnode)
                if r is not None:
                    return r
            restore(st, s)
    # an edge with both ends on one side (pays no place)
    for p, (side, num) in list(s[0].items()):
        if not SAMESIDE:
            break
        for x, q in neighbours(K, st, p, fnode):
            if x == F or (q is not None and not need(st, q, optimistic)):
                continue
            for m in range(0, 5):
                if place(K, st, x, side, m, p, optimistic, fnode):
                    st.moves.append(('same', p, x, side, m))
                    r = extend(K, st, h, optimistic, hmax, fnode)
                    if r is not None:
                        return r
                restore(st, s)
    # far centre c* (right j) and one of its spares x* (left h-j)
    if SPARE_ASKED and not st.centre:
        for j in range(0, h + 1):
            if j in st.right or (h - j) in st.left or j >= hmax - st.af:
                continue
            st.right.add(j)
            st.left.add(h - j)
            st.paid.add(h)
            st.centre = (j, h - j)
            st.moves.append(('cen', j, h - j))
            r = extend(K, st, h + 1, optimistic, hmax, fnode)
            if r is not None:
                return r
            restore(st, s)
    return None

def finished(K, st, h, optimistic, fnode):
    if h == 0:
        return None
    af = st.af
    if any(p >= h for p in st.paid):
        return None
    if any(i not in st.left for i in range(af)):
        return None
    if h - af < 0 or any(i not in st.right for i in range(h - af)) or any(i >= h - af for i in st.right):
        return None
    s = snapshot(st)
    odd = False
    if WPAR:
        outside_even = any(x not in st.pos for x in INFO['even'])
        if not outside_even:
            ds = {x: deg(K, x) for x in st.pos}
            unknown = [x for x, d in ds.items() if d is None]
            if unknown:
                if not optimistic:
                    return None
                st.need.append(('d', unknown[0] if unknown[0] == F else canon(K, unknown[0])))
            else:
                W = [x for x, d in ds.items() if d in ('E', '2')]
                N = (len(W) + 1) % 2
                tot = sum(st.pos[x][1] if st.pos[x][0] == 'L' else N - st.pos[x][1] for x in W)
                odd = tot % 2 == 1
    if odd and not SPARE_ASKED:
        restore(st, s)
        return None
    if SPARE_ASKED:
        # an odd sum is put right only by a spare of even degree (step 6: parity of v1)
        if not spare_ok(K, st, optimistic, fnode, odd):
            restore(st, s)
            return None
    r = (dict(st.pos), list(st.need), h, af, list(st.slots), st.centre, (st.start, h, list(st.moves)))
    restore(st, s)
    return r

def spare_ok(K, st, optimistic, fnode, odd):
    if st.centre and st.centre[0] <= 9 and not odd:
        return True
    for x, (side, num) in st.pos.items():
        if side != 'R' or x == F:
            continue
        for c, q in kids(K, x):
            if c in st.pos:
                continue
            d = deg(K, c)
            if odd:
                if d in ('E', '2'):
                    return True
                if d is None:
                    if q is not None and not need(st, q, optimistic):
                        continue
                    if need(st, ('d', canon(K, c)), optimistic):
                        return True
                continue
            if SPARE == 'any':
                if q is not None and not need(st, q, optimistic):
                    continue
                return True
            if d == 'L':
                return True
            if d is None:
                if q is not None and not need(st, q, optimistic):
                    continue
                if need(st, ('d', canon(K, c)), optimistic):
                    return True
    return False

SPARE_ASKED = MODE in ('B2', 'B3')
DEGS = ('L', '2', 'O', 'E') if WPAR else ('L', '2', 'O')

def closed_small(K):
    """the whole tree is explored and ends in leaves: too few non-leaves."""
    stack = [()]
    fpar = K.get('fpar')
    if not (K.get('vf') or fpar is not None):
        pass
    seen_f = K.get('vf') is True
    while stack:
        x = stack.pop()
        d = deg(K, x)
        if d is None or K.get(('b', canon(K, x))) is True:
            return False
        if fpar == x:
            seen_f = True
        for c, q in kids(K, x):
            stack.append(c)
    if not seen_f:
        return True          # no room for f anywhere
    if K.get('vf'):
        return True          # every other node explored
    return MODE == 'B2'      # end hub: only leaves beyond f

def allowed(K):
    fpar = K.get('fpar')
    if fpar is not None:
        if deg(K, fpar) == 'L' and fpar != ():
            return False
        if MODE == 'B3' and K.get(('b', canon(K, fpar))) is False:
            return False
        if MODE == 'B3' and deg(K, fpar) in ('L', '2'):
            return False
    if K.get('vf') and deg(K, ()) in ('L', '2'):
        return False
    if K.get(('b', ())) is True and deg(K, ()) in ('L', '2'):
        return False
    return True

stats = {'shapes': 0, 'dropped': 0, 'fail': 0, 'notB2': 0, 'maxq': 0, 'maxh': 0, 'maxnonleaf': 0, 'centre': 0}
fails = []

def not_b2(K):
    """v = f with every listed neighbour a leaf or bad: B2 does not apply (Lemma F does)."""
    if MODE != 'B2' or not K.get('vf'):
        return False
    return all(deg(K, (i,)) == 'L' or bad(K, (i,)) is True for i in (0, 1, 2)) and len(kids(K, ())) >= 3

CACHE = []

def replay(K, plan):
    """does a start found before still stand, with nothing assumed?"""
    (side, af), hend, moves = plan
    v_is_f = K.get('vf') is True
    if v_is_f and (side != 'L' or af != 0):
        return None
    st = S()
    st.hmax = HMAX
    st.af, st.pos, st.left, st.right, st.paid, st.short = af, {}, {af}, set(), set(), set()
    st.need, st.centre, st.slots, st.moves, st.start = [], False, [], [], (side, af)
    fnode = () if v_is_f else F
    st.pos[fnode] = ('L', af)
    if not v_is_f:
        if side == 'R' and bad(K, ()) is True:
            return None
        if not place(K, st, (), side, 0, None, False, fnode):
            return None
    h = 0
    for mv in moves:
        while h in st.paid:
            h += 1
        if mv[0] == 'slot':
            y = h - af
            if y < 0 or y in st.right:
                return None
            st.right.add(y); st.paid.add(h); st.slots.append(y); h += 1
        elif mv[0] == 'cen':
            j, i = mv[1], mv[2]
            if j + i != h or j in st.right or i in st.left:
                return None
            st.right.add(j); st.left.add(i); st.paid.add(h); st.centre = (j, i); h += 1
        else:
            _, p, x, sd, m = mv
            if p not in st.pos or x in st.pos:
                return None
            if x != () and x[:-1] != p and p != F and p[:-1] != x:
                return None
            if x != F and p != F and len(x) > len(p):
                if not any(c == x and q is None for c, q in kids(K, p)):
                    return None
            other = st.pos[p][0]
            if mv[0] == 'edge':
                if other == sd or m + st.pos[p][1] != h:
                    return None
            elif other != sd:
                return None
            if not place(K, st, x, sd, m, p, False, fnode):
                return None
            if mv[0] == 'edge':
                h += 1
    while h in st.paid:
        h += 1
    if h != hend:
        return None
    return finished(K, st, h, False, fnode)

TICK = [0, time.time()]

PART = (0, 1)
DEPTH = 8
COUNT = [0]

def solve(K, nq):
    if nq == DEPTH and PART[1] > 1:
        COUNT[0] += 1
        if COUNT[0] % PART[1] != PART[0]:
            return
        CACHE.clear()
    prepare(K)
    TICK[0] += 1
    if time.time() - TICK[1] > 30:
        TICK[1] = time.time()
        print('  ..', TICK[0], stats, file=sys.stderr, flush=True)
    if not allowed(K):
        return
    if not_b2(K):
        stats['notB2'] += 1
        return
    if closed_small(K):
        stats['dropped'] += 1
        return
    r = None
    for i, plan in enumerate(CACHE if nq >= DEPTH else []):
        r = replay(K, plan)
        if r:
            CACHE.insert(0, CACHE.pop(i))
            break
    opt = None
    if not r:
        for hm in (3, 5, 7, 9):
            opt = search(K, True, hm)
            if opt:
                break
        if opt and not opt[1]:
            r = opt
            CACHE.insert(0, r[6])
            del CACHE[80:]
    if r:
        pos, _, h, af, slots, centre = r[:6]
        stats['shapes'] += 1
        stats['maxq'] = max(stats['maxq'], nq)
        stats['maxh'] = max(stats['maxh'], h)
        nl = sum(1 for x in pos if not (x == F or (K.get('vf') and x == ())) and deg(K, x) != 'L')
        stats['maxnonleaf'] = max(stats['maxnonleaf'], nl)
        stats['centre'] += bool(centre)
        if VERBOSE:
            print({k: v for k, v in K.items()}, '->', h, af, pos, 'slots', slots, 'c', centre)
        return
    if not opt or not opt[1]:
        stats['fail'] += 1
        if len(fails) < 12:
            fails.append(K)
        return
    q = opt[1][0]
    kind, x = q
    if kind == 'f' and deg(K, x) is None and x != ():
        kind, x = 'd', canon(K, x)
    if kind == 'd':
        choices = ('O', 'E') if x == F and WPAR else DEGS
        if x != F and WPAR and any(i >= 10 for i in x[:-1]):
            choices = ('L', 'O')          # no neighbour in W
        elif x != F and x and x[-1] >= 10:
            choices = ('2', 'O')
        if x == () and K.get('vf'):
            choices = ('O', 'E') if WPAR else ('O',)
        for d in choices:
            if x == () and d == 'L':
                continue
            if d == 'L' and (K.get('fpar') == x or K.get(('b', x)) is True):
                continue
            if d == '2' and K.get(('b', x)) is True:
                continue
            solve({**K, ('d', x): d}, nq + 1)
    elif kind == 'b':
        x = canon(K, x)
        for b in (False, True):
            if b and deg(K, x) is None:
                for d in DEGS:
                    if d in ('L', '2'):
                        continue
                    solve({**K, ('b', x): True, ('d', x): d}, nq + 1)
            else:
                solve({**K, ('b', x): b}, nq + 1)
    else:
        solve({**K, ('nf', canon(K, x)): True}, nq + 1)
        solve({**K, 'fpar': x}, nq + 1)

for a in sys.argv:
    if a.startswith('--part='):
        PART = tuple(int(t) for t in a[7:].split('/'))
# where is f
if MODE == 'A':
    solve({'vf': True}, 0)
    solve({'vf': False}, 0)
elif MODE == 'B2':
    solve({'vf': True}, 0)
    solve({'vf': False}, 0)
else:
    solve({'vf': False}, 0)
print(MODE, WM, SPARE, stats)
for K in fails:
    print('  NO START:', K)
