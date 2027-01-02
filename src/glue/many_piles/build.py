#!/usr/bin/env python3
"""Theorem P of notes/zero_many_piles.md, carried out. A random tree is made FIRST (any branches at any node), then labelled by the
recipe of the page, then tested from its edge list alone.   usage: build.py [trees] [seed] [longest way from v to q, default 3]"""
import random, sys
rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 11)
# ---- random trees
E = []; kids = {}
def new(par=None):
    x = len(kids); kids[x] = []
    if par is not None: E.append((par, x))
    return x
def branch(par, depth):
    x = new(par); kids[par].append(x)
    for _ in range(rnd.choice((0, 1, 1, 2, 3)) if depth else 0): branch(x, depth-1)
# ---- the hanging branches: plan(x) = groups of children solved with a free parameter, rest = [] | [a] | [(c,l)] | [(c,l),(c',l')]
groups = {}; rest = {}; eaten = set()
def plan(x, ks=None, store=None):
    ks = kids[x] if ks is None else ks; store = x if store is None else store
    for k in ks:
        if k not in groups: plan(k)
    one = [k for k in ks if len(rest[k]) != 1 or isinstance(rest[k][0], tuple)]
    two = [(k, rest[k][0]) for k in ks if (k not in one)]
    G = []
    if len(one) % 2 and two: G.append(('12', two.pop(), one.pop()))
    while len(two) >= 3: G.append(('222', two.pop(), two.pop(), two.pop()))
    while len(one) >= 2: G.append(('11', one.pop(), one.pop()))
    R = one+two; out = []
    for r in R:
        if isinstance(r, tuple):
            assert not rest[r[1]]; out.append(r)                                      # by the definition of the second kind
        elif not rest[r]: out.append(r)
        else: G.append(('1+%d' % len(rest[r]), r, *rest[r])); eaten.add(r)
    groups[store] = G; rest[store] = out
# forms: list of (node selector, function of residue g and parameters x, y); every row was found by gadgets.py and is checked there
FORM = {'11': lambda g, x, y: [x, g-x], '12': lambda g, x, y: [2*x, x, g-2*x], '222': lambda g, x, y: [2*x, x, y, y-2*x, g-y, g-2*x],
        '1+1': lambda g, x, y: [x, g-x, g-2*x], '1+2': lambda g, x, y: [2*x, x, 2*x-g, x-g, -x-g]}
class Clash(Exception): pass
used = {}                                                                        # how often each way of solving occurs
def flat(t): return [z for a in t for z in (a if isinstance(a, tuple) else (a,))]
def label(w, zi, arm, a, b):
    """w: way v..q, arm: inner nodes and p, a leaves at p, b at q. Returns the numbers (q = 0) or raises Clash (then another P is tried)."""
    global local; local = {}; eaten.clear(); groups.clear(); rest.clear()
    m = len(w)-1; d = len(arm); q = w[-1]; p = arm[-1]; z = w[zi]; v = w[0]; s = arm[:-1]; onq = zi == m
    case = 'A' if not onq and d == 1 else 'H' if not onq else '1' if d == 1 else '3' if d >= 3 else '2' if kids[s[0]] else 'bare'
    # two nodes that carry y (or one of them P+y): their branches are treated as if they hung at one node 'C'
    if case == '2': e = kids[s[0]][0]; member = {s[0], e}; plan(e, kids[e]+kids[s[0]][1:], 'C')
    elif case == '3': member = {s[0], s[1]}; plan(s[1], kids[s[0]]+kids[s[1]], 'C')
    elif case == 'A':
        e = next(c for c in kids[z] if (len(kids[z])-1+len(kids[c])) % 2 == 0); member = {z, e}
        plan(e, kids[e]+[c for c in kids[z] if c != e], 'C')
    elif case == 'bare': f = kids[v][0]; member = {v, f}; plan(f, kids[f]+kids[v][1:], 'C')
    else: member = set()
    for x in w[:-1]+s:
        if x not in member: plan(x)
    # the ends
    lo = []; hi = []; num = {}
    for i, x in enumerate(w):
        low = (m-i) % 2 == 0; (lo if low else hi).append(x)
        if x != q and x not in member and len(rest[x]) == 1 and not isinstance(rest[x][0], tuple): (hi if low else lo).append(rest[x].pop())
    for i, x in enumerate(reversed(lo)): num[x] = -i
    M = len(kids)+a+b-len(lo)-len(hi); C = 300*len(kids)+300
    for j, x in enumerate(reversed(hi)): num[x] = M+1+j
    P = M-rnd.randrange(C//2, C); P -= P % 2
    if P % 3 == 0 or P % 5 == 0: raise Clash
    i3 = pow(3, -1, P); i5 = pow(5, -1, P); num[p] = P
    un = set(num.values()); ul = set(); adj = {x: [] for x in kids}; disp = []
    for x, y in E: adj[x].append(y); adj[y].append(x)
    for x, y in E:
        if x in num and y in num: ul.add(abs(num[x]-num[y]))
    assert len(ul) == len(num)-(2 if not (onq and d == 1) and not (not onq and d == 1) else 1)
    def put(ns, rs, top=()):
        """numbers rs (residues mod P) for the nodes ns; a length P+t is paid back by a leaf of p with number P+t, unless its number is used"""
        loc = {}; L = []; D = []; done = set()
        for x, r in zip(ns, rs):
            r = r if x in top else r % P
            if r in un or r in loc.values() or r in (0, P//2): return False
            loc[x] = r
        for x in ns:
            for y in adj[x]:
                if (y in num or y in loc) and frozenset((x, y)) not in done:
                    done.add(frozenset((x, y))); l = abs(loc[x]-(loc[y] if y in loc else num[y])); L.append(l)
                    if l > P and l not in [loc[t] for t in top]:
                        if l > M or l in un or l in loc.values(): return False
                        D.append(l); L.append(l-P)
        if len(set(L)) < len(L) or ul & set(L) or P//2 in L or len(set(D)) < len(D): return False
        un.update(loc.values()); un.update(D); ul.update(L); num.update(loc); disp.extend(D); return True
    def must(ns, rs, top=()):
        if not put(ns, rs, top): raise Clash
    def leftover(R, g):
        R = [r for r in R if (r[0] if isinstance(r, tuple) else r) not in num]
        if not R: return
        local['left %d' % sum(len(r) if isinstance(r, tuple) else 1 for r in R)] = 1
        if len(R) == 2: must(flat(R), [3*g*i5, 2*g*i5, g*i5, 4*g*i5])
        elif isinstance(R[0], tuple): must(list(R[0]), [g*i3, 2*g*i3])
        elif g % 2: raise Clash
        else: must([R[0]], [g//2])
    # the start
    first = []; cur = None; k = 0
    if case == '2':
        c = 2*rnd.randrange(C//16, C//4); must([s[0], e], [P+c, c], (s[0],)); leftover(rest['C'], c); first = [('C', c)]
    elif case == '3':
        cur = 2*rnd.randrange(C//16, C//4); must([s[0], s[1]], [P+cur, cur], (s[0],)); leftover(rest['C'], cur); first = [('C', cur)]; k = 2
    elif case == 'bare':
        g = num[v]-P if num[v] > P else num[v]; R = rest['C']; first = [('C', g)]
        if len(R) == 1 and not isinstance(R[0], tuple): must([f, R[0], s[0]], [g, 2*g, -2*g])
        else: must([f, s[0]], [g, -g]); leftover(R, g)
    elif case == 'A': g = num[z]-P; must([e], [g]); leftover(rest['C'], g); first = [('C', g)]
    elif case == 'H':
        cur = num[z]-P; k = 1; member = {s[0]}
        plan('H', kids[s[0]]+[r[0] for r in rest[z]], 'H'); rest[z] = []
        must([s[0]], [cur]); leftover(rest['H'], cur); first = [('H', cur)]           # a single branch left over and y odd: Clash (excluded)
    for x in s[k:] if cur is not None else []:                                        # the rest of the arm
        R = rest[x]
        if not R: must([x], [2*cur])
        else:
            c0 = list(R[0]) if isinstance(R[0], tuple) else [R[0]]
            for _ in range(500):
                t = 2*rnd.randrange(P//2) + cur % 2
                if put([x]+c0, [t, t-cur]+([((t-cur) % P)//2] if len(c0) == 2 else [])): break
            else: raise Clash
        cur = num[x]
    # everything else
    for x in num:
        if x not in (p, q) and x not in member and x in groups: first.append((x, num[x]))
    for x, g in first: leftover(rest[x], g)
    todo = list(first); seen = {x for x, g in first} | member | {p, q}
    for h in (p, q):
        for x in kids[h]:
            plan(x)
            for _ in range(500):
                if put([x], [2*rnd.randrange(1, P//2)]): break
            else: raise Clash
    while todo or len(num) < len(kids):
        for x in list(num):
            if x not in seen: seen.add(x); todo.append((x, num[x]))
        if not todo: raise AssertionError('a node was forgotten')
        x, g = todo.pop()
        leftover(rest[x], g)
        for G in groups[x]:
            for _ in range(500):
                if put(flat(G[1:]), FORM[G[0]](g, rnd.randrange(1, P), rnd.randrange(1, P))): break
            else: raise Clash
            local[G[0]] = local.get(G[0], 0)+1
    # the piles
    na, nb = a-len(disp), b; leaves = []
    for x in range(P+1, M+1):
        if x not in un: assert x not in ul; leaves.append((q, x)); nb -= 1
    free = []
    for t in range(1, P//2):
        ns = [x for x in (t, P-t) if x not in un]; ls = [x for x in (t, P-t) if x not in ul]; assert len(ns) == len(ls)
        if len(ns) == 1:
            h = q if ns == ls else p; leaves.append((h, ns[0])); na -= h == p; nb -= h == q
        elif ns: free.append(ns)
    assert na >= 1 and nb >= 1, 'piles too small'
    h = p if na % 2 else q; leaves.append((h, P//2)); na -= h == p; nb -= h == q
    for f2 in free:
        h = p if na else q; leaves += [(h, x) for x in f2]; na -= 2*(h == p); nb -= 2*(h == q)
    assert na == nb == 0
    return num, leaves+[(p, x) for x in disp]
def test(w, p, a, b, num, leaves):
    q, v = w[-1], w[0]; F = list(E); f = dict(num); n = len(kids)
    for h, x in leaves: F.append((h, n)); f[n] = x; n += 1
    N = len(F); lo = min(f.values()); f = {x: t-lo for x, t in f.items()}
    if f[v]: f = {x: N-t for x, t in f.items()}
    assert f[v] == 0 and sorted(f.values()) == list(range(N+1)) and sorted(abs(f[x]-f[y]) for x, y in F) == list(range(1, N+1))
    assert sum(h == p for h, x in leaves) == a and sum(h == q for h, x in leaves) == b and len(leaves) == a+b
    return N
if __name__ == '__main__':
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 300; MW = int(sys.argv[3]) if len(sys.argv) > 3 else 3; fail = 0; done = {}; tries = []; Ns = []; sz = []
    while sum(done.values()) < runs:
        E.clear(); kids.clear()
        m = rnd.randint(1 if MW == 3 else 4, MW); part = rnd.choice((1, 1, 2, 3)); zi = m
        if part > 1: zi = rnd.choice([i for i in range(m) if (m-i) % 2])
        d = rnd.randint(1, 7) if part == 1 else rnd.randint(3, 7) if part == 2 else 1
        w = [new()]
        for i in range(m): w.append(new(w[-1]))
        arm = []; x = w[zi]
        for i in range(d): x = new(x); arm.append(x)
        for x in w+arm:
            for _ in range(rnd.choice((0, 0, 1, 2, 3, 4))): branch(x, rnd.choice((0, 1, 2, 4)))
        if not kids[w[0]] and not (part > 1 and zi == 0): branch(w[0], 2)            # v is no leaf
        if part == 2 and len(kids[arm[0]]) % 2: branch(arm[0], rnd.choice((0, 1, 2)))
        if part == 1 and d == 2 and kids[arm[0]] and rnd.random() < .5: continue      # more bare middles
        if part == 3 and not any((len(kids[w[zi]])-1+len(kids[c])) % 2 == 0 for c in kids[w[zi]]): continue
        if len(kids) > 90: continue
        lo_, big = 1500*len(kids), 4000*len(kids)
        a, b = rnd.choice(((rnd.randint(lo_, big), rnd.randint(lo_, big)), (lo_+rnd.randint(0, 9), big+rnd.randint(0, 9)), (big+rnd.randint(0, 9), lo_+rnd.randint(0, 9))))
        for t in range(1, 2001 if MW == 3 else 61):
            try: num, leaves = label(w, zi, arm, a, b); break
            except Clash: pass
        else:
            if MW > 3: fail += 1; runs -= 1; continue
            print('NOT LABELLED', m, zi, d, E, a, b); sys.exit(1)
        for k in local: used[k] = used.get(k, 0)+local[k]
        Ns.append(test(w, arm[-1], a, b, num, leaves)); tries.append(t); sz.append(len(kids))
        k = ('q between v and p' if part == 1 else 'way leaves before q' if part == 2 else 'p next to the way', 'v at %d from q' % m, 'p at %s' % (d if d < 4 else '4 to 7')); done[k] = done.get(k, 0)+1
    print('trees given first and labelled with v on 0:', sum(done.values()), '; nodes outside the two piles', min(sz), 'to', max(sz), '; N', min(Ns), 'to', max(Ns), '; most values of P tried:', max(tries), *(('; given up after 60 values of P:', fail) if MW > 3 else ()))
    for k in sorted(done): print('   ', *k, ':', done[k])
    print('    solutions used:', ', '.join('%s: %d' % t for t in sorted(used.items())))
