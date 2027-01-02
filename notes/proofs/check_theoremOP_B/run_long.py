"""long thin trees, so that the special nodes (m with its w; u) meet every place of a long path: cut nodes, heads, connections, the stem"""
import sys, time
from build import *
from trees import *

def evencat(L, fork=0):
    """a path of L nodes, each with one more leaf, ends in two leaves: every node has an even number of children;
       fork: node where a second such path of 20 nodes starts (plus a leaf)"""
    ch = {0: []}; a = 0
    for i in range(L-1): k = len(ch); ch[k], ch[k+1] = [], []; ch[a] += [k, k+1]; a = k
    return ch

def sidetree(L, e, d):
    """a long even path whose side nodes are heavy except near the end; e steps before the end a side branch that goes d deeper"""
    ch = {0: []}; a = 0
    for i in range(L):
        k = len(ch); ch[k] = []; ch[a].append(k)
        if i == L-1-e: hang(ch, a, evencat(e+d))
        elif i < L-25: hang(ch, a, evencat(3))
        else: hang(ch, a, {0: []})
        a = k
    return ch

def heavy(L):
    ch = {0: []}; a = 0
    for i in range(L): k = len(ch); ch[k] = []; ch[a].append(k); hang(ch, a, evencat(4)); a = k
    return ch

def bare(L):
    return {i: [i+1] if i < L-1 else [] for i in range(L)}

if __name__ == '__main__':
    t0 = time.time(); st = Counter(); n = 0
    def go(parts, r, start):
        global n, st
        ch = {0: [1], 1: []}
        for at, sub in parts: hang(ch, at, sub)
        s = len(ch); val, a = solve(ch, 0, 1, H*s + r, s, start); st += a; n += 1
    step = int(sys.argv[1])
    for a in range(3, 100, step):                     # Lemma 2: two even branches at v, also with a third pair
        for b in range(a, 100, step):
            go([(1, evencat(a)), (1, evencat(b))], a+b, None)
    for L in range(60, 120, 2*step):                  # Lemma 2 with m below a cut node
        for e in range(0, 14):
            for d in (1, 2, 3): go([(1, heavy(20 + 14*(L % 5))), (1, sidetree(L, e, d))], L+e, None)
    for a in range(3, 160):                           # a deep branch at v: the absorber at the end, u anywhere on a path
        for r in range(2):
            go([(1, bare(a))], 2*a+r, None)
            go([(1, bare(a)), (1, evencat(40))], 2*a+r, None)
            go([(1, bare(a)), (1, bare(2))], 2*a+r, None)
            go([(1, bare(a)), (1, bare(2)), (1, bare(2))], 2*a+r, None)
            go([(1, bare(a)), (0, evencat(a+20))], 2*a+r, None)
            go([(1, evencat(5)), (0, bare(a))] if a > 3 else [(1, bare(4))], 2*a+1, None)
        for c in range(0, a-3, 7):                    # u a half: the absorber on a side branch of 3 nodes at place c
            t = bare(a); hang(t, c, bare(3)); t2 = bare(a); hang(t2, c, rand_tree(random.Random(a*c), 9, 'random'))
            go([(1, t)], a, None); go([(1, t2)], a, None)
    print(n, 'long thin trees built and tested', f'{time.time()-t0:.0f}s')
    for k in sorted(st):
        if k[:2] in ('L2', 'al', 'de', 'T1') or k in ('paths', 'choices'): print('   ', k, st[k])
