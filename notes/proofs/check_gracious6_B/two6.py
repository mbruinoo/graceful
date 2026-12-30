"""Solver: numbers mod k for branches hung at cut nodes with given numbers.  Works branch by branch and remembers which remaining
counts are hopeless, so 'None' means: there is no such labelling."""
import random
from functools import lru_cache
from cert import edges, canon


@lru_cache(None)
def ways(b, pcol, k):
    """all ways to number branch b when its parent has number 0: {(node counts, length counts): preorder labels}"""
    out = {}
    for x in range(k):
        l0 = (-x if pcol else x) % k
        n = [0] * k
        l = [0] * k
        n[x] += 1
        l[l0] += 1
        part = {(tuple(n), tuple(l)): (x,)}
        for c in b:
            new = {}
            for (cn, cl), lab in ways(c, 1 - pcol, k).items():
                sn = tuple(cn[(i - x) % k] for i in range(k))
                sl = tuple((y + x) % k for y in lab)
                for (pn, pl), pre in part.items():
                    new.setdefault((tuple(map(sum, zip(pn, sn))), tuple(map(sum, zip(pl, cl)))), pre + sl)
            part = new
        for key, lab in part.items():
            out.setdefault(key, lab)
    return out


def solve(cuts, k=6, xn=None, xl=None, budget=None):
    """cuts [(colour, number, forest)]; the new numbers and lengths must use each remainder equally often, plus one extra
    number xn and one extra length xl when these are given.  Labels in preorder, or None.
    budget: give up after so many steps (then None means only 'not found')."""
    E = sum(edges(b) for _, _, f in cuts for b in f)
    p = E // k
    n, l = [p] * k, [p] * k
    if xn is not None:
        n[xn] += 1
        l[xl] += 1
    units = []
    for c, r, f in cuts:
        for b in f:
            units.append([(tuple(cn[(i - r) % k] for i in range(k)), cl, tuple((y + r) % k for y in lab))
                          for (cn, cl), lab in ways(b, c, k).items()])
    dead, steps = set(), [0]
    rnd = random.Random(1)
    for u in units:
        rnd.shuffle(u)

    def go(i, n, l):
        if i == len(units):
            return ()
        if (i, n, l) in dead:
            return None
        for cn, cl, lab in units[i]:
            steps[0] += 1
            if budget and steps[0] > budget:
                return None
            a = tuple(x - y for x, y in zip(n, cn))
            if min(a) < 0:
                continue
            b = tuple(x - y for x, y in zip(l, cl))
            if min(b) < 0:
                continue
            r = go(i + 1, a, b)
            if r is not None:
                return lab + r
        dead.add((i, n, l))
        return None
    r = go(0, tuple(n), tuple(l))
    return None if r is None else list(r)


def solve1(cuts, k):
    """the same for pieces with exactly k edges (each remainder once), by plain backtracking"""
    slots = []

    def lay(par, pc, b):
        me = len(slots)
        slots.append((par, None, pc))
        for c in b:
            lay(me, 1 - pc, c)
    for c, r, f in cuts:
        for b in f:
            me = len(slots)
            slots.append((None, r, c))
            for x in b:
                lay(me, 1 - c, x)
    assert len(slots) == k
    lab, un, ul = [0] * k, [0] * k, [0] * k

    def go(i):
        if i == k:
            return True
        par, r, pc = slots[i]
        pv = r if par is None else lab[par]
        for x in range(k):
            if not un[x]:
                d = (pv - x) % k if pc else (x - pv) % k
                if not ul[d]:
                    un[x] = ul[d] = 1
                    lab[i] = x
                    if go(i + 1):
                        return True
                    un[x] = ul[d] = 0
        return False
    return lab if go(0) else None
