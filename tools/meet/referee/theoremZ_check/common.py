"""Referee A's own reading of notes/zero_anywhere.md. Nothing here is taken from src/glue/zero_large/.
A node is ('p',...) implicit; a rooted subtree is a sorted tuple of child subtrees. A tree is (V, P):
V = subtree at v, P = sorted tuple of the NON-LEAF subtrees at p (leaves of p belong to the pile)."""
import re, os, itertools
from functools import lru_cache
NOTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../notes/zero_anywhere.md')
L = ()                      # leaf
LEG = (L,)                  # child with one child, a leaf
T1 = (((),),)               # tail 1: x - a - b
T2 = tuple(sorted((LEG, LEG)))  # tail 2: x with two legs
def S(ch): return tuple(sorted(ch))
def size(t): return 1 + sum(map(size, t))
def nnodes(T): return size(T[0]) + sum(size(s) for s in T[1])   # nodes off the pile, p not counted
UNITS = {'two leaves': (L, L), 'leaf+leg': (L, LEG), '3 legs': (LEG, LEG, LEG),
         'tail 1': (T1,), 'tail 2': (T2,)}
PUNITS = {'leg': LEG, 'tail 1': T1, 'tail 2': T2}

def minus(t, what):
    l = list(t)
    for w in what:
        if w not in l: return None
        l.remove(w)
    return tuple(l)

@lru_cache(maxsize=None)
def removals_in(t):
    """all (newsubtree, unit name) from removing one unit at t or below"""
    out = set()
    for name, what in UNITS.items():
        r = minus(t, what)
        if r is not None: out.add((r, name))
    for i, c in enumerate(t):
        for (c2, name) in removals_in(c):
            out.add((S(t[:i] + (c2,) + t[i+1:]), name))
    return frozenset(out)

def removals(T):
    V, P = T
    out = set()
    for V2, n in removals_in(V): out.add(((V2, P), n))
    for i, s in enumerate(P):
        for s2, n in removals_in(s):
            rest = P[:i] + P[i+1:]
            out.add(((V, S(rest + ((s2,) if s2 else ()))), n))
    for name, w in PUNITS.items():
        r = minus(P, (w,))
        if r is not None: out.add(((V, r), 'p:' + name))
    return out

def is_D(T):
    V, P = T
    if P or len(V) != 1: return 0
    c = V[0]
    return len(c) if c and all(x == L for x in c) else 0

def allodd(t):     # number of nodes with an odd number of children in subtree
    return (len(t) & 1) + sum(allodd(c) for c in t)

def badtype(T, N):
    V, P = T
    a = is_D(T)
    if N % 2:
        if (len(V) & 1) and sum(map(allodd, V)) == 0 and sum(map(allodd, P)) == 0: return 'B1'
        if a % 2: return 'B2'
        if not P and V == (LEG, LEG): return 'B3'
    elif N % 4 == 2:
        if a % 2: return 'D'
    return None

def base_ok(T):
    V, P = T
    return not P and V in ((), (L,), (LEG,), (LEG, LEG))

@lru_cache(maxsize=None)
def trees(n):       # rooted trees with n nodes
    return tuple(forests(n-1))

@lru_cache(maxsize=None)
def forests(n):     # multisets of rooted trees with n nodes in all
    order = [t for k in range(1, n+1) for t in trees(k)]
    out = []
    def go(left, start, acc):
        if left == 0: out.append(S(acc)); return
        for i in range(start, len(order)):
            s = size(order[i])
            if s <= left: go(left-s, i, acc+[order[i]])
    go(n, 0, [])
    return tuple(out)

# ---------- rows of section 7 ----------
def parse_shape(s):
    """'v(c l a(b)) p(e(f))' -> list of (name, children) for v and p"""
    toks = re.findall(r'[a-z]\d?|\(|\)', s)
    pos = 0
    def node():
        nonlocal pos
        name = toks[pos]; pos += 1
        ch = []
        if pos < len(toks) and toks[pos] == '(':
            pos += 1
            while toks[pos] != ')': ch.append(node())
            pos += 1
        return (name, ch)
    tops = []
    while pos < len(toks): tops.append(node())
    d = {t[0]: t for t in tops}
    return d['v'], d.get('p', ('p', []))

def canon(n): return S(canon(c) for c in n[1])

def rows():
    txt = open(NOTE).read().split('## 7. The rows')[1]
    mod = None; out = []
    for line in txt.split('\n'):
        if line.startswith('**N odd**'): mod = 'odd'
        elif line.startswith('**N ≡ 2'): mod = 'two'
        elif line.startswith('|') and '`' in line:
            place, unit, shape, nums = [x.strip() for x in line.strip('|').split('|')]
            v, p = parse_shape(shape.strip('`'))
            out.append(dict(mod=mod, place=place, unit=unit, v=v, p=p, nums=nums,
                            T=(canon(v), S(canon(c) for c in p[1] if c[1]))))
    return out

def parse_defs(nums):
    parts = re.split(r',\s*(?=[a-z]\d?=)', nums)
    d = {}
    for x in parts:
        k, e = x.strip().split('=', 1)
        e = e.replace('·', '*')
        d[k] = e
    return d
