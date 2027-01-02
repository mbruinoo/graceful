#!/usr/bin/env python3
"""A complete second check of the parity rows of Lemma S (notes/zero_middle_case.md, section 2).

Built on referee A's enumeration (tools/meet/referee/theoremM_check/shapes.py), which shares no
code with src/glue/middle_zero/starts.py.  The parity is a second run over the starts found
without it:

  first run   parity ignored, W small (so the small neighbours of a bad node are taken of odd
              degree, with no neighbour in W).  Each shape K gets one start P, chosen from K alone.
  A tree of shape K is finished if a node of W is outside P (it is an ordinary site, its parity
  is free; or it is the spare, whose parity is free), or if all of W is in P with an even sum.
  second run  the rest: W is a known set of nodes of P, with an odd sum; EVERY OTHER NODE OF THE
              TREE HAS ODD DEGREE.  So a new question about a degree has two answers only, leaf
              or odd >= 3.  For each K and each such W look for another start.

usage: parity_second.py MODE [--part=i/n] [--hmax=3]      MODE = A, B2, B3 as in shapes.py
--hmax=3 is a control: with so few places allowed some shapes must be left without a start.
"""
import sys, os, itertools, time
mode = sys.argv[1]
part = (0, 1); HM = (3, 5, 7, 9)
for a in sys.argv:
    if a.startswith('--part='): part = tuple(int(t) for t in a[7:].split('/'))
    if a.startswith('--hmax='): HM = (int(a[7:]),)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../tools/meet/referee/theoremM_check/shapes.py')
text = open(src).read().split('\nfor a in sys.argv:')[0]
argv, sys.argv = sys.argv, ['shapes.py', mode, 'w', 'any']
G = {'__name__': 'shapes'}
exec(compile(text, 'shapes.py', 'exec'), G)
F, deg, bad, canon = G['F'], G['deg'], G['bad'], G['canon']
PHASE = [1]

def finished(K, st, h, optimistic, fnode):
    """as in shapes.py, but an unknown degree is never asked for the sake of the parity:
    in the first run the parity is ignored, in the second an unknown degree is odd."""
    if h == 0 or any(p >= h for p in st.paid): return None
    af = st.af
    if any(i not in st.left for i in range(af)): return None
    if h - af < 0 or st.right != set(range(h - af)): return None
    s = G['snapshot'](st)
    odd = False
    if PHASE[0] == 2:
        W = [k[1] for k, d in K.items() if isinstance(k, tuple) and k[0] == 'd' and d in ('E', '2')]
        if all(x in st.pos for x in W): odd = total(st.pos, W) % 2 == 1
    if odd and not G['SPARE_ASKED']: return None
    if G['SPARE_ASKED'] and not G['spare_ok'](K, st, optimistic, fnode, odd):
        G['restore'](st, s); return None
    r = (dict(st.pos), list(st.need), h, af, list(st.slots), st.centre, (st.start, h, list(st.moves)))
    G['restore'](st, s)
    return r

def total(pos, W):
    N = len(W) + 1
    return sum(pos[x][1] if pos[x][0] == 'L' else N - pos[x][1] for x in W)

_ok = G['spare_ok']
def spare_ok(K, st, optimistic, fnode, odd):
    if odd:      # only a spare in W helps, and in the second run W is known
        for x, (side, num) in st.pos.items():
            if side == 'R' and x != F and any(c not in st.pos and deg(K, c) in ('E', '2') for c, q in G['kids'](K, x)):
                return True
        return False
    return _ok(K, st, optimistic, fnode, False)
G['finished'], G['spare_ok'] = finished, spare_ok

CACHE = []
st1 = dict(shapes=0, done_even=0, hard=0); st2 = dict(shapes=0, dropped=0, notB2=0, maxq=0, maxh=0, maxnodes=0)
fails = []
T0 = time.time()

def solve(K, nq, leaf):
    """ask until a start fits (leaf(K, r) is called with it)"""
    G['prepare'](K)
    if not G['allowed'](K): return
    if G['not_b2'](K):
        if PHASE[0] == 2: st2['notB2'] += 1
        return
    if G['closed_small'](K):
        if PHASE[0] == 2: st2['dropped'] += 1
        return
    r = None
    if PHASE[0] == 2:
        for i, plan in enumerate(CACHE):
            r = G['replay'](K, plan)
            if r: CACHE.insert(0, CACHE.pop(i)); break
    opt = None
    if not r:
        for hm in HM:
            opt = G['search'](K, True, hm)
            if opt: break
        if opt and not opt[1]:
            r = opt
            if PHASE[0] == 2: CACHE.insert(0, r[6]); del CACHE[150:]
    if r: leaf(K, r, nq); return
    if not opt: fails.append((PHASE[0], K)); return
    kind, x = opt[1][0]
    if kind == 'f' and deg(K, x) is None and x != (): kind, x = 'd', canon(K, x)
    two = PHASE[0] == 2
    if kind == 'd':
        if x == F: ch = ('O',)
        elif any(i >= 10 for i in x[:-1]): ch = ('L', 'O')
        elif x and x[-1] >= 10: ch = ('O',)
        else: ch = ('L', 'O') if two else ('L', '2', 'O')
        if x == () and K.get('vf'): ch = ('O',)
        for d in ch:
            if x == () and d == 'L': continue
            if d == 'L' and (K.get('fpar') == x or K.get(('b', x)) is True): continue
            if d == '2' and K.get(('b', x)) is True: continue
            solve({**K, ('d', x): d}, nq + 1, leaf)
    elif kind == 'b':
        x = canon(K, x)
        solve({**K, ('b', x): False}, nq + 1, leaf)
        solve({**K, ('b', x): True, **({('d', x): 'O'} if deg(K, x) is None else {})}, nq + 1, leaf)
    else:
        solve({**K, ('nf', canon(K, x)): True}, nq + 1, leaf)
        solve({**K, 'fpar': x}, nq + 1, leaf)

hard = []
def leaf1(K, r, nq):
    st1['shapes'] += 1
    pos = r[0]
    even_out = [k[1] for k, d in K.items() if isinstance(k, tuple) and k[0] == 'd' and d == '2' and k[1] not in pos]
    if even_out: return                       # W reaches outside P: nothing to do
    must, may = [], []
    for x in pos:
        if G['reservoir'](x): continue        # of odd degree by choice
        d = deg(K, x)
        if d == '2': must.append((x, ('2',)))
        elif d == 'O' : may.append((x, (None, 'E')))
        elif d is None: may.append((x, (None, 'E') if x == F else (None, '2', 'E')))
    for c in itertools.product(*[o for _, o in must + may]):
        W = {x: d for (x, _), d in zip(must + may, c) if d}
        if total(pos, list(W)) % 2 == 0: st1['done_even'] += 1; continue
        st1['hard'] += 1
        hard.append({**K, **{('d', x): d for x, d in W.items()}})

def leaf2(K, r, nq):
    st2['shapes'] += 1
    st2['maxq'] = max(st2['maxq'], nq); st2['maxh'] = max(st2['maxh'], r[2]); st2['maxnodes'] = max(st2['maxnodes'], len(r[0]))

for vf in ((True, False) if mode != 'B3' else (False,)): solve({'vf': vf}, 0, leaf1)
print(mode, 'first run', st1, 'without a start', len(fails), '%.0fs' % (time.time() - T0), flush=True)
PHASE[0] = 2
mine = hard[part[0]::part[1]]
for i, K in enumerate(mine):
    solve(K, 0, leaf2)
    if i % 200 == 199: print('  ', i + 1, 'of', len(mine), st2, len(fails), '%.0fs' % (time.time() - T0), file=sys.stderr, flush=True)
print(mode, 'second run, part %d/%d: %d pairs (shape, W)' % (*part, len(mine)), st2, 'without a start', len(fails), '%.0fs' % (time.time() - T0))
for p, K in fails[:10]: print('  NO START', p, K)
