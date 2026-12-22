"""Referee B, src/ready: own reader, own definition-level checks. Shares no code with src/ready.
A certificate is read as data: a line of T (T' plus y), node by node in preorder."""
import os, re, itertools
from fractions import Fraction
CERT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../src/ready/cert')

def rooted(n):
    """all rooted unlabelled trees on n nodes, as sorted nested tuples"""
    if n == 1: return [()]
    out = set()
    def parts(rest, mx):
        if rest == 0: yield (); return
        for a in range(min(rest, mx), 0, -1):
            for q in parts(rest - a, a): yield (a,) + q
    for ps in parts(n - 1, n - 1):
        for kids in itertools.product(*[rooted(a) for a in ps]): out.add(tuple(sorted(kids)))
    return sorted(out)

def parents(t):
    par = [-1]
    def go(t, me):
        for c in t:
            par.append(me); go(c, len(par) - 1)
    go(t, 0); return par

def canon(par, mark, col=None):
    """canonical form of rooted tree (root 0) with node `mark` marked and colours col"""
    kids = [[] for _ in par]
    for i, q in enumerate(par):
        if q >= 0: kids[q].append(i)
    def f(i): return (i == mark, col[i] if col else 0, tuple(sorted(f(k) for k in kids[i])))
    return f(0)

def skeletons(s):
    """every (par, p) with s inner nodes, root v = 0, p != v, up to isomorphism: canon -> (par, p)"""
    d = {}
    for t in rooted(s):
        par = parents(t)
        for p in range(1, s): d.setdefault(canon(par, p), (par, p))
    return d

def least(par, p):
    """least leaf numbers of T': deg v >= 3, every node inner"""
    s = len(par); deg = [sum(q == i for q in par) + (par[i] >= 0) for i in range(s)]
    return [max(0, 3 - deg[0]) if i == 0 else (1 if deg[i] == 1 else 0) for i in range(s)]

def parse_name(nm):
    par, cnt, stack, p = [], [], [], None
    for tok in re.findall(r'[()\[\]]|\d+', nm):
        if tok in '([':
            par.append(stack[-1] if stack else -1); cnt.append(0); stack.append(len(par) - 1)
            if tok == '[': p = len(par) - 1
        elif tok in ')]': stack.pop()
        else: cnt[stack[-1]] = int(tok)
    return par, cnt, p

def parse(line):
    """-> dict par, cnt, p, pos (slot of inner nodes), lv (slots of leaves, y not included), y, sets"""
    f = [x.strip() for x in line.split('|')]
    if re.match(r'^\d+:', f[0]): f = [None] + f            # tri_other: no name printed
    toks = f[1].split(); y = int(toks[-1])
    pos, lv = [], []
    for t in toks[:-1]:
        a, b = t.split(':'); pos.append(int(a)); lv.append([int(x) for x in b.split(',')] if b else [])
    if f[0] is None: par, p = [-1, 0, 0, 0, 3], 3; cnt = [len(x) for x in lv]
    else: par, cnt, p = parse_name(f[0])
    sets = []
    if len(f) > 2:
        for g in f[2].split(';'):
            for h in g.split('+'):
                if h.strip(): sets.append(tuple(sorted(set(int(x) for x in h.split(',')))))
    return dict(par=par, cnt=cnt, p=p, pos=pos, lv=lv, y=y, sets=sorted(set(sets)))

def edges(c):
    E = [(c['pos'][i], c['pos'][q]) for i, q in enumerate(c['par']) if q >= 0]
    for w, L in enumerate(c['lv']): E += [(l, c['pos'][w]) for l in L]
    E.append((c['y'], c['pos'][c['p']])); return E

def graceful_tree(E):
    n = len(E) + 1
    if set(x for e in E for x in e) != set(range(n)): return False
    if sorted(abs(a - b) for a, b in E) != list(range(1, n)): return False
    f = list(range(n))
    def r(x):
        while f[x] != x: x = f[x]
        return x
    for a, b in E:
        a, b = r(a), r(b)
        if a == b: return False
        f[a] = b
    return True

def lift(E, S):
    """take the leaves at slots S out and close the slots"""
    S = set(S); left = [e for e in E if not (e[0] in S or e[1] in S)]
    g = lambda x: x - sum(s < x for s in S)
    return [(g(a), g(b)) for a, b in left]

def clean(E, D):
    """README 29: every bracket passes over as many dots of D as it has shorter brackets of D"""
    D = set(D); own = sorted(abs(a - b) for a, b in E if a in D or b in D)
    for a, b in E:
        lo, hi = min(a, b), max(a, b)
        if sum(lo < d < hi for d in D) != sum(x < hi - lo for x in own): return False
    return True

def check(c):
    """everything a certificate promises, from the definition; returns a list of faults"""
    bad = []; E = edges(c)
    if [len(x) for x in c['lv']] != c['cnt']: bad.append('leaf numbers')
    if c['pos'][0] != 0: bad.append('v not on 0')
    if not graceful_tree(E): bad.append('T not graceful')
    elif not graceful_tree(lift(E, [c['y']])): bad.append('T minus y not graceful')
    if not clean(E, [c['y']]): bad.append('y not clean')
    lo = least(c['par'], c['p'])
    if any(a < b for a, b in zip(c['cnt'], lo)): bad.append('not a legal T prime')
    return bad

def clean_sets(c, kmax=2):
    """all clean sets of at most kmax leaves (not y, not on v or p), plus those listed that really are clean"""
    E = edges(c); own = {l: w for w, L in enumerate(c['lv']) for l in L if w not in (0, c['p'])}
    out = [D for k in range(1, kmax + 1) for D in itertools.combinations(sorted(own), k) if clean(E, D)]
    for D in c['sets']:
        assert all(l in own for l in D), ('listed set touches v, p or y', D)
        assert clean(E, D), ('listed set is not clean', c, D)
        if D not in out: out.append(D)
    return out, own

def load(s):
    names = {2: ['s2'], 3: ['s3'], 4: ['s4'], 5: ['s5', 'tri', 'tri_other'], 6: ['s6']}[s]
    return [(n, parse(l)) for n in names for l in open(f'{CERT}/{n}.txt') if l.strip()]

def isos(par, p, qar, q):
    """all isomorphisms of rooted trees with a marked node, as maps old index -> new index"""
    s = len(par)
    for m in itertools.permutations(range(1, s)):
        m = (0,) + m
        if m[p] == q and all(m[par[i]] == qar[m[i]] for i in range(1, s)): yield m

def inv(M):
    n = len(M); A = [[Fraction(x) for x in r] + [Fraction(i == j) for j in range(n)] for i, r in enumerate(M)]
    for i in range(n):
        k = next((k for k in range(i, n) if A[k][i]), None)
        if k is None: return None
        A[i], A[k] = A[k], A[i]; A[i] = [x / A[i][i] for x in A[i]]
        for k in range(n):
            if k != i and A[k][i]: A[k] = [x - A[k][i] * z for x, z in zip(A[k], A[i])]
    return [r[n:] for r in A]
