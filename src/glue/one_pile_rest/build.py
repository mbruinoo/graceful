#!/usr/bin/env python3
"""The openings of notes/zero_one_pile_rest.md carried out on real trees, with real numbers; every answer is tested from the edges alone (far.test).
A tree is a list kids[u]; way = [p, q_1, .., q_L = v].  Off the way, at q_i with i < L, branches are a node with k >= 0 leaves; at v they are any.
Moves are tried in a fixed order (no random retries).  Written apart from the automaton (words.cpp): plain integers, no remainders.
usage: build.py Lmax pathto_closeup [every]   : every word of contents to length Lmax-1, every list at v, N in twelve classes"""
import sys, itertools, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'one_pile'))
import subprocess
from far import test
class Ask:
    def __init__(s, exe): s.p = subprocess.Popen([exe, '0', '4000', '80'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1); s.memo = {}
    def __call__(s, N, fixed, par, extra=()):
        l = f"{N} {len(fixed)} {' '.join(map(str, fixed))} {len(par)} {' '.join(map(str, par))} 0"
        if l not in s.memo: s.p.stdin.write(l+'\n'); s.p.stdin.flush(); s.memo[l] = s.p.stdout.readline().strip()
        r = s.memo[l]; return list(map(int, r.split(';')[1].split())) if r[:1] == '1' else None
def size_forest(k, roots):
    o = list(roots)
    for u in o: o += k[u]
    return o
def close(k, heads, used, ask, N, span=3):
    """heads: list of (number, [kids not yet numbered]).  Groups of at most `span` heads close together. returns dict or None"""
    heads = [(h, b) for h, b in heads if b]
    if not heads: return {}
    h0 = heads[0]; rest = heads[1:]
    for m in range(0, span):
        for S in itertools.combinations(range(len(rest)), m):
            g = [h0]+[rest[i] for i in S]; nodes = []; par = []
            for j, (h, b) in enumerate(g):
                st = len(nodes); nodes += b; par += [-(j+1)]*len(b); i = st
                while i < len(nodes):
                    for w in k[nodes[i]]: nodes.append(w); par.append(i)
                    i += 1
            if len(nodes) > 12: continue
            x = ask(N, [h for h, _ in g], par)
            if x is None or set(x) & used: continue
            r = close(k, [rest[i] for i in range(len(rest)) if i not in S], used | set(x), ask, N, span)
            if r is not None: r.update(zip(nodes, x)); return r
    return None
def small(k, A, kids):
    """numbers below 2A+3 for what hangs at the small number A"""
    nodes = []; par = []
    for b in kids: nodes.append(b); par.append(-1)
    i = 0
    while i < len(nodes):
        for w in k[nodes[i]]: nodes.append(w); par.append(i)
        i += 1
    n = len(nodes)
    def go(i, x):
        if i == n: return sorted(abs((A if p < 0 else x[p])-x[j]) for j, p in enumerate(par)) == sorted(x)
        for v in range(1, 2*A+3):
            if v != A and v not in x:
                x.append(v)
                if go(i+1, x): return True
                x.pop()
        return False
    x = []
    return dict(zip(nodes, x)) if go(0, x) else None
def build(k, way, N, ask, limit=4000):
    """p -> v.  state: lows used i, tops collected from below (rank), chain as list.  Top numbers are known only when o is: ranks first, numbers last."""
    L = len(way)-1; zone = [()]; on = set(way); off = [[w for w in k[q] if w not in on] for q in way]; cnt = [0]
    def finish(mode, i, tops, lows, chain, q1):
        """tops: nodes from the lowest up; lows: node -> i; chain: list (node, i)"""
        cnt[0] += 1; f = {0: 0}; o = i; t0 = N-o-len(tops)+1
        for j, u in enumerate(tops): f[u] = t0+j
        for u, x in lows.items(): f[u] = -x
        c = t0
        for u, x in chain: c -= x; f[u] = c
        if mode == 1: f[q1] = c-1
        if mode == 3:
            z = zone[0]; h = c+z[0]+sum(a*len(off[j+2]) for j, a in enumerate(z)); cur = h-z[0]; f[q1] = h
            if h >= t0: return None
            for j, a in enumerate(z):
                f[way[j+2]] = a
                for u in off[j+2]: f[u] = cur; cur -= a
        if mode == 2:
            A = t0-c; f[q1] = A; s = small(k, A, off[1])
            if s is None: return None
            f.update(s)
        if len(set(f.values())) < len(f): return None
        heads = [(f[u], [w for w in k[u] if w not in f]) for u in sorted(f, key=lambda u: -f[u]) if f[u] > N/2]
        r = close(k, heads, set(f.values()), ask, N+1)
        if r is None: return None
        f.update(r); return f if test(k, f, way, N) else None
    def rec(j, mode, i, tops, lows, chain, top):
        """way node j is next; top: it is a top node"""
        if cnt[0] > limit: return None
        if top:
            base = tops+[way[j]]; B = off[j]
            opts = []
            for S in itertools.product((0, 1), repeat=len(B)):          # 1: the branch's first node is a low node, its leaves are on the chain
                if mode == 0 and any(s and k[b] for s, b in zip(S, B)): continue
                if any(k[w] for s, b in zip(S, B) if s for w in k[b]): continue
                l2 = dict(lows); c2 = list(chain); i2 = i
                for s, b in zip(S, B):
                    if s: i2 += 1; l2[b] = i2; c2 += [(w, i2) for w in k[b]]
                opts.append((i2, l2, c2))
            for i2, l2, c2 in opts:
                r = rec(j+1, mode, i2, base, l2, c2, False)
                if r: return r
            return None
        i += 1; l2 = dict(lows); l2[way[j]] = i; B = off[j]
        for S in itertools.product((0, 1), repeat=len(B)):
            if mode == 0 and any(S): continue
            run = [b for s, b in zip(S, B) if not s]; c2 = [(b, i) for s, b in zip(S, B) if s]
            P = [run] if j < L else itertools.permutations(run)
            for run in P:
                if j == L:
                    if mode and not (chain or c2): continue
                    r = finish(mode, i, tops+list(run), l2, chain+c2, way[1])
                else: r = rec(j+1, mode, i, tops+list(run), l2, chain+c2, True)
                if r: return r
        return None
    if L % 2 == 0:
        r = rec(1, 0, 0, [], {}, [], True) or rec(2, 1, 0, [], {}, [], False)
    else: r = rec(2, 2, 0, [], {}, [], True)
    for z in ZONES:
        if r or len(z)+2 > L: break
        if len(z) % 2 == L % 2: zone[0] = z; cnt[0] = 0; r = rec(len(z)+2, 3, 0, [], {}, [], False)
    return r
ZONES = [(2, 1), (1, 3, 2), (3, 1, 2), (1, 4, 2, 3), (2, 3, 5, 1, 4), (2, 5, 1, 3, 4)]   # numbers of q_2, q_3, ..; then comes the low node -1
# D here is L on the page and in words.py: two leaves
TOK = {'0': [], 'l': [0], 'D': [0, 0], 'S': [2], 'P': [1], '2': [1, 1]}
XL = ['1', '11', '111', 'P', '1P', '11P', 'PP', '2', '12', '112']
def tree(word, X):
    k = [[]]; new = lambda p: (k.append([]), k[p].append(len(k)-1), len(k)-1)[2]; way = [0]
    for c in word: way.append(new(way[-1]))
    way.append(new(way[-1]))
    for q, c in zip(way[1:], word):
        for m in TOK[c]:
            a = new(q)
            for _ in range(m): new(a)
    for c in X:
        y = new(way[-1])
        if c == '1': new(y)
        for _ in range({'1': 0, 'P': 1, '2': 2}[c]): new(new(y))
    return k, way
if __name__ == '__main__':
    Lmax = int(sys.argv[1]); ask = Ask(sys.argv[2]); ev = int(sys.argv[3]) if len(sys.argv) > 3 else 1; n = 0
    for L in range(2, Lmax+1):
        tot = ok = 0; left = {}
        for w in itertools.product(TOK, repeat=L-1):
            for X in XL:
                n += 1
                if n % ev: continue
                k, way = tree(w, X)
                for r in range(12):
                    tot += 1; f = build(k, way, 12*100000+r, ask)
                    if f: ok += 1
                    else: left.setdefault((''.join(w), X), []).append(r)
        print(f'L = {L}: cases {tot}, built and tested {ok}, left {tot-ok}', list(left.items())[:12], flush=True)
