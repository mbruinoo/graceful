"""Few-number facts of a position, and the crude counts. Whole tree known.
free = unused numbers, k = how many = lengths left, W = waiting numbers.
a_d = (waiting node, free end) pairs at distance d, e_d = (end that is free or waiting, free end) pairs at distance d."""
import math
from math import lgamma, log

pc = lambda v: bin(v).count("1")


def logprod(t, b):
    """sum of log(size of subtree) over all nodes of the branch: the hook product"""
    c = t.cache.get(("h", b))
    if c is None:
        c = t.cache["h", b] = log(t.info(b)[0]) + sum(logprod(t, k) for k in t.kids(b))
    return c


NAMES = ["orders", "logk!", "sum log e", "log a_l", "log a_l-1", "log a_l-2", "sum log a (top 8)", "dead lengths", "sum exp(-e)",
         "min e", "waiting", "open branches", "blocks", "k", "longest block", "k log k", "kW"]


def facts(t, n, pos):
    used, waiting = pos
    full = (1 << n) - 1
    free = ~used & full
    k = pc(free)
    W = 0
    for x, br in waiting:
        W |= 1 << x
    S = free | W
    e = [pc(free & (S << d)) + pc(free & (S >> d)) for d in range(1, k + 1)]
    nb = sum(len(br) for _, br in waiting)
    H = lgamma(k + 1) - sum(logprod(t, c) for _, br in waiting for c in br)
    a = []
    for d in range(k, max(0, k - 8), -1):
        s = 0
        for x, br in waiting:
            s += ((free >> (x + d)) & 1) * len(br)
            if x >= d:
                s += ((free >> (x - d)) & 1) * len(br)
        a.append(s)
    a3 = (a + [0, 0, 0])[:3] if k >= 3 else a + [1] * (3 - len(a))
    blocks = pc(free & ~(free << 1))
    longest, m = 0, free
    while m:
        m &= m >> 1
        longest += 1
    dead_n = sum(v == 0 for v in e)
    f = [H, lgamma(k + 1), sum(log(v + .5) for v in e), log(a3[0] + .5), log(a3[1] + .5), log(a3[2] + .5), sum(log(v + .5) for v in a),
         dead_n, sum(math.exp(-v) for v in e), min(e, default=1), len(waiting), nb, blocks, k, longest, k * log(k + 1), pc(W) * k / n]
    return f, H, e, a


def crude(t, n, pos, which):
    """log of the crude count. -inf when some length cannot be drawn."""
    f, H, e, a = facts(t, n, pos)
    k = len(e)
    if k == 0:
        return 0.0
    if which == "orders":       # number of orders times 2(n-d)/n chances per length: does not look at the numbers
        return H + sum(log(2 * (n - d) / n) for d in range(1, k + 1))
    if not all(e) or not a[0]:
        return -math.inf
    m = k + len(f) * 0 + sum(1 for _ in pos[1])   # places a parent can sit: unused numbers and waiting ones
    base = H + sum(log(v / m) for v in e) + log(a[0] / e[0 if False else k - 1] * 1.0)  # the longest length must come from a waiting node
    if which == "pairs":
        return H + log(a[0]) + sum(log(v / m) for v in e[:-1])
    if which == "pairs+repeats":  # the k unused numbers are each used once: k!/k^k
        return H + log(a[0]) + sum(log(v / m) for v in e[:-1]) + lgamma(k + 1) - k * log(k)
    if which == "waiting only":   # only today's (waiting node, free end) pairs, over the next eight lengths
        return H + sum(log(v + .1) for v in a)
    raise ValueError(which)
