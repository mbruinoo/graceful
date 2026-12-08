"""gwalk.py -- one two-pointer walk that may feed points it inserted itself.

Lobster as in ../lobster/lob.py: hubs h_1..h_L (path), hub j with beta_j own leaves and arms of
sizes arms_j.  Seed: a nested placement of the spine plus some seed blocks (lob.build_seed), any gap.
Then ONE walk: every step inserts a point at the current gap (Lemma IC) on the left receiver
L = g - r or the right receiver R = g + r - 1, and moves to gap g or g + 1 (Lemma 2.1 table).
A point inserted on a hub is declared a hub leaf or a NEW ARM of a chosen size (it is fed later,
by the same walk, when a pointer reaches it); a point inserted on an arm is one of its leaves.

Abstract state: codes along the labels, the gap g and the length r.
   hub j  -> ('h', j, leaves_still_needed, tuple(sorted arm sizes still to create))
   arm    -> ('a', leaves_still_needed)
   other  -> None
Every found walk is replayed on an explicit placement with conv.insert (Lemma IC from scratch) and
the final tree is compared with the lobster by networkx isomorphism.
"""
import os, sys, itertools
sys.setrecursionlimit(1000000)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lobster'))
sys.path.insert(0, os.path.join(HERE, '..', 'walk'))
import lob as LB                      # noqa: E402
from conv import insert, Illegal      # noqa: E402
import networkx as nx                 # noqa: E402


def next_state(g, r, side, step):
    """Lemma 2.1: fed side 'L'/'R', step 0 = next gap g, 1 = next gap g+1 -> (g', r')."""
    if side == 'L': return (g, r) if step == 0 else (g + 1, r + 1)
    return (g, r + 1) if step == 0 else (g + 1, r)


def seed_codes(lob, blocks):
    P, lab, _ = LB.build_seed(lob, blocks)
    seeded_arms = {j: [v for v in blocks[j] if v[0] == 'a'] for j in range(lob.L)}
    seeded_leaves = {j: sum(1 for v in blocks[j] if v[0] == 'l') for j in range(lob.L)}
    codes = []
    for v in lab:
        if v[0] == 'h':
            j = v[1]
            rest = list(lob.arms[j])
            for a in seeded_arms[j]: rest.remove(lob.arms[j][a[2]])
            codes.append(('h', j, lob.betas[j] - seeded_leaves[j], tuple(sorted(rest)), 0))
        elif v[0] == 'a':
            codes.append(('a', lob.arms[v[1]][v[2]]))
        else:
            codes.append(None)
    return P, lab, codes


def options(code):
    """(new receiver code, new point code, tag) for every way to feed a vertex with this code."""
    if code is None: return []
    if code[0] == 'a':
        if code[1] == 0: return []
        return [(('a', code[1] - 1), None, 'leaf')]
    _, j, ln, rest, nx_ = code
    out = []
    if nx_:   # the next spine hub has not been created yet: create it now
        lb = CUR[0]
        nn = 1 if j + 2 < lb.L else 0
        out.append((('h', j, ln, rest, 0), ('h', j + 1, lb.betas[j + 1], tuple(sorted(lb.arms[j + 1])), nn), 'hub%d' % (j + 1)))
    for s in sorted(set(rest), reverse=True):
        r2 = list(rest); r2.remove(s)
        out.append((('h', j, ln, tuple(r2), nx_), ('a', s), 'arm%d' % s))
    if ln > 0: out.append((('h', j, ln - 1, rest, nx_), None, 'leaf'))
    return out

CUR = [None]   # lobster whose spine the walk creates (seed_single)


def seed_single(lob):
    """seed = the single vertex h_0; the walk creates everything else, spine included."""
    CUR[0] = lob
    return [], [('h', 0)], [('h', 0, lob.betas[0], tuple(sorted(lob.arms[0])), 1 if lob.L > 1 else 0)]


def need(code):
    if code is None: return 0
    if code[0] == 'a': return code[1]
    tail = 0
    if code[4]:
        lb = CUR[0]
        tail = sum(1 + lb.betas[i] + sum(1 + s for s in lb.arms[i]) for i in range(code[1] + 1, lb.L))
    return code[2] + sum(1 + s for s in code[3]) + tail


class Timeout(Exception): pass

PRUNE = True
MOVES = {('L', 0), ('L', 1), ('R', 0), ('R', 1)}
CROSS = {('L', 0), ('R', 1)}


def travel_ok(codes, g, r, left):
    """The left receiver moves (by one) only when the right one is fed, and vice versa (Lemma 2.1).
    Pending left vertices need at least (span + distance to nearer end) right-feeds; right-feeds are
    at most left - (current left pending).  Same on the other side."""
    L, R = g - r, g + r - 1
    lp = [x for x in range(g) if need(codes[x])]
    rp = [x for x in range(g, len(codes)) if need(codes[x])]
    ln = sum(need(codes[x]) for x in lp); rn = sum(need(codes[x]) for x in rp)
    def cost(ps, p, skip):
        if not ps: return 0
        lo, hi = ps[0], ps[-1]
        c = hi - lo + min(abs(p - lo), abs(p - hi))
        return c
    # a pointer standing on its vertex needs no travel for it
    if cost(lp, L, 0) > left - ln: return False
    if cost(rp, R, 0) > left - rn: return False
    return True


def search(codes, g, r, budget, order='LR'):
    failed = set()
    cnt = [0]
    total = sum(need(c) for c in codes)

    def dfs(codes, g, r, left):
        if left == 0: return []
        cnt[0] += 1
        if cnt[0] > budget: raise Timeout
        key = (codes, g, r)
        if key in failed: return None
        m = len(codes) - 1
        if PRUNE and not travel_ok(codes, g, r, left):
            failed.add(key); return None
        for side in order:
            t = g - r if side == 'L' else g + r - 1
            if not (0 <= t <= m): continue
            for newrec, newpt, tag in options(codes[t]):
                c2 = list(codes); c2[t] = newrec
                c2 = tuple(c2[:g]) + (newpt,) + tuple(c2[g:])
                for step in (0, 1):
                    if (side, step) not in MOVES: continue
                    g2, r2 = next_state(g, r, side, step)
                    res = dfs(c2, g2, r2, left - 1)
                    if res is not None: return [(side, step, tag)] + res
        failed.add(key)
        return None
    return dfs(tuple(codes), g, r, total)


def gap_r(P, g):
    m = len(P)
    cross = sorted(b - a for a, b in P if a < g <= b)
    r = m + 1 - len(cross)
    return r if cross == list(range(r, m + 1)) else None


def replay(lob, blocks, g, moves):
    """Literal replay: conv.insert checks Lemma IC from scratch at every insertion; final tree is
    compared with the lobster by isomorphism.  Returns 'ok' or raises."""
    if blocks == 'single': P, lab = [], [('h', 0)]
    else: P, lab, _ = LB.build_seed(lob, blocks)
    parent = {}
    k = 0
    for side, step, tag in moves:
        m = len(P)
        r = gap_r(P, g)
        if r is None: raise Illegal('gap %d not usable' % g)
        t = g - r if side == 'L' else g + r - 1
        w = ('new', k, tag); k += 1
        P, lab, _ = insert(P, lab, g, t, w)
        g += step
    T = nx.Graph()
    T.add_edges_from((lab[a], lab[b]) for a, b in P)
    G = nx.Graph(); G.add_edges_from(lob.edges())
    if sorted(b - a for a, b in P) != list(range(1, len(P) + 1)): raise Illegal('not graceful')
    if not nx.is_isomorphic(T, G): raise Illegal('final tree is not the lobster')
    return P, lab


def spine_blocks(lob):
    return {j: [] for j in range(lob.L)}


def solve(lob, blocks_list=None, budget=200000, gaps=None, order='LR'):
    """Try both spine directions, the given seed blocks (default spine only) and every gap."""
    for rev in (False, True):
        lb = LB.Lobster(lob.betas[::-1], lob.arms[::-1]) if rev else lob
        for blocks in (blocks_list(lb) if blocks_list else [spine_blocks(lb)]):
            P, lab, codes = seed_codes(lb, blocks)
            m = len(P)
            for g in (gaps(m) if gaps else range(0, m + 2)):
                r = gap_r(P, g)
                if r is None: continue
                try:
                    res = search(codes, g, r, budget, order)
                except Timeout:
                    res = 'T'
                if res and res != 'T':
                    replay(lb, blocks, g, res)
                    return lb, blocks, g, res
    return None


def fmt(moves):
    out = []
    for side, step, tag in moves:
        out.append('%s%s%s' % (side, '+' if step else '0', '' if tag == 'leaf' else '[' + tag + ']'))
    return ' '.join(out)


if __name__ == '__main__':
    import ast
    budget = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('#'): continue
        betas, arms = ast.literal_eval(line)
        lob = LB.Lobster(betas, arms)
        res = solve(lob, budget=budget)
        if res is None: print('NONE', lob, 'n=%d' % lob.n())
        else:
            lb, blocks, g, mv = res
            print('OK  ', lb, 'n=%d' % lb.n(), 'seed=spine gap', g, '\n     walk', fmt(mv))
        sys.stdout.flush()
