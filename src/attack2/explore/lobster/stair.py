"""stair.py -- does an outward staircase exist for a leafy lobster?  (EXPECTED E1)

Exact search (DFS + failure memo) over: the spine direction, for every hub j its class
(O: fed an odd number of own leaves, E: an even number >= 2, Z: none) and its number z_j of seed
leaves, the order inside every block (by classes O / E / Z of the lines), and the word w.
Runs are capped at CAP (default 2: odd lines run 1, even lines run 0 or 2, zero lines run 0).

solve(lob) -> None or a plan; plan_to_moves(...) turns a plan into blocks + moves for lob.replay.

Usage: python3 stair.py N COUNT SEED [CAP]   random leafy lobsters of about N vertices.
"""
import sys, random
from functools import lru_cache
sys.setrecursionlimit(100000)
import lob as LB


def compat(cls, rho):
    if cls == 'Z': return rho == 0
    if cls == 'O': return rho % 2 == 1
    if cls == 'E': return rho % 2 == 0
    raise ValueError


def hub_options(beta):
    """(cls, z) options; z = seed leaves of the hub."""
    out = [('Z', beta)]
    for z in range(beta):
        d = beta - z
        if d % 2 == 1: out.append(('O', z))
        elif d >= 2: out.append(('E', z))
    return out


def solve(lob, cap=2, reverse=False, budget=2_000_000):
    L = lob.L
    betas = lob.betas[::-1] if reverse else lob.betas
    arms = lob.arms[::-1] if reverse else lob.arms
    oc = [sum(1 for s in a if s % 2 == 1) for a in arms]
    ecnt = [sum(1 for s in a if s % 2 == 0) for a in arms]
    big = [max([s for s in a] + [0]) for a in arms]
    left, right = LB.seed_sequences(L)
    sides = (left[::-1], right[::-1])           # rows, cols from the gap outward
    pos = {}                                    # (kind, j) -> (side, index)
    for s in (0, 1):
        for k, it in enumerate(sides[s]): pos[it] = (s, k)
    opts = [hub_options(b) for b in betas]
    counter = [0]

    # a side position: (k, rem) ; rem None for hub item / beyond, else (z, o, e) remaining incl. current
    def enter(side, k, dec):
        """yield (k', rem, dec') for entering item k on this side (skipping empty blocks)."""
        items = sides[side]
        if k >= len(items):
            yield (len(items), None, dec); return
        kind, j = items[k]
        choices = [dec[j]] if dec[j] is not None else opts[j]
        for ch in choices:
            d2 = dec if dec[j] is not None else dec[:j] + (ch,) + dec[j + 1:]
            if kind == 'H':
                yield (k, None, d2)
            else:
                rem = (ch[1], oc[j], ecnt[j])
                if sum(rem) == 0:
                    yield from enter(side, k + 1, d2)
                else:
                    yield (k, rem, d2)

    def finalize(side, k, rem, rho, dec):
        """yield (k', rem', dec', label) after finishing the current line with run rho."""
        items = sides[side]
        if k >= len(items):
            if rho == 0: yield (k, None, dec, ('beyond',))
            return
        kind, j = items[k]
        if kind == 'H':
            if compat(dec[j][0], rho):
                for (k2, r2, d2) in enter(side, k + 1, dec):
                    yield (k2, r2, d2, ('H', j, dec[j][0], rho))
            return
        z, o, e = rem
        for idx, cls in enumerate('ZOE'):
            if rem[idx] == 0 or not compat(cls, rho): continue
            if cls == 'O' and rho > 1 and big[j] < rho: continue
            r2 = list(rem); r2[idx] -= 1; r2 = tuple(r2)
            if sum(r2) > 0:
                yield (k, r2, dec, ('B', j, cls, rho))
            else:
                for (k2, rr, d2) in enter(side, k + 1, dec):
                    yield (k2, rr, d2, ('B', j, cls, rho))

    def tail_ok(side, k, rem, dec):
        """lines from (k, rem) outward are never reached: all must be zero lines."""
        items = sides[side]
        if k >= len(items): return True
        if items[k][0] == 'B':
            if rem[1] or rem[2]: return False
        elif dec[items[k][1]][0] != 'Z': return False
        for kind, j in items[k + 1:]:
            if kind == 'H':
                if dec[j] is not None and dec[j][0] != 'Z': return False
            elif oc[j] or ecnt[j]: return False
        return True

    def openkey(rk, ck, dec):
        return tuple(dec[j] if (pos[('H', j)][1] >= (rk if pos[('H', j)][0] == 0 else ck) or
                                pos[('B', j)][1] >= (rk if pos[('B', j)][0] == 0 else ck)) else 0
                     for j in range(L))

    failed = set()

    def dfs(R, C, ri, cj, dec):
        counter[0] += 1
        if counter[0] > budget: raise TimeoutError
        (rk, rrem), (ck, crem) = R, C
        key = (rk, rrem, ck, crem, ri, cj, openkey(rk, ck, dec))
        if key in failed: return None
        # try to end here
        for (rk2, rr2, d2, labr) in finalize(0, rk, rrem, ri, dec):
            for (ck2, cr2, d3, labc) in finalize(1, ck, crem, cj, d2):
                if tail_ok(0, rk2, rr2, d3) and tail_ok(1, ck2, cr2, d3):
                    return [('end', labr, labc, d3)]
        # letter v: finish row (run ri), enter next row; column run +1
        if cj + 1 <= cap:
            for (rk2, rr2, d2, lab) in finalize(0, rk, rrem, ri, dec):
                if rk2 >= len(sides[0]) and ck >= len(sides[1]): continue
                res = dfs((rk2, rr2), (ck, crem), 0, cj + 1, d2)
                if res is not None: return [('v', lab)] + res
        if ri + 1 <= cap:
            for (ck2, cr2, d2, lab) in finalize(1, ck, crem, cj, dec):
                if ck2 >= len(sides[1]) and rk >= len(sides[0]): continue
                res = dfs((rk, rrem), (ck2, cr2), ri + 1, 0, d2)
                if res is not None: return [('h', lab)] + res
        failed.add(key)
        return None

    dec0 = (None,) * L
    for (rk, rr, d1) in enter(0, 0, dec0):
        for (ck, cr, d2) in enter(1, 0, d1):
            res = dfs((rk, rr), (ck, cr), 0, 0, d2)
            if res is not None:
                return {'reverse': reverse, 'events': res}
    return None


def solve_any(lob, cap=2, budget=2_000_000):
    for rev in (False, True):
        try:
            p = solve(lob, cap, rev, budget)
        except TimeoutError:
            p = 'timeout'
        if p and p != 'timeout': return p
    return None


def plan_to_moves(lob, plan):
    """Concrete blocks (outer-to-inner lists of vertex names) and the move list, in the ORIGINAL hub
    numbering of lob."""
    if plan['reverse']:
        lob = LB.Lobster(lob.betas[::-1], lob.arms[::-1])
    L = lob.L
    J = lambda j: j
    ev = plan['events']
    dec = ev[-1][3]
    # line lists per side in order from the gap outward: (kind, j, cls, rho)
    rows, cols, word = [], [], []
    for e in ev:
        if e[0] == 'v': rows.append(e[1]); word.append('v')
        elif e[0] == 'h': cols.append(e[1]); word.append('h')
        else: rows.append(e[1]); cols.append(e[2])
    # concrete vertex for every line
    pools = {}
    for j in range(L):
        oj = J(j)
        pools[(j, 'O')] = [('a', oj, i) for i, s in enumerate(lob.arms[oj]) if s % 2 == 1]
        pools[(j, 'E')] = [('a', oj, i) for i, s in enumerate(lob.arms[oj]) if s % 2 == 0]
        pools[(j, 'Z')] = [('l', oj, t) for t in range(dec[j][1] if dec[j] else lob.betas[oj])]
    blocks_in = {j: [] for j in range(L)}       # inner-to-outer
    def concrete(lab):
        if lab[0] == 'beyond': return None, 0
        kind, j, cls, rho = lab
        if kind == 'H':
            return ('h', J(j)), lob.betas[J(j)] - dec[j][1]
        v = pools[(j, cls)].pop(0)
        blocks_in[j].append(v)
        dem = 0 if cls == 'Z' else lob.arms[v[1]][v[2]]
        return v, dem
    rowv = [concrete(l) + (l[-1] if l[0] != 'beyond' else 0,) for l in rows]
    colv = [concrete(l) + (l[-1] if l[0] != 'beyond' else 0,) for l in cols]
    # leftover block members (beyond the end): zero lines only
    for j in range(L):
        for cls in 'OE':
            if pools[(j, cls)]: raise ValueError('unused arms')
        blocks_in[j] += pools[(j, 'Z')]
    blocks = {J(j): blocks_in[j][::-1] for j in range(L)}
    # moves: excursions of a line are done just before leaving it
    moves = []
    ri = ci = 0
    def exc_row(i):
        v, dem, rho = rowv[i]
        return ['V-', 'V+'] * ((dem - rho) // 2)
    def exc_col(i):
        v, dem, rho = colv[i]
        return ['H-', 'H+'] * ((dem - rho) // 2)
    for w in word:
        if w == 'v':
            moves += exc_row(ri) + ['H-']; ri += 1
        else:
            moves += exc_col(ci) + ['V-']; ci += 1
    moves += exc_row(ri) + exc_col(ci)
    return lob, blocks, moves


def rand_lobster(N, R, mode='mixed'):
    """random leafy lobster with about N vertices."""
    while True:
        L = R.randint(1, max(1, N // 8))
        nb = R.randint(L, max(L, N // 3))             # skeleton size (hubs + arms)
        na = nb - L
        armhub = [R.randrange(L) for _ in range(na)]
        leaves = N - nb
        if leaves < nb: continue
        # composition of leaves into nb positive parts
        if mode == 'ones':
            cnt = [1] * nb
        elif mode == 'small':
            cnt = [R.choice([1, 1, 2, 3]) for _ in range(nb)]
        else:
            cuts = sorted(R.sample(range(1, leaves), nb - 1)); b = [0] + cuts + [leaves]
            cnt = [b[i + 1] - b[i] for i in range(nb)]
        betas = cnt[:L]; arms = [[] for _ in range(L)]
        for h, c in zip(armhub, cnt[L:]): arms[h].append(c)
        return LB.Lobster(betas, arms)


def run(N, count, seed, cap=2, mode='mixed', verbose=True):
    R = random.Random(seed)
    ok = bad = 0; fails = []
    for it in range(count):
        lob = rand_lobster(N, R, mode)
        plan = solve_any(lob, cap)
        if plan is None:
            bad += 1; fails.append(lob)
            if verbose: print('FAIL n=%d %r' % (lob.n(), lob))
            continue
        lob2, blocks, moves = plan_to_moves(lob, plan)
        P, lab, cnt = LB.replay(lob2, blocks, moves)
        st = LB.check_final(lob2, P, lab, cnt, blocks)
        if st != 'ok': raise SystemExit('REPLAY FAILED %s %r' % (st, lob))
        ok += 1
    print('N=%d mode=%s cap=%d: %d of %d built (replayed, Lemma IC checked every move)' % (N, mode, cap, ok, count))
    return fails


if __name__ == '__main__':
    N, count, seed = map(int, sys.argv[1:4])
    cap = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    mode = sys.argv[5] if len(sys.argv) > 5 else 'mixed'
    run(N, count, seed, cap, mode)
