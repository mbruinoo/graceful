"""single.py -- seed = one vertex (H_0 at an end of the spine); ONE walk creates the whole tree
(gwalk.search over all moves).  Usage: python3 single.py N COUNT SEED BUDGET [file]
Random coronas of caterpillars as in rook.py; every found walk replayed (gwalk.replay)."""
import sys, os, random, time, ast
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gwalk as GW, rook

def attempt(lob, budget):
    timed = False
    for rev in (False, True):
        lb = GW.LB.Lobster(lob.betas[::-1], lob.arms[::-1]) if rev else lob
        P, lab, codes = GW.seed_single(lb)
        for g in (0, 1):
            try: res = GW.search(codes, g, 1, budget)
            except GW.Timeout: timed = True; continue
            if res:
                GW.CUR[0] = lb
                GW.replay(lb, 'single', g, res)
                return 'OK', (rev, g, res)
    return ('TIME' if timed else 'NONE'), None

if __name__ == '__main__':
    N, count, seed, budget = map(int, sys.argv[1:5])
    if len(sys.argv) > 5:
        lobs = [GW.LB.Lobster(*ast.literal_eval(l)) for l in open(sys.argv[5]) if l.strip()]
    else:
        R = random.Random(seed); lobs = []
        for _ in range(count):
            K = N // 2; L = R.randint(2, max(2, K // 3)); a = [0] * L
            for _ in range(K - L): a[R.randrange(L)] += 1
            lobs.append(rook.corona(a))
    tally = {}; t0 = time.time()
    for lob in lobs:
        st, info = attempt(lob, budget)
        tally[st] = tally.get(st, 0) + 1
        print(st, 'n=%d' % lob.n(), [len(a) for a in lob.arms], ('gap %d: %s' % (info[1], GW.fmt(info[2]))) if info else ''); sys.stdout.flush()
    print('N=%d single seed budget=%d: %s (%.0fs)' % (N, budget, tally, time.time() - t0))
