"""sweep.py -- gwalk on random lobsters.
Usage: python3 sweep.py N COUNT SEED BUDGET MODE MOVES [file]
  MODE  = ones | small | mixed   (leaf counts, as ../lobster/stair.rand_lobster)
  MOVES = all | cross
If a file is given, lobsters are read from it instead (one (betas, arms) per line).
Seed = spine only; both directions; every gap.  Reports OK / NONE (exhaustive) / TIME (budget)."""
import sys, os, random, time, ast
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gwalk as GW
sys.path.insert(0, os.path.join(HERE, '..', 'lobster'))
import stair


import itertools
SEEDS = 'spine'


def seed_list(lb):
    if SEEDS == 'spine':
        yield GW.spine_blocks(lb); return
    # spine + k_j arms + z_j hub leaves on hub j, fewest seed vertices first
    opts = list(itertools.product(*[[(k, z) for k in range(len(a) + 1) for z in range(b + 1)]
                                    for a, b in zip(lb.arms, lb.betas)]))
    opts.sort(key=lambda o: sum(k + z for k, z in o))
    for o in opts:
        per = []
        for j in range(lb.L):
            k, z = o[j]
            ws = set(itertools.permutations('a' * k + 'l' * z))   # block order (arms are alike in demand only if equal size)
            lst = []
            for w in sorted(ws):
                ai = iter(range(k)); li = iter(range(z))
                lst.append([('a', j, next(ai)) if c == 'a' else ('l', j, next(li)) for c in w])
            per.append(lst)
        for ch in itertools.product(*per):
            yield dict(enumerate(ch))


def rand_lob(N, R, mode):
    """'ones': every skeleton vertex has exactly one leaf, n = N exactly (N even): skeleton of N/2
    vertices = L hubs (path) + arms hung on random hubs.  Otherwise ../lobster/stair.rand_lobster."""
    if mode != 'ones': return stair.rand_lobster(N, R, mode)
    K = N // 2
    L = R.randint(2, max(2, K // 3))
    arms = [[] for _ in range(L)]
    for _ in range(K - L): arms[R.randrange(L)].append(1)
    return GW.LB.Lobster([1] * L, arms)


def attempt(lob, budget):
    timed = False
    for blocks0 in [None]:
      for rev in (False, True):
       lb = GW.LB.Lobster(lob.betas[::-1], lob.arms[::-1]) if rev else lob
       for blocks in seed_list(lb):
        P, lab, codes = GW.seed_codes(lb, blocks)
        for g in range(len(P) + 2):
            r = GW.gap_r(P, g)
            try:
                res = GW.search(codes, g, r, budget)
            except GW.Timeout:
                timed = True; continue
            if res:
                GW.replay(lb, blocks, g, res)
                return 'OK', (rev, g, res, blocks)
    return ('TIME' if timed else 'NONE'), None


if __name__ == '__main__':
    N, count, seed, budget = map(int, sys.argv[1:5])
    mode, moves = sys.argv[5], sys.argv[6]
    if moves == 'cross': GW.MOVES = set(GW.CROSS)
    SEEDS = os.environ.get('SEEDS', 'spine')
    if len(sys.argv) > 7:
        lobs = [GW.LB.Lobster(*ast.literal_eval(l)) for l in open(sys.argv[7]) if l.strip()]
    else:
        R = random.Random(seed)
        lobs = [rand_lob(N, R, mode) for _ in range(count)]
    tally = {}; t0 = time.time()
    for lob in lobs:
        st, info = attempt(lob, budget)
        tally[st] = tally.get(st, 0) + 1
        extra = ''
        if info:
            rev, g, res, blocks = info
            nd = sum(1 for s, k, _ in res if (s, k) not in GW.CROSS)
            extra = 'rev=%d gap=%d deep=%d/%d seed+%d' % (rev, g, nd, len(res), sum(len(v) for v in blocks.values()))
        print(st, 'n=%d' % lob.n(), lob, extra); sys.stdout.flush()
    print('N=%d mode=%s moves=%s budget=%d: %s (%.0fs)' % (N, mode, moves, budget, tally, time.time() - t0))
