"""The 19-vertex tree of note.md section 4: every alpha-labelling, by the position of the root r.  usage: nineteen.py [position ...]
Written from the definition.  Class A (13): r, x0, x1, d0, d1, 8 leaves.  Class B (6): a0, a1 and c0..c3.
r-a_i, a_i-x_i, a_i-d_i, d_i-c_{2i}, d_i-c_{2i+1}, two leaves on each c.  Prints one labelling and the number per position
up to the symmetries of the tree."""
import sys
from itertools import permutations, combinations
def run(t):
    cnt = 0; ex = None
    for d in combinations([p for p in range(13) if p != t], 2):
        for b in permutations(range(6)):          # positions of a0 a1 c0 c1 c2 c3
            if b[2] > b[3] or b[4] > b[5]: continue    # symmetric choices counted once
            s = [t + b[0], t + b[1], b[0] + d[0], b[1] + d[1], d[0] + b[2], d[0] + b[3], d[1] + b[4], d[1] + b[5]]
            if len(set(s)) < 8: continue
            for used, free, pick in fill(b, set(s), frozenset(range(13)) - {t, *d}, 0, []):
                cnt += 1
                if ex is None: ex = (d, b, pick)
    return cnt, ex
def fill(b, used, free, i, pick):
    if i == 6: yield used, free, list(pick); return
    for L in combinations(sorted(free), 1 if i < 2 else 2):
        s = {b[i] + p for p in L}
        if s & used: continue
        yield from fill(b, used | s, free - set(L), i + 1, pick + [L])
def check(t, ex):
    (d, b, pick) = ex; hi = [18 - q for q in b]
    E = [(t, hi[0]), (t, hi[1]), (d[0], hi[0]), (d[1], hi[1]), (d[0], hi[2]), (d[0], hi[3]), (d[1], hi[4]), (d[1], hi[5])] + [(p, hi[i]) for i in range(6) for p in pick[i]]
    assert len(E) == 18 and {v for e in E for v in e} == set(range(19)) and sorted(y - x for x, y in E) == list(range(1, 19))
    return E
for t in map(int, sys.argv[1:] or range(7)):
    n, ex = run(t)
    print("position", t, "and", 12 - t, ":", n, "labellings")
    if ex:
        E = check(t, ex); print("   edges", " ".join(f"{x}-{y}" for x, y in sorted(E, key=lambda e: e[1] - e[0])))
        print("   r", t, " d", ex[0], " a", [18 - q for q in ex[1][:2]], " c", [18 - q for q in ex[1][2:]], " leaves at a0 a1 c0..c3", ex[2])
