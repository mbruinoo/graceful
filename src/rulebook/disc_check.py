"""Second program for disc.cpp, written from the rule. python3 disc_check.py DEPTH N
The next edge is the longest unused length, one child at a time; the unused numbers form at most 3 runs. A branch is revealed
when its first child is placed. The player picks the start node for each tree. STEM=1, KIND=1 as in game_check.py."""
import sys
from functools import lru_cache
depth, n = int(sys.argv[1]), int(sys.argv[2])
sys.argv = [sys.argv[0], str(depth), "2"]
src = open(__file__.replace("disc_check.py", "game_check.py")).read()
want = (depth, n)
exec(src[:src.index("splits = {}")])   # only the trees and the descriptions
depth, n = want

splits = {}
for s in range(1, n + 1):
    for t in rooted(s):
        splits.setdefault(describe(t, depth), set()).add(tuple(sorted((describe(c, depth) for c in t), key=repr)))

def runs(S):
    return sum(1 for x in S if x - 1 not in S)

# a waiting entry is (number, revealed?, description or tuple of children still to place)
@lru_cache(None)
def win(used, length, waiting):
    if not waiting:
        return True
    for i, (x, seen, what) in enumerate(waiting):
        rest = waiting[:i] + waiting[i + 1:]
        if seen:
            if place(used, length, rest, x, what):
                return True
        elif all(place(used, length, rest, x, kids) for kids in splits[what]):
            return True
    return False

def place(used, length, rest, x, kids):
    for j, c in enumerate(kids):
        more = kids[:j] + kids[j + 1:]
        for y in (x - length, x + length):
            if not 0 <= y < n or y in used:
                continue
            now = used | {y}
            if runs(frozenset(range(n)) - now) > 3:
                continue
            new = list(rest)
            if more:
                new.append((x, True, more))
            if c[0] > 1:
                new.append((y, False, c))
            if win(now, length - 1, tuple(sorted(new, key=repr))):
                return True
    return False

def neighbours(t):
    adj = [[]]
    def grow(t, v):
        for c in t:
            adj.append([v]); adj[v].append(len(adj) - 1); grow(c, len(adj) - 1)
    grow(t, 0)
    return adj

def rootings(t):
    adj = neighbours(t)
    def canon(v, up):
        return tuple(sorted(canon(w, v) for w in adj[v] if w != up))
    return frozenset(canon(v, -1) for v in range(len(adj)))

trees = {rootings(t) for t in rooted(n)}
lost = 0
for T in trees:
    if not any(win(frozenset([r]), n - 1, ((r, False, describe(t, depth)),)) for t in T for r in range(n)):
        lost += 1
print(f"depth {depth} n {n}: {lost} of {len(trees)} trees lose")
