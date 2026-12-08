# Step 1: obvious "deal copies" generalisations of the equal-arm recipe, thrown at random unequal vectors.
import random, sys, itertools
from bandlib import criterion, labelling, verify
def recipe(sizes, beta, split, order, align, labord):
    k = len(sizes); arms = sorted(range(k), key=lambda a: -sizes[a] if order == 'desc' else sizes[a])
    if split == 'alt': T = arms[0::2]; B = arms[1::2]
    elif split == 'alt2': T = arms[1::2]; B = arms[0::2]
    elif split == 'bigtop': T = arms[:(k+1)//2]; B = arms[(k+1)//2:]
    else: B = arms[:k//2]; T = arms[k//2:]
    if labord == 'rev': T = T[::-1]; B = B[::-1]
    p = len(B); top = list(T) + [None] * beta; q = len(top); bot = list(B)
    S = max(sizes)
    word = []
    for j in range(S):
        act = (lambda a: sizes[a] > j) if align == 'first' else (lambda a: sizes[a] >= S - j)
        word += [top[t] for t in range(len(T) - 1, -1, -1) if act(top[t])]
        word += [bot[b] for b in range(p - 1, -1, -1) if act(bot[b])]
    return p, q, bot, top, word
if __name__ == '__main__':
    random.seed(1)
    for k in [10, 30, 60]:
        for trial in range(20):
            sizes = [random.randint(1, 6) for _ in range(k)]
            res = {}
            for combo in itertools.product(['alt', 'alt2', 'bigtop', 'bigbot'], ['desc', 'asc'], ['first', 'last'], ['fwd', 'rev']):
                r = criterion(*recipe(sizes, 1, *combo)); res[r] = res.get(r, 0) + 1
            print('k=%d' % k, 'sizes', ''.join(map(str, sizes)), res)
    # control: nearly equal vectors
    for k in [11, 31, 61]:
        for d in range(3):
            sizes = [3] * k; 
            for x in random.sample(range(k), d + 1): sizes[x] = 4
            res = {}
            for combo in itertools.product(['alt', 'alt2', 'bigtop', 'bigbot'], ['desc', 'asc'], ['first', 'last'], ['fwd', 'rev']):
                r = criterion(*recipe(sizes, 1, *combo)); res[r] = res.get(r, 0) + 1
            print('near-equal k=%d' % k, ''.join(map(str, sizes)), res)
