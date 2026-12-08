"""rook.py -- Construction Z for coronas of caterpillars (and, with general demands, leafy lobsters
whose arms and hubs have exactly one leaf still due at the zip).

Target: hubs H_0..H_{L-1} (path), hub j with beta_j = 1 own leaf and a_j arms, every arm with 1 leaf.
Seed: the single vertex H_0, gap 0 (left stack empty, right stack [H_0], r = 1).

Two-stack picture (EXPECTED.txt): left stack = labels 0..g-1, right stack = labels m..g, receivers
at depth r on both; i = |left| - r, k = |right| - r are the receivers' stack indices (0 = bottom).
   L0: feed left receiver, push on right, k += 1     L+: feed left, push on left, k -= 1 (r+1)
   R+: feed right receiver, push on left, i += 1     R0: feed right, push on right, i -= 1 (r+1)

Phase 1 (r = 1): optionally feed H_0's own leaf first (P = 1, the parity leaf, it sits at the bottom
         of the left stack); then create H_1, H_2, ... : R+ when the right receiver is the last hub,
         L0 when the left one is (each new hub lands on top and becomes the receiver at once).
Phase 2: rook walk on the hub region: feed hub arms only (every push is an arm, landing on a top);
         end at a zip start.
Phase 3: zip (R+ L0)^l R+ from (lowL - 1, lowR), or (L0 R+)^l L0 from (lowL, lowR - 1): every
         element at or above lowL / lowR has exactly one feed due (hubs: own leaf; arms: their leaf).
Every assembled walk is replayed literally by gwalk.replay (Lemma IC from scratch, isomorphism).
"""
import sys, os
sys.setrecursionlimit(1000000)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gwalk as GW


def phase1(L, P, c=None):
    """returns moves, left stack, right stack (hub ids; 'leaf'; 'arm' = passive arm).
    Z': hub H_j first pushes c[j] of its arms onto the opposite stack, then H_{j+1}."""
    c = c or [0] * L
    moves = []
    left, right = [], [0]
    if P:
        moves.append(('R', 1, 'leaf')); left.append('leaf')
    onB = True                      # the last created hub is the right receiver
    for j in range(L):
        for _ in range(c[j]):
            if onB: moves.append(('R', 1, 'arm1')); left.append('arm')
            else: moves.append(('L', 0, 'arm1')); right.append('arm')
        if j + 1 == L: break
        if onB:
            moves.append(('R', 1, 'hub%d' % (j + 1))); left.append(j + 1); onB = False
        else:
            moves.append(('L', 0, 'hub%d' % (j + 1))); right.append(j + 1); onB = True
    return moves, left, right


def rook(lefthubs, righthubs, dem, lowL, lowR, budget=10 ** 6, monotone=False):
    """exact DFS for the phase-2 rook walk.  dem: hub -> arms to create.  Returns move list."""
    nL0, nR0 = len(lefthubs), len(righthubs)
    total = sum(dem.values())
    hubs = sorted(dem)
    idx = {h: n for n, h in enumerate(hubs)}
    start_i, start_k = nL0 - 1, nR0 - 1
    failed = set(); cnt = [0]
    def hub_at(side, x):
        lst = lefthubs if side == 'L' else righthubs
        if 0 <= x < len(lst) and isinstance(lst[x], int): return lst[x]
        return None
    def dfs(i, k, rem, left):
        cnt[0] += 1
        if cnt[0] > budget: raise GW.Timeout
        if left == 0:
            if (i, k) == (lowL - 1, lowR): return [('zipR',)]
            if (i, k) == (lowL, lowR - 1): return [('zipL',)]
            return None
        key = (i, k, rem)
        if key in failed: return None
        h = hub_at('L', i)
        if h is not None and rem[idx[h]] > 0:
            r2 = rem[:idx[h]] + (rem[idx[h]] - 1,) + rem[idx[h] + 1:]
            for st, dk in ((1, -1), (0, 1)):          # L+ : k-1 ; L0 : k+1
                if monotone and dk > 0: continue
                if -2 <= k + dk <= nR0 + 1:
                    res = dfs(i, k + dk, r2, left - 1)
                    if res is not None: return [('L', st, 'arm1')] + res
        h = hub_at('R', k)
        if h is not None and rem[idx[h]] > 0:
            r2 = rem[:idx[h]] + (rem[idx[h]] - 1,) + rem[idx[h] + 1:]
            for st, di in ((0, -1), (1, 1)):          # R0 : i-1 ; R+ : i+1
                if monotone and di > 0: continue
                if -2 <= i + di <= nL0 + 1:
                    res = dfs(i + di, k, r2, left - 1)
                    if res is not None: return [('R', st, 'arm1')] + res
        failed.add(key)
        return None
    return dfs(start_i, start_k, tuple(dem[h] for h in hubs), total)


def construct(lob, budget=10 ** 6, monotone=False, cs=None):
    """lob: every beta_j = 1, every arm size 1.  Tries P = 0, 1 and both spine directions;
    cs(lb) yields phase-1 arm vectors c (default: c = 0, i.e. Z)."""
    for rev in (False, True):
        lb = GW.LB.Lobster(lob.betas[::-1], lob.arms[::-1]) if rev else lob
        L = lb.L
        for P in (0, 1):
          for c in (cs(lb) if cs else [[0] * L]):
            m1, left, right = phase1(L, P, c)
            dem = {j: len(lb.arms[j]) - c[j] for j in range(L)}
            lowL = 1 if P else 0
            lowR = 1 if P else 0           # H_0 (right bottom) has no feed left when P = 1
            try:
                rw = rook(left, right, dem, lowL, lowR, budget, monotone)
            except GW.Timeout:
                rw = 'T'
            if rw is None or rw == 'T': continue
            # count the elements due at the zip to build phase 3
            nL = len(left) + sum(1 for mv in rw[:-1] if (mv[0], mv[1]) in (('L', 1), ('R', 1)))
            nR = len(right) + sum(1 for mv in rw[:-1] if (mv[0], mv[1]) in (('L', 0), ('R', 0)))
            l_due, r_due = nL - lowL, nR - lowR
            if rw[-1][0] == 'zipR':
                assert r_due == l_due + 1
                zip_ = [('R', 1, 'leaf'), ('L', 0, 'leaf')] * l_due + [('R', 1, 'leaf')]
            else:
                assert l_due == r_due + 1
                zip_ = [('L', 0, 'leaf'), ('R', 1, 'leaf')] * r_due + [('L', 0, 'leaf')]
            moves = m1 + rw[:-1] + zip_
            GW.CUR[0] = lb
            GW.replay(lb, 'single', 0, moves)          # Lemma IC from scratch + isomorphism
            return lb, P, moves, len(m1), len(rw) - 1, c
    return None


def corona(arms_counts):
    return GW.LB.Lobster([1] * len(arms_counts), [[1] * a for a in arms_counts])


if __name__ == '__main__':
    import random, time
    N, count, seed = map(int, sys.argv[1:4])
    mono = 'mono' in sys.argv[4:]
    TRIES = int(os.environ.get('TRIES', '0'))
    BUD = int(os.environ.get('BUD', '1000000'))
    def cs(lb):
        yield [0] * lb.L
        RR = random.Random(len(lb.arms))
        for _ in range(TRIES):
            yield [RR.randint(0, len(a)) for a in lb.arms]
    R = random.Random(seed); ok = 0; t0 = time.time(); fails = []
    for it in range(count):
        K = N // 2
        L = R.randint(2, max(2, K // 3))
        a = [0] * L
        for _ in range(K - L): a[R.randrange(L)] += 1
        res = construct(corona(a), budget=BUD, monotone=mono, cs=cs)
        if res: ok += 1
        else: fails.append(a)
        print('OK  ' if res else 'NONE', 'n=%d L=%d arms=%s' % (2 * K, L, a)); sys.stdout.flush()
    print('N=%d%s: %d of %d (%.0fs)' % (N, ' mono' if mono else '', ok, count, time.time() - t0))
