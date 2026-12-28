#!/usr/bin/env python3
"""Reader B: test every row from the definition.  Usage: check.py rows.txt
Row 'B p word q 1 numbers' (block) or 'T S word q 1 numbers' (cap + block).  numbers = own numbers (counted from 0
inside each colour), listed: the cap if any, then for each letter the spine node, then each branch node followed by
its leaves."""
import sys
L = {'e':(), 'd':(0,), 'a':(1,), 'b':(2,), 'c':(3,), '0':(0,0), '1':(0,1), '2':(0,2)}
def tree(word, cap):
    colour, edges, spine = [], [], []
    def node(c, parent=None):
        colour.append(c)
        if parent is not None: edges.append((parent, len(colour)-1))
        return len(colour)-1
    prev, c = (node(0), 1) if cap else (None, 0)
    for ch in word:
        s = node(c, prev); spine.append(s)
        for leaves in L[ch]:
            v = node(1-c, s)
            for _ in range(leaves): node(c, v)
        prev, c = s, 1-c
    return colour, edges, spine
def bad(line):
    f = line.split()
    kind, word, q, flag = f[0], f[2], int(f[3]), f[4]
    if kind not in 'BT' or (kind == 'T' and f[1] != 'S') or flag != '1' or not word or any(ch not in L for ch in word): return 'format'
    colour, edges, spine = tree(word, kind == 'T')
    x = [int(t) for t in f[5:]]
    if len(x) != len(colour): return 'length'
    size = [colour.count(0), colour.count(1)]
    for k in (0, 1):
        if sorted(x[i] for i in range(len(x)) if colour[i] == k) != list(range(size[k])): return 'numbers'
    if sorted(x[a]+x[b] for a, b in edges) != list(range(len(edges))): return 'sums'
    if kind == 'B' and x[spine[0]] != int(f[1]): return 'p'
    last = spine[-1]
    if size[colour[last]]-1-x[last] != q: return 'q'
    return None
if __name__ == '__main__':
    n = wrong = 0
    for line in open(sys.argv[1]):
        n += 1
        r = bad(line)
        if r:
            wrong += 1
            if wrong <= 5: print(r, line.strip())
    print(n, 'rows,', wrong, 'wrong')
