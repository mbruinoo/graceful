"""Core 5 for every L: wrap the leg of the spider (2,2,L) as a zigzag around the stuck 5-path line.
Block on slots c..c+4 holds w, a, B, b, A (brackets 4,3,2,1: the stuck line, w at the end);
p1 sits just right of the block, then the leg zigzags outwards: p2 left, p3 right, ...
Lengths: p1-w = 5, p_i-p_{i+1} = 5+i. Peeling the leg end each time (it holds the longest bracket at an end slot)
leaves exactly the stuck 5-dot line. Checks gracefulness and that single peels from it reach only the stuck line."""
import sys
from lines import single_peels, remove, graceful
def wrap(L):
    left = [('p', i) for i in range(2, L+1, 2)][::-1]; right = [('p', i) for i in range(1, L+1, 2)]
    seq = left + ['w', 'a', 'B', 'b', 'A'] + right
    pos = {v: i for i, v in enumerate(seq)}
    E = [('B','b'), ('B','w'), ('A','w'), ('A','a')] + ([('w', ('p',1))] if L else []) + [(('p',i),('p',i+1)) for i in range(1, L)]
    br = sorted(((min(pos[u],pos[v]), max(pos[u],pos[v])) for u,v in E), key=lambda t: t[1]-t[0])
    return br, len(seq)
def ends(br, m, seen=None):
    """all lines reachable by single peels that are stuck; returns set of sizes"""
    if seen is None: seen = {}
    key = (tuple(sorted(br)), m)
    if key in seen: return seen[key]
    sp = single_peels(br, m); out = set()
    if not sp or m == 2: out.add(m)
    for x in sp:
        nb = sorted(remove(br, m, [x]), key=lambda t: t[1]-t[0]); out |= ends(nb, m-1, seen)
    seen[key] = out; return out
for L in range(0, int(sys.argv[1])+1):
    br, m = wrap(L)
    print(L, "graceful", graceful(br, m), "stuck sizes reachable by single peels", sorted(ends(br, m)))
