"""stairdp.py -- Construction Z with a monotone rook walk (staircase + excursions), solved EXACTLY.

Grid: rows = left-stack hubs (index i), columns = right-stack hubs (index k), demand D = arms of
that hub.  A monotone rook walk from (p-1, q-1) to the zip start (-1, 0) [or (0, -1)] is a word in
'l' (k -> k-1: feed the row hub, L+) and 'd' (i -> i-1: feed the column hub, R0).  The run of a
line = number of letters spent on it; a line with demand D needs run <= D, run = D (mod 2); the
even rest D - run is spent in excursions (row: L0 L+ ; column: R+ R0) made while the walk stands
on it.  Every line is visited by a monotone path, so every excursion has a place.
The walk is assembled (phase 1 + staircase with excursions + zip) and replayed by gwalk.replay."""
import sys, os, random, time
from functools import lru_cache
sys.setrecursionlimit(100000)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gwalk as GW, rook


def solve_word(rowD, colD, end):
    """rowD[i] (None = not a hub row), colD[k].  end = (-1,0) or (0,-1).  Returns list of
    (letter, i, k) steps or None.  Exact DP."""
    p, q = len(rowD), len(colD)
    ei, ek = end
    # lines below the end are never visited: they must have nothing to feed
    if any(rowD[i] for i in range(0, max(0, ei))) or any(colD[k] for k in range(0, max(0, ek))):
        return None
    def ok(D, run): return (D is None and run == 0) or (D is not None and run <= D and (D - run) % 2 == 0)

    @lru_cache(maxsize=None)
    def go(i, k, hr, vr):
        # at (i,k): hr = letters already spent on row i, vr = on column k
        if (i, k) == (ei, ek):
            rD = rowD[i] if 0 <= i < p else 0
            cD = colD[k] if 0 <= k < q else 0
            if ok(rD if 0 <= i < p else None, hr) and ok(cD if 0 <= k < q else None, vr): return ()
            return None
        # 'l': feed row i, k -> k-1 (the column run of k is then complete)
        if 0 <= i < p and rowD[i] is not None and k - 1 >= ek and hr + 1 <= rowD[i]:
            cD = colD[k] if 0 <= k < q else None
            if ok(cD, vr):
                r = go(i, k - 1, hr + 1, 0)
                if r is not None: return (('l', i, k),) + r
        # 'd': feed column k, i -> i-1 (the row run of i is then complete)
        if 0 <= k < q and colD[k] is not None and i - 1 >= ei and vr + 1 <= colD[k]:
            rD = rowD[i] if 0 <= i < p else None
            if ok(rD, hr):
                r = go(i - 1, k, 0, vr + 1)
                if r is not None: return (('d', i, k),) + r
        return None
    res = go(p - 1, q - 1, 0, 0)
    go.cache_clear()
    return res


def assemble(rowD, colD, word, end):
    """moves of phase 2: the staircase with all excursions made at the first visit of each line."""
    p, q = len(rowD), len(colD)
    rem_r = list(rowD); rem_c = list(colD)
    for _, i, k in word:
        pass
    run_r = [0] * p; run_c = [0] * q
    for s, i, k in word:
        if s == 'l': run_r[i] += 1
        else: run_c[k] += 1
    exc_r = [((rowD[i] or 0) - run_r[i]) // 2 for i in range(p)]
    exc_c = [((colD[k] or 0) - run_c[k]) // 2 for k in range(q)]
    moves = []
    def visit(i, k):
        if 0 <= i < p and exc_r[i] > 0:
            moves.extend([('L', 0, 'arm1'), ('L', 1, 'arm1')] * exc_r[i]); exc_r[i] = 0
        if 0 <= k < q and exc_c[k] > 0:
            moves.extend([('R', 1, 'arm1'), ('R', 0, 'arm1')] * exc_c[k]); exc_c[k] = 0
    i, k = p - 1, q - 1
    visit(i, k)
    for s, i0, k0 in word:
        if s == 'l': moves.append(('L', 1, 'arm1')); k -= 1
        else: moves.append(('R', 0, 'arm1')); i -= 1
        visit(i, k)
    assert all(x == 0 for x in exc_r + exc_c)
    return moves


def construct(a):
    lob = rook.corona(a)
    for rev in (False, True):
        aa = a[::-1] if rev else a
        lb = rook.corona(aa); L = len(aa)
        for P in (0, 1):
            m1, left, right = rook.phase1(L, P)
            rowD = [aa[h] if isinstance(h, int) else None for h in left]
            colD = [aa[h] if isinstance(h, int) else None for h in right]
            if P: colD[0] = aa[0]          # H_0 still has its arms; its own leaf is done
            low = 1 if P else 0
            for end in ((low - 1, low), (low, low - 1)):
                w = solve_word(rowD, colD, end)
                if w is None: continue
                m2 = assemble(rowD, colD, w, end)
                nL = len(left) + sum(1 for mv in m2 if mv[1] == 1)
                nR = len(right) + sum(1 for mv in m2 if mv[1] == 0)
                l_due, r_due = nL - low, nR - low
                if end == (low - 1, low):
                    assert r_due == l_due + 1
                    z = [('R', 1, 'leaf'), ('L', 0, 'leaf')] * l_due + [('R', 1, 'leaf')]
                else:
                    assert l_due == r_due + 1
                    z = [('L', 0, 'leaf'), ('R', 1, 'leaf')] * r_due + [('L', 0, 'leaf')]
                moves = m1 + m2 + z
                GW.CUR[0] = lb
                GW.replay(lb, 'single', 0, moves)
                return rev, P, end, ''.join(s for s, _, _ in w)
    return None


if __name__ == '__main__':
    N, count, seed, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    R = random.Random(seed); ok = 0; t0 = time.time(); fails = []
    for _ in range(count):
        K = N // 2
        if mode == 'big':      # every hub 2..4 arms
            L = max(2, round(K / 4)); a = [R.randint(2, 4) for _ in range(L)]
        else:
            L = R.randint(2, max(2, K // 3)); a = [0] * L
            for _ in range(K - L): a[R.randrange(L)] += 1
        res = construct(a)
        ok += bool(res)
        if not res: fails.append(a)
        print('OK  ' if res else 'NONE', 'n=%d' % (2 * (len(a) + sum(a))), a, res[3] if res else ''); sys.stdout.flush()
    print('N=%d mode=%s: %d of %d (%.0fs)' % (N, mode, ok, count, time.time() - t0))
