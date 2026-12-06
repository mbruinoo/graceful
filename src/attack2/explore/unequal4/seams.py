# seams.py -- all seams (p, tau) of a placement: an edge crosses p (one end <= p < other end) iff its length > tau.
# For each seam: offset c = p - tau, the hubs <= p whose parent edge crosses p (eligible), and their shifts.
from lib import *
def seams(m, edges, hubs_parent):
    out = []
    for p in range(0, m):
        cr = [abs(a - b) for a, b in edges if min(a, b) <= p < max(a, b)]
        nc = [abs(a - b) for a, b in edges if not (min(a, b) <= p < max(a, b))]
        tau = len(nc)
        if (not nc or max(nc) <= tau) and (not cr or min(cr) > tau):
            el = sorted(h - (p - tau) for h, par in hubs_parent if h <= p < par)
            out.append((p, tau, p - tau, el))
    return out
def hubs_of(C, m, edges):
    adj = {}
    for a, b in edges: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    res = []
    for w1 in adj[0]:
        prev, cur = 0, w1
        for _ in range(3): prev, cur = cur, [w for w in adj[cur] if w != prev][0]
        res.append((cur, prev))
    return res
for C in [core_odd(5), core_odd(7), core_odd(9), core_even(16)] + [stored("stems3/certs_A4.jsonl")[J] for J in (3, 4, 5, 6)]:
    for R in (0, 2):
        m, E, _ = deal(C, assign=concat([core_row(C)] * R))
        S = seams(m, E, hubs_of(C, m, E))
        print("J=%d q=%d R=%d m=%d %s" % (C["J"], C["q"], R, m, C["src"]))
        for p, tau, c, el in S: print("   p=%d tau=%d offset=%d eligible shifts %s" % (p, tau, c, el))
