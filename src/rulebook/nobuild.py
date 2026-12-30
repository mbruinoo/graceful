"""Second program, from the definitions: is there ANY cut order and numbering obeying the slicing rule (and keeping length 1)?
python3 nobuild.py "0-1 0-2 ..." [L1] [anyside] [longest]; prints None when there is no build. Rule: leaves of each added star have consecutive numbers, on the same side of its
centre as the joint; the lengths used are always at most two blocks. Cuts: any end star of any longest path, until diameter <= 2."""
import sys
from itertools import permutations

ONEWAY = True
LONGEST = False  # keep only the moves whose new lengths are the longest

def best(moves):
    """moves as (new lengths, numbering); with LONGEST keep those with the largest new lengths"""
    if not LONGEST:
        return (m for _, m in moves)
    moves = list(moves)
    top = max((k for k, _ in moves), default=None)
    return (m for k, m in moves if k == top)

def solve(tree, keep1):
    e = [tuple(map(int, x.split("-"))) for x in tree.split()]
    n = len(e) + 1
    g = {i: set() for i in range(n)}
    for a, b in e:
        g[a].add(b); g[b].add(a)

    def lengths(S, num):
        return {abs(num[a] - num[b]) for a, b in e if a in S and b in S}

    def blocks(S):
        return sum(1 for x in S if x - 1 not in S)

    def dist(live, s):
        d, q = {s: 0}, [s]
        for v in q:
            for w in g[v] & live:
                if w not in d:
                    d[w] = d[v] + 1; q.append(w)
        return d

    def cuts(live):
        ds = {v: dist(live, v) for v in live}
        D = max(max(d.values()) for d in ds.values())
        if D <= 2:
            return None
        ends = [v for v in live if max(ds[v].values()) == D]
        out = []
        for c in {w for v in ends for w in g[v] & live}:
            L = tuple(sorted(w for w in g[c] & live if len(g[w] & live) == 1))
            (j,) = [w for w in g[c] & live if w not in L]
            out.append((c, j, L))
        return out

    def build(live):
        """all numberings (as sorted (node, number) tuples) of the nodes `live` reachable by the rule"""
        S = set(live)
        cs = cuts(live)
        res = []
        if cs is None:  # the first star: any numbers
            yield from best(first(S))
            return
        for c, j, L in cs:
            for base in build(frozenset(S - {c} - set(L))):
                yield from best(step(S, c, j, L, base))

    def first(S):
            nodes = sorted(S)
            for p in permutations(range(n), len(nodes)):
                num = dict(zip(nodes, p))
                E = [abs(num[a] - num[b]) for a, b in e if a in S and b in S]
                if len(set(E)) == len(E) and blocks(set(E)) <= 2 and (not keep1 or 1 in E):
                    yield sorted(E, reverse=True), tuple(sorted(num.items()))

    def step(S, c, j, L, base):
        num = dict(base)
        used = set(num.values())
        E = lengths(S - {c} - set(L), num)
        for x in set(range(n)) - used:
            l = abs(x - num[j])
            if l in E:
                continue
            for s in range(n - len(L) + 1):
                R = set(range(s, s + len(L)))
                if R & used or x in R or (ONEWAY and (s > x) != (num[j] > x)):
                    continue
                F = [abs(r - x) for r in R]
                new = E | {l} | set(F)
                if len(new) != len(E) + 1 + len(F) or blocks(new) > 2:
                    continue
                for order in permutations(L):
                    yield sorted([l] + F, reverse=True), tuple(sorted({**num, c: x, **dict(zip(order, sorted(R)))}.items()))

    return next(build(frozenset(range(n))), None)

if __name__ == "__main__":
    ONEWAY = "anyside" not in sys.argv
    LONGEST = "longest" in sys.argv
    print(solve(sys.argv[1], "L1" in sys.argv))
