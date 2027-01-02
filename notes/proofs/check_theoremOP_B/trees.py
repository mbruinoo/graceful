import random

def rand_tree(rng, n, kind):
    """children lists of a tree on 0..n-1, root 0"""
    par = [None]
    for i in range(1, n):
        if kind == 'path': p = i-1 if rng.random() < .97 else rng.randrange(i)
        elif kind == 'random': p = rng.randrange(i)
        elif kind == 'long': p = max(0, i-1-rng.randrange(3))
        elif kind == 'shallow': p = rng.randrange(min(i, 2+n//6))
        elif kind == 'brush': p = i-1 if i % 25 else rng.randrange(i)
        par.append(p)
    ch = {i: [] for i in range(n)}
    for i in range(1, n): ch[par[i]].append(i)
    return ch

def even_tree(rng, n, kind):
    """every node has an even number of children"""
    ch = {0: []}; k = 1; leaves = [0]
    while k+2 <= n:
        i = len(leaves)-1-min(len(leaves)-1, rng.randrange(3)) if kind in ('path', 'long', 'brush') else rng.randrange(len(leaves))
        x = leaves[i] if rng.random() < .85 else rng.randrange(k)
        if x in leaves: leaves.remove(x)
        ch[x] += [k, k+1]; ch[k] = []; ch[k+1] = []; leaves += [k, k+1]; k += 2
    return ch

KINDS = ['path', 'random', 'long', 'shallow', 'brush']

def hang(ch, at, sub):
    """hang the tree sub (root 0) below the node at; returns the new root"""
    o = len(ch)
    for n in sub: ch[o+n] = [o+c for c in sub[n]]
    ch[at].append(o); return o

def any_sub(rng, n):
    k = rng.choice(KINDS)
    return even_tree(rng, n, k) if rng.random() < .6 else rand_tree(rng, n, k)
