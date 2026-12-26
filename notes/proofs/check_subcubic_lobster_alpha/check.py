#!/usr/bin/env python3
"""Reader B's check for notes/proofs/subcubic_lobster_alpha_26dec.md.  Standard library only, about 10 s.
  python3 check.py [table.txt direct.txt]
1. every stored labelling is tested from the definition;
2. the finite graph of section 5 is built and the words it does not serve are listed: the walk shows that the list is
   finite apart from one loop, and what the loop reads;
3. whole trees are built by the ring step and tested as labelled trees (edge lengths, one gap under every edge);
4. the five trees and (0P)^k 0, k = 1, are searched node by node.
File format, one labelling per line:  word a b f0 f1 ...   a = exit in (S: left cap), b = exit out (F: right cap);
f = the places, in the order: spine nodes, then what hangs on them from left to right (P: near node, far node; C: near
node, its two leaves), then the left cap, then the right cap."""
import sys, os, itertools, random
here = os.path.dirname(os.path.abspath(__file__))
tab, direct = sys.argv[1:3] if len(sys.argv) > 2 else (os.path.join(here, 'table.txt'), os.path.join(here, 'direct.txt'))

def edges(w, left, right):
    """edge list of a block; nodes 0..len(w)-1 are the spine"""
    E = [(i, i + 1) for i in range(len(w) - 1)]; n = len(w)
    for i, c in enumerate(w):
        for j, up in enumerate({'0': (), 'L': (i,), 'P': (i, n), 'C': (i, n, n)}[c]): E.append((up, n + j))
        n += {'0': 0, 'L': 1, 'P': 2, 'C': 3}[c]
    if left: E.append((0, n)); n += 1
    if right: E.append((len(w) - 1, n)); n += 1
    return n, E
def sides(n, E):
    nb = [[] for _ in range(n)]; s = [None] * n; s[0] = 0; todo = [0]
    for u, v in E: nb[u].append(v); nb[v].append(u)
    while todo:
        u = todo.pop()
        for v in nb[u]:
            if s[v] is None: s[v] = 1 - s[u]; todo.append(v)
    return s
def good_row(w, a, b, f):
    n, E = edges(w, a == 'S', b == 'F')
    if len(f) != n or len(E) != n - 1: return False
    s = sides(n, E); size = [s.count(0), s.count(1)]
    if sorted((s[v], f[v]) for v in range(n)) != [(c, x) for c in (0, 1) for x in range(size[c])]: return False
    if sorted(f[u] + f[v] for u, v in E) != list(range(n - 1)): return False
    t = len(w) - 1
    return (a == 'S' or f[0] == a) and (b == 'F' or f[t] == size[s[t]] - 1 - b)
def read(fn):
    out = {}
    for line in open(fn):
        x = line.split()
        if not x or x[0] == '#': continue
        a = 'S' if x[1] == 'S' else int(x[1]); b = 'F' if x[2] == 'F' else int(x[2])
        assert set(x[0]) <= set('0LPC') and (x[0], a, b) not in out
        out[x[0], a, b] = tuple(map(int, x[3:]))
    return out
rows, whole = read(tab), read(direct)
for k, f in itertools.chain(rows.items(), whole.items()): assert good_row(*k, f), k
assert all(a == 'S' and b == 'F' for _, a, b in whole)
print(f'1. {len(rows)} rows (longest word {max(len(k[0]) for k in rows)}, exits to {max(k[1] for k in rows if k[1] != "S")}) and {len(whole)} whole labellings: all right')

# ---- 2. the finite graph.  A state is the set of open pairs (a, u): exit a was reached and the letters u were read since.
nxt, pre = {}, set()
for (w, a, b) in rows:
    nxt.setdefault((a, w), []).append(b)
    for i in range(len(w)): pre.add((a, w[:i]))
def step(state, c):
    new, ok = set(), False
    for a, u in state:
        for b in nxt.get((a, u + c), ()):
            if b in ('F', 0): ok = True
            if (b, '') in pre: new.add((b, ''))
        if (a, u + c) in pre: new.add((a, u + c))
    return frozenset(new), ok
start = frozenset({('S', '')}); num = {start: 0}; todo = [start]; arrows = []
for s in todo:
    out = []
    for c in '0LPC':
        t, ok = step(s, c)
        if t not in num: num[t] = len(todo); todo.append(t)
        out.append((c, num[t], ok))
    arrows.append(out)
N = len(todo); back = [[] for _ in range(N)]
for s in range(N):
    for c, t, ok in arrows[s]: back[t].append(s)
live = {s for s in range(N) if any(not ok for _, _, ok in arrows[s])}; q = list(live)   # an unserved word can still come
while q:
    for s in back[q.pop()]:
        if s not in live: live.add(s); q.append(s)
seen = {0}; q = [0]
while q:
    for _, t, _ in arrows[q.pop()]:
        if t in live and t not in seen: seen.add(t); q.append(t)
live = seen                                   # reached from the start by live states only
# core: live states from which a loop can be reached and which can be reached from a loop
left = set(live); change = True
while change:
    change = False
    for s in list(left):
        if not any(t in left for _, t, _ in arrows[s]): left.discard(s); change = True
core = set(left); change = True
while change:
    change = False
    for s in list(core):
        if not any(p in core for p in back[s]): core.discard(s); change = True
print(f'2. {N} states, {len(live)} of them can still lead to an unserved word; on or between loops: {len(core)}')
for s in core: assert sum(t in live for _, t, _ in arrows[s]) == 1   # one way on: so core is one loop or several, none left again
finite, entry = [], []
def walk(s, w):
    if s in core: entry.append((s, w)); return
    for c, t, ok in arrows[s]:
        if not ok: finite.append(w + c)
        if t in live: walk(t, w + c)
sys.setrecursionlimit(10000); walk(0, '')
for s, w in entry:          # follow the loop once round
    seq, bad, s0 = '', [], s
    while True:
        for c, t, ok in arrows[s]:
            if not ok: bad.append(w + seq + c)
        (c, t), = [(c, t) for c, t, ok in arrows[s] if t in live]; seq += c; s = t
        if s == s0: break
    print(f'   loop entered after {w}, reads {seq} for ever; unserved on the first round: {bad}')
    assert len(seq) == 4 and len(bad) == 1
    w0 = bad[0]; k = w0.count('P'); assert w0 == '0P' * k + '0' and k % 2 == 1 and (w + seq * 3).startswith('0P' * (k + 1)) and set(seq) == {'0', 'P'}
    first = k
fam = [w for w in finite if w == '0P' * (len(w) // 2) + '0']; rest = [w for w in finite if w not in fam]
assert len(entry) == 1 and sorted(w.count('P') for w in fam) == list(range(1, first, 2))
labelled = {w for w, _, _ in whole} | {w[::-1] for w, _, _ in whole}
none = sorted((w for w in rest if w not in labelled), key=lambda w: (len(w), w))
print(f'   other unserved words: {len(rest)}, longest {max(map(len, rest))} letters; {len(rest) - len(none)} have a stored labelling; none stored: {none}')
FIVE = ['0PL', '0CL', 'LCL', '00CL', '0PCL']
assert set(none) == {x for w in FIVE for x in (w, w[::-1])} | {'0C0', 'LPL'}
print('   = the readings of the five trees')

# ---- 3. whole trees
def chain(w):
    """rows whose blocks spell w, or None"""
    n = len(w); come = [dict() for _ in range(n + 1)]; come[0]['S'] = None
    K = max(len(k[0]) for k in rows)
    for i in range(n):
        for a in list(come[i]):
            for j in range(i + 1, min(n, i + K) + 1):
                for b in nxt.get((a, w[i:j]), ()):
                    if b == 'F' and j < n: continue
                    come[j].setdefault(b, (i, a))
    b = 'F' if 'F' in come[n] else 0
    if b not in come[n]: return None
    out, j = [], n
    while j: i, a = come[j][b]; out.append((w[i:j], a, b)); j, b = i, a
    return out[::-1]
def build(ch):
    """labels 0..n-1 by the ring step: edge list, labels, number of labels below the gap"""
    E, lab, low, x = [], [], 0, None                      # x = the exit node
    for w, a, b in ch:
        f = rows[w, a, b] if (w, a, b) in rows else whole[w, a, b]
        n, e = edges(w, a == 'S', b == 'F'); s = sides(n, e); k = s.count(1); I = len(lab)
        if I:
            if lab[x] >= low: lab = [I - 1 - y for y in lab]; low = I - low      # turn by side, not by label
            assert lab[x] == a
            E.append((x, I))
        lab = [k + y for y in lab] + [k - 1 - f[v] if s[v] else k + I + f[v] for v in range(n)]
        E += [(u + I, v + I) for u, v in e]; low += k; x = I + len(w) - 1
        if b != 'F': assert (lab[x] if lab[x] < low else len(lab) - 1 - lab[x]) == b
    if b == 0:                                            # last cap on the new largest label
        if lab[x] >= low: lab = [len(lab) - 1 - y for y in lab]; low = len(lab) - low
        E.append((x, len(lab))); lab.append(len(lab))
    return E, lab, low
def code(n, E):
    """the tree up to shape: nested brackets from its centre"""
    nb = [set() for _ in range(n)]
    for u, v in E: nb[u].add(v); nb[v].add(u)
    d = [len(x) for x in nb]; rim = [v for v in range(n) if d[v] <= 1]; rest = set(range(n))
    while len(rest) > 2:
        new = []
        for v in rim:
            rest.discard(v)
            for u in nb[v] & rest:
                d[u] -= 1
                if d[u] == 1: new.append(u)
        rim = new
    def full(r):
        order, par = [r], {r: None}
        for v in order:
            for u in nb[v]:
                if u != par[v]: par[u] = v; order.append(u)
        c = {}
        for v in reversed(order): c[v] = '(' + ''.join(sorted(c.pop(u) for u in nb[v] if u != par[v])) + ')'
        return c[r]
    return max(map(full, rest))
def good_tree(w, E, lab, low):
    n, e = edges(w, True, True)
    return (len(lab) == n and sorted(lab) == list(range(n)) and sorted(abs(lab[u] - lab[v]) for u, v in E) == list(range(1, n))
            and all((lab[u] < low) != (lab[v] < low) for u, v in E) and code(n, E) == code(n, e))
def label(w):
    for x in (w, w[::-1]):
        ch = [(x, 'S', 'F')] if (x, 'S', 'F') in whole else chain(x)
        if ch: return good_tree(w, *build(ch))
    return None
def excluded(w): return w in none or (w == '0P' * (len(w) // 2) + '0' and len(w) // 2 % 2 == 1)
short = [''.join(x) for m in range(1, 7) for x in itertools.product('0LPC', repeat=m)]
random.seed(1); long = [''.join(random.choice(a) for _ in range(random.randint(8, 150))) for a in ('0LPC', '0LPC', '0P', '0C', '000L', 'LC') for _ in range(40)]
long += ['0' * m for m in (30, 31, 200)] + ['C' * 99, '0P' * 40, '0P' * 40 + '0', '0P' * 41 + '00', 'L' + '0P' * 41 + '0', '0P' * 20 + '0C' + '0P' * 21 + '0'] + rest
built = 0
for w in short + long:
    r = label(w); assert (r is None) == excluded(w) and r is not False, w; built += r is True
print(f'3. {built} whole trees built and tested, the largest with {max(edges(w, 1, 1)[0] for w in long)} nodes; not built: only the exceptions')

# ---- 4. node by node: every node in turn gets every free place of its side; a repeated or too large sum ends the branch
def search(w):
    n, E = edges(w, True, True); s = sides(n, E); size = [s.count(0), s.count(1)]
    order, up = [0], {0: None}; nb = [[] for _ in range(n)]; steps = 0
    for u, v in E: nb[u].append(v); nb[v].append(u)
    for v in order:
        for u in nb[v]:
            if u != up[v]: up[u] = v; order.append(u)
    f = {}; free = [set(range(size[0])), set(range(size[1]))]; sums = set()
    def rec(i):
        nonlocal steps
        steps += 1
        if i == n: return True
        v = order[i]
        for x in list(free[s[v]]):
            t = None if up[v] is None else x + f[up[v]]
            if t is not None and (t > n - 2 or t in sums): continue
            f[v] = x; free[s[v]].discard(x); sums.add(t)
            if rec(i + 1): return True
            free[s[v]].add(x); sums.discard(t)
        return False
    return rec(0), steps
for w in FIVE + ['0P0']:
    r, steps = search(w); assert r is False; print(f'4. {w}: no alpha-labelling, {steps} steps')
assert search('0P0P0')[0] and search('LCC')[0]
print('all checks passed')
