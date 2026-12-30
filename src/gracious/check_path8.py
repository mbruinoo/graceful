"""Checks of src/gracious/MOD8.md, from the definition.
(1) Lemma A: 2k nodes go into any edge, k = 1..60 (differences and sums mod k), every pair of old numbers.
(2) Lemma A for sums in Z2xZ4 and Z2xZ2xZ2 (written cycles).
(3) 8 nodes into an edge whose two ends differ, differences mod 8 (search).
(4) Eight copies of 'a node with two leaves' at one node are a 24-edge piece mod 8 (a written labelling).          usage: python3 check_path8.py"""
import itertools

def els(mods): return list(itertools.product(*[range(m) for m in mods]))
def op(mods, x, y, s): return tuple((a + s * b) % m for a, b, m in zip(x, y, mods))
def length(mods, a, b, a_up, sums):          # edge a-b; a_up: a has the top colour
    if sums: return op(mods, a, b, 1)
    return op(mods, a, b, -1) if a_up else op(mods, b, a, -1)

def check(mods, path, up, per, sums):
    """path = u, new nodes, v.  New nodes use each element `per` times; so do the new edges minus the old edge u-v."""
    E = els(mods); new = path[1:-1]
    assert sorted(new) == sorted(E * per)
    if not sums: assert len(new) % 2 == 0    # u and v keep opposite colours
    ln = [length(mods, a, b, up ^ (i & 1), sums) for i, (a, b) in enumerate(zip(path, path[1:]))]
    assert sorted(ln) == sorted(E * per + [length(mods, path[0], path[-1], up, sums)])

def lemma_A(mods, cycle, sums):
    for x in els(mods):
        for y in els(mods):
            for up in ((0,) if sums else (0, 1)):
                # an occurrence of x with u's colour (position parity 0 = top in the cycle)
                i = next(i for i, c in enumerate(cycle) if c == x and (sums or (i & 1) == 1 - up))
                rot = cycle[i:] + cycle[:i]
                check(mods, [x] + rot[1:] + [x, y], up, 2, sums)

for k in range(1, 61):
    diff = [(z,) for i in range(k) for z in (i, -i % k)]       # tops i, bottoms -i
    summ = [(z,) for i in range(k) for z in (i, i)]            # 0 0 1 1 2 2 ...
    lemma_A((k,), diff, False); lemma_A((k,), summ, True)
print('Lemma A, differences and sums mod k: k = 1..60, all pairs: ok')
for mods, word in (((2, 4), '00 00 01 01 02 10 02 11 03 10 13 13 12 12 03 11'),
                   ((2, 2, 2), '000 000 001 001 010 100 010 101 100 110 011 110 101 111 011 111')):
    lemma_A(mods, [tuple(map(int, w)) for w in word.split()], True)
    print('Lemma A, sums in', mods, ': all pairs: ok')

def search8(x, y, up):
    old = length((8,), (x,), (y,), up, False)[0]
    nn = [1] * 8; ee = [1] * 8; ee[old] += 1; path = [x]
    def go():
        if len(path) == 9:
            return ee[length((8,), (path[-1],), (y,), up ^ 0, False)[0]] > 0
        for w in range(8):
            d = length((8,), (path[-1],), (w,), up ^ ((len(path) - 1) & 1), False)[0]
            if nn[w] and ee[d]:
                nn[w] -= 1; ee[d] -= 1; path.append(w)
                if go(): return True
                path.pop(); nn[w] += 1; ee[d] += 1
        return False
    if not go(): return False
    check((8,), [(z,) for z in path + [y]], up, 1, False); return True
for up in (0, 1):
    for x in range(8):
        for y in range(8):
            assert search8(x, y, up) == (x != y)
print('8 nodes, differences mod 8: possible exactly when the two ends differ (all 128 cases)')

# (4) each copy: (middle node, leaf, leaf), the centre numbered 0 and coloured down
COPIES = '5 7 7 6 5 4 0 7 4 0 4 3 5 1 6 2 3 2 3 1 0 1 6 2'
v = list(map(int, COPIES.split()))
lens = [d for a, b, c in zip(v[::3], v[1::3], v[2::3]) for d in ((a - 0) % 8, (a - b) % 8, (a - c) % 8)]
assert sorted(v) == sorted(lens) == sorted(list(range(8)) * 3)
print('8 copies of the two-leaf node at one centre: labelled')
