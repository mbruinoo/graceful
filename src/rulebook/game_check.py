"""Second program for game.cpp, written from the rules. python3 game_check.py DEPTH N [LENGTH_BLOCKS NUMBER_BLOCKS WAITING_BLOCKS]
The player knows: numbers used, lengths used, and for each node with more to hang, its number and a description of its branch
of the given depth. The player picks a node, the opponent picks a split that fits the description, the player places the
children. The root is a centroid. Prints the starting descriptions the player cannot win.
STEM=1, KIND=1 and PICK=big|small as in game.cpp. ONLY="((()())()())" tests the description of that one starting tree."""
import os, sys, itertools
from functools import lru_cache

depth, n = int(sys.argv[1]), int(sys.argv[2])
limits = [int(x) for x in sys.argv[3:6]] or [99, 99, 99]

@lru_cache(None)
def rooted(s):
    """all rooted trees with s nodes, as sorted tuples of children"""
    out = set()
    def split(left, kids):
        if left == 0:
            out.add(tuple(sorted(kids))); return
        for k in range(1, left + 1):
            for t in rooted(k):
                split(left - k, kids + [t])
    split(s - 1, [])
    return tuple(sorted(out))

@lru_cache(None)
def size(t):
    return 1 + sum(map(size, t))

STEM = bool(os.environ.get("STEM"))

KIND = bool(os.environ.get("KIND"))

def caterpillar(t):
    inner = [c for c in t if c]
    return not inner or (len(inner) == 1 and caterpillar(inner[0]))

def word(t):
    if not KIND:
        return 0
    end = t
    while len(end) == 1:
        end = end[0]
    if not end:
        return "path"
    if not any(end):
        return "star"
    return "caterpillar" if caterpillar(t) else "other"

@lru_cache(None)
def describe(t, d):
    end, stem = t, 0
    while STEM and len(end) == 1:
        end, stem = end[0], stem + 1
    if d == 1:
        return (size(t), stem, word(t))
    return (size(t), stem, word(t)) + tuple(sorted(describe(c, d - 1) for c in end))

splits = {}
for s in range(1, n + 1):
    for t in rooted(s):
        splits.setdefault(describe(t, depth), set()).add(tuple(sorted(describe(c, depth) for c in t)))

def blocks(S):
    return sum(1 for x in S if x - 1 not in S)

centroid_only = {}

@lru_cache(None)
def win(used, lens, pending):
    if not pending:
        return True
    for i, (x, desc) in enumerate(pending):
        pick = os.environ.get("PICK")  # big or small: only a largest (smallest) waiting branch
        if pick and desc[0] != (max if pick == "big" else min)(d[0] for _, d in pending):
            continue
        rest = pending[:i] + pending[i + 1:]
        options = splits[desc]
        if not used - {x}:  # the root: only splits with no child over half
            options = [o for o in options if all(2 * c[0] <= n for c in o)]
        if all(place(used, lens, rest, x, kids) for kids in options):
            return True
    return False

def place(used, lens, rest, x, kids):
    def go(j, used_, lens_, new):
        if j == len(kids):
            if blocks(lens_) > limits[0] or blocks(used_) > limits[1] or blocks({y for y, _ in rest + new}) > limits[2]:
                return False
            return win(used_, lens_, tuple(sorted(rest + new)))
        c = kids[j]
        for y in range(n):
            if y in used_ or abs(x - y) in lens_:
                continue
            add = ((y, c),) if c[0] > 1 else ()
            if go(j + 1, used_ | {y}, lens_ | {abs(x - y)}, new + add):
                return True
        return False
    return go(0, used, lens, ())

starts = {describe(t, depth) for t in rooted(n) if all(2 * size(c) <= n for c in t)}
def parse(s):
    stack = [[]]
    for ch in s:
        if ch == "(":
            stack.append([])
        else:
            kids = stack.pop()
            stack[-1].append(tuple(sorted(kids)))
    return stack[0][0]

if os.environ.get("ONLY"):  # test one starting tree, written with brackets
    starts = {describe(parse(os.environ["ONLY"]), depth)}
lost = [d for d in starts if not any(win(frozenset([r]), frozenset(), ((r, d),)) for r in range(n))]
print(f"depth {depth} n {n} limits {limits}: {len(lost)} of {len(starts)} starting descriptions lose")
