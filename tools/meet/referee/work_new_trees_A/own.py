"""Referee A, new trees: own library, written from the text of the note and of README 42, 43.
A tree is a parent list (parent of node i is < i). Words: 0 bare spine node, 1 with a leaf, 2 with a leg of 2 nodes."""
import os, random, subprocess
from itertools import product
SOLVE = os.environ.get("SOLVE", "/tmp/solve")

def tree(w):
    par, sp, n = [], [], 0
    for ch in w:
        if sp: par.append(sp[-1])
        s = n; sp.append(s); n += 1
        for j in range(ch): par.append(s if j == 0 else n - 1); n += 1
    return n, par, sp
def colours(par):
    c = [0]
    for p in par: c.append(1 - c[p])
    return c
def degs(par):
    d = [0] * (len(par) + 1)
    for i, p in enumerate(par, 1): d[i] += 1; d[p] += 1
    return d
def good(w):
    """class U2 for a word: the two ends aside, no 000, one side never more than 2 ahead in a stretch"""
    if any(w[i:i+3] == (0, 0, 0) for i in range(len(w))): return False
    for o in (0, 1):
        run = 0; ok = True
        for i in range(1, len(w) - 1):
            if w[i] == 0: run = max(0, run + (1 if i % 2 == o else -1))
            if run > 2: ok = False
        if ok: return True
    return False
def words(n, letters=(0, 1)):
    out = []
    def rec(w, m):
        if m == n: out.append(tuple(w)); return
        for c in letters:
            if m + c + 1 <= n and not (c == 0 and w[-2:] == [0, 0]): rec(w + [c], m + c + 1)
    rec([], 0); return out
def solve(reqs, lim=200000, tries=60):
    """reqs: list of (par, {node: place}); returns list of place lists, or 'FAIL' / 'LIMIT'"""
    s = "\n".join(f"{len(p)+1} {' '.join(map(str, p))} {len(f)} {' '.join(f'{a} {b}' for a, b in f.items())}" for p, f in reqs)
    o = subprocess.run([SOLVE, str(lim), str(tries)], input=s, text=True, capture_output=True, check=True).stdout.split("\n")
    return [x if x in ("FAIL", "LIMIT") else list(map(int, x.split())) for x in o[:len(reqs)]]
def edges(par): return [(p, i) for i, p in enumerate(par, 1)]
def is_graceful(n, E, f):
    return sorted(f) == list(range(n)) and sorted(abs(f[a] - f[b]) for a, b in E) == list(range(1, n))
def is_alpha(n, E, f):
    return is_graceful(n, E, f) and max(min(f[a], f[b]) for a, b in E) < min(max(f[a], f[b]) for a, b in E)
def is_places(par, pl):
    c = colours(par); n = len(par) + 1
    return all(sorted(p for p, k in zip(pl, c) if k == s) == list(range(c.count(s))) for s in (0, 1)) and \
        sorted(pl[a] + pl[b] for a, b in edges(par)) == list(range(n - 1))
def numbers(par, pl, low):
    c = colours(par); n = len(par) + 1
    return [p if k == low else n - 1 - p for p, k in zip(pl, c)]
def join(EA, fA, x, EB, fB, y, s):
    """A outside (x low, s low numbers), B inside. Nothing is tested here; the caller tests the result."""
    b = len(fB); a = len(fA)
    f = [v if v < s else v + b for v in fA] + [v + s for v in fB]
    return EA + [(p + a, q + a) for p, q in EB] + [(x, y + a)], f
def random_graceful(b, rng, alpha=None, moves=None):
    """edges and numbers 0..b-1 (node = number) of a random graceful tree; alpha = size of the low side.
    Start: a zigzag. Move: take the edge of one length away and put another of the same length in, if it is a tree again."""
    lo = alpha or rng.randint(1, max(1, b - 1)); hi = b - lo; E = {}; i, j = 0, b - 1
    while j - i >= 1:
        E[j - i] = (i, j)
        if i == lo - 1: j -= 1
        elif j == lo: i += 1
        elif rng.random() < lo / b: i += 1
        else: j -= 1
        if j < lo: break
    adj = [set() for _ in range(b)]
    for p, q in E.values(): adj[p].add(q); adj[q].add(p)
    for _ in range(moves or 3 * b):
        l = rng.randrange(1, b); p, q = E[l]
        a, z = (0, b - l) if alpha is None else (max(0, lo - l), min(lo, b - l))
        adj[p].discard(q); adj[q].discard(p); seen = {p}; st = [p]
        while st:
            for w in adj[st.pop()]:
                if w not in seen: seen.add(w); st.append(w)
        C = [i for i in range(a, z) if (i in seen) != (i + l in seen)]
        i = rng.choice(C); E[l] = (i, i + l); adj[i].add(i + l); adj[i + l].add(i)
    return list(E.values())
