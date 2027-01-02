"""Does a tree fall through section 5 of theoremOP_B.md? Every rest with v next to p, no leaf at v or p (the pile is off),
up to K nodes. Case II, no odd node at distance 3 or more from p, N in the classes the first bullet does not do.
The row is read off the table (my own coding of section 5); then the row's SHAPE is laid on the tree by search and
everything left over must be: even branches in even number at each row node, or units (content nothing), and at v, p alike.
Repair R3 (choose c, and z, not even / no leaf if possible) can be switched off: option norepair."""
import sys, re
from collections import Counter
from functools import lru_cache
from rows46 import shape, rows
REP = 'norepair' not in sys.argv
K = int(sys.argv[1])
SH = {}
for r in rows(): SH[r[0]] = r[2].strip('`')
# trees as sorted tuples of children
@lru_cache(None)
def trees(n):
    return tuple(sorted({tuple(sorted(f)) for f in forests(n-1, n-1)}))
@lru_cache(None)
def forests(n, m):
    """multisets of trees, n nodes in all, each of at most m nodes"""
    if n == 0: return ((),)
    out = set()
    for a in range(1, min(n, m)+1):
        for t in trees(a):
            for f in forests(n-a, a): out.add(tuple(sorted((t,)+f)))
    return tuple(out)
@lru_cache(None)
def even(t): return len(t) % 2 == 0 and all(map(even, t))
@lru_cache(None)
def leg(t): return len(t) % 2 == 1 and all(map(even, t))
@lru_cache(None)
def depth_odd(t):
    """largest distance from the root of t to an odd node in t, -1 if none"""
    return max([0 if len(t) % 2 else -1]+[1+depth_odd(c) for c in t if depth_odd(c) >= 0])
def rule(kids):
    """(kind, core, units) by the rule of section 4"""
    ev, lg, un = [], [], []
    for b in kids:
        k = content(b)
        if k == '0': ev.append(b)
        elif k == '1': assert leg(b); lg.append(b)
        else: un.append((k, b))
    ev.sort(key=even, reverse=True)            # branches with a unit inside are kept to the end (R3)
    if not REP: ev.reverse()
    while len(ev) > 1: un.append(('ee', ev.pop(0), ev.pop(0)))
    if ev and lg: un.append(('el', ev.pop(), lg.pop()))
    while len(lg) > 2: un.append(('3', lg.pop(), lg.pop(), lg.pop()))
    return ('1' if ev else '0P2'[len(lg)]), ev+lg, un
@lru_cache(None)
def content(t):
    assert depth_odd(t) < 2
    return rule(t)[0]
def rowfor(core, kind, units, pb, two4):
    """the table; None = no unit besides the core"""
    inside = lambda t: next((u[0] for u in rule(t)[2] if u[0] in ('el', '3')), None)
    lab = {'1': {'P': 'R3', '2': 'R4', 'cel': 'R5', 'c3': 'R6', 'p1': 'R13', 'pP': 'R14', 'p2': 'R15', 'pel': 'R9', 'p3': 'R10'},
           'P': {'ee': 'R16', 'el': 'R17', '3': 'R18', 'P': 'R19', '2': 'R20', 'z': 'R25', 'p1': 'R30', 'pP': 'R31', 'p2': 'R32', 'pe': 'R33', 'pel': 'R34', 'p3': 'R35'},
           'P4': {'ee': 'R61', 'el': 'R62', '3': 'R63', 'P': 'R64', '2': 'R65', 'z': 'R70', 'p1': 'R75', 'pP': 'R76', 'p2': 'R77', 'pe': 'R78', 'pel': 'R79', 'p3': 'R80'},
           '2': {'ee': 'R38', 'el': 'R39', '3': 'R40', 'P': 'R41', '2': 'R42', 'c': 'R43', 'z': 'R48', 'p1': 'R53', 'pP': 'R54', 'p2': 'R55', 'pe': 'R56', 'pel': 'R57', 'p3': 'R58'}}[kind+'4'*two4]
    got = set()
    for u in units:
        if u[0] in lab: got.add(lab[u[0]])
    if kind == '1' and inside(core[0]): got.add(lab['c'+inside(core[0])])
    if kind in 'P2':
        for c in core:
            if any(z for z in c): got.add(lab['z'])
            if kind == '2' and len(c) > 1: got.add(lab['c'])
    for b in pb:
        k = content(b)
        if k != '0': got.add(lab['p'+k])
        elif inside(b): got.add(lab['p'+inside(b)])
        elif b and even(b) and kind != '1': got.add(lab['pe'])
    return got
def shapetree(s):
    par, order = shape(s); ch = {k: [] for k in ['p', 'v']+order}
    for k in ['v']+order: ch[par[k]].append(k)
    return ch
def lay(ch, n, kids):
    """can the shape below n be laid on the branches kids, the rest closing at n?"""
    def go(i, left):
        if i == len(ch[n]):
            if n == 'p': return True
            return rule(left)[0] == '0'
        for j, b in enumerate(left):
            if j and left[j-1] == b: continue
            if lay(ch, ch[n][i], list(b)) and go(i+1, left[:j]+left[j+1:]): return True
        return False
    return go(0, kids)
def main():
    st, bad = Counter(), 0
    for n in range(2, K+1):                     # nodes: p, v, and the rest
        for a in range(1, n):
            for v in trees(a):
                if any(len(b) == 0 for b in v): continue
                if any(depth_odd(b) >= 2 for b in v): continue
                for pb in forests(n-1-a, n-1-a):
                    if () in pb or any(depth_odd(b) >= 2 for b in pb): continue
                    kind, core, units = rule(v)
                    if kind == '0': st['content nothing'] += 1; continue
                    for two4 in ([False, True] if kind == 'P' else [False]):
                        got = rowfor(core, kind, units, pb, two4)
                        if got:
                            for r in got:
                                ch = shapetree(SH[r]); pk = [c for c in ch['p'] if c != 'v']
                                ch2 = dict(ch); ch2['p'] = pk
                                ok = lay(ch, 'v', list(v)) and lay(ch2, 'p', list(pb))
                                if not ok: bad += 1; print('ROW DOES NOT FIT', r, v, pb)
                                st[r] += 1
                            continue
                        ok = False
                        if kind == 'P': ok = len(v) == 1 and not any(v[0]) and not pb; st['two stars'] += ok
                        if kind == '2': ok = v == (((),), ((),)) and not pb; st['B3'] += ok
                        if kind == '1':
                            ok = all(map(even, v)) and all(map(even, pb)) and len(v) % 2 == 1
                            if ok and len(v) == 1 and not pb:
                                if any(v[0]): st['N odd case 2'] += 1
                                else: st['two stars'] += 1
                            elif ok: st['N odd case 1'] += 1
                        if not ok: bad += 1; print('FALLS THROUGH', kind, v, pb) if bad < 6 else None
    print('nodes up to', K, 'trouble:', bad); print(dict(st)); print(len([k for k in st if k[0] == 'R']), 'rows met')
main()
