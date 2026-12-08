"""walkany.py -- exhaustive: does a leafy lobster have SOME nested seed (K + hub leaves, any order,
any spine direction), SOME gap, and ONE two-pointer walk (any moves, not only staircases)?  (E2)

Walk in seed labels: left receiver b, right receiver t (b < g0 <= t are seed vertices; other
values are band points or nothing).  Feeding t moves b by +-1; feeding b moves t by +-1 (band2
PROOF §3.4 with the blocks fixed).  Pointers are kept within MARGIN of the seed.
Found walks are replayed on explicit placements (lob.replay, Lemma IC from scratch).
"""
import sys, itertools
sys.setrecursionlimit(100000)
import lob as LB

import os
MARGIN = int(os.environ.get("MARGIN", "2"))


def distinct_perms(xs):
    return set(itertools.permutations(xs))


def seeds(lob):
    """yield (lob', blocks) for every spine direction, z vector and block order (by demand values)."""
    for rev in (False, True):
        lb = LB.Lobster(lob.betas[::-1], lob.arms[::-1]) if rev else lob
        for zs in itertools.product(*[range(b + 1) for b in lb.betas]):
            per = []
            for j in range(lb.L):
                items = [('a', j, i) for i in range(len(lb.arms[j]))] + [('l', j, t) for t in range(zs[j])]
                key = lambda v: lb.arms[v[1]][v[2]] if v[0] == 'a' else 0
                # orders up to equal demand values
                vals = [key(v) for v in items]
                opts = []
                for p in distinct_perms(vals):
                    pool = {}
                    for v in items: pool.setdefault(key(v), []).append(v)
                    opts.append([pool[x].pop() for x in p])
                per.append(opts)
            for choice in itertools.product(*per):
                yield lb, dict(enumerate(choice)), zs


def find_walk(dem, g0, M, budget):
    """dem[label] = leaves still to feed.  Returns move list or None."""
    m = M  # seed labels 0..M
    P_cross = None
    tot = sum(dem)
    failed = set()
    cnt = [0]
    def dfs(b, t, rem, left):
        if left == 0: return []
        cnt[0] += 1
        if cnt[0] > budget: raise TimeoutError
        key = (b, t, rem)
        if key in failed: return None
        if g0 <= t <= m and rem[t] > 0:
            r2 = rem[:t] + (rem[t] - 1,) + rem[t + 1:]
            for d, mv in ((1, 'H+'), (-1, 'H-')):
                if -MARGIN <= b + d <= g0 - 1 + MARGIN:
                    res = dfs(b + d, t, r2, left - 1)
                    if res is not None: return [mv] + res
        if 0 <= b < g0 and rem[b] > 0:
            r2 = rem[:b] + (rem[b] - 1,) + rem[b + 1:]
            for d, mv in ((-1, 'V+'), (1, 'V-')):
                if g0 - MARGIN <= t + d <= m + MARGIN:
                    res = dfs(b, t + d, r2, left - 1)
                    if res is not None: return [mv] + res
        failed.add(key)
        return None
    return dfs


def solve(lob, budget=200000, stop_first=True):
    for lb, blocks, zs in seeds(lob):
        P, lab, _ = LB.build_seed(lb, blocks)
        M = len(P)
        dem = []
        for v in lab:
            if v[0] == 'a': dem.append(lb.arms[v[1]][v[2]])
            elif v[0] == 'h': dem.append(lb.betas[v[1]] - zs[v[1]])
            else: dem.append(0)
        for g0 in range(0, M + 2):
            cross = sorted(b - a for a, b in P if a < g0 <= b)
            r0 = M + 1 - len(cross)
            b0, t0 = g0 - r0, g0 + r0 - 1
            dfs = find_walk(dem, g0, M, budget)
            try:
                res = dfs(b0, t0, tuple(dem), sum(dem))
            except TimeoutError:
                res = None
            if res is not None:
                Pf, labf, c = LB.replay(lb, blocks, res, gap=g0)
                st = LB.check_final(lb, Pf, labf, c, blocks)
                assert st == 'ok', st
                return lb, blocks, g0, res
    return None


if __name__ == '__main__':
    import ast
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        betas, arms = ast.literal_eval(line)
        lob = LB.Lobster(betas, arms)
        res = solve(lob)
        if res is None: print('NONE', lob, 'n=%d' % lob.n())
        else:
            lb, blocks, g0, mv = res
            print('OK  ', lob, 'n=%d' % lob.n(), 'gap', g0, 'walk', ''.join(m[0] + ('+' if m[1] == '+' else '-') for m in mv))
        sys.stdout.flush()
