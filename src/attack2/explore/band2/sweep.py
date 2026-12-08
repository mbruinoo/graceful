# Replay recipe.py (Lemma IC simulation) + bandlib.verify (independent greedy peel) on
# (a) every vector with k <= K, sizes <= S (as multisets; order of arms is irrelevant), beta = 1..B
# (b) random vectors at large k.
import sys, random, itertools, time
from recipe import simulate, plan
from bandlib import verify
def one(beta, sizes):
    try:
        R = simulate(sizes, beta)
        if R is None: return 'NO PLAN'
        return verify(*R, beta, sizes)
    except AssertionError as e: return 'FAIL ' + str(e)
mode = sys.argv[1]
if mode == 'all':
    K, S, B = map(int, sys.argv[2:5]); tot = {}
    for beta in range(0, B + 1):
        for k in range(1, K + 1):
            for sizes in itertools.combinations_with_replacement(range(1, S + 1), k):
                r = one(beta, list(sizes)); key = (beta, r); tot[key] = tot.get(key, 0) + 1
                if r != 'OK' and tot[key] <= 5: print('beta=%d sizes=%s: %s' % (beta, sizes, r))
    for key in sorted(tot): print('beta=%d %s: %d vectors' % (key[0], key[1], tot[key]))
else:
    random.seed(int(sys.argv[2])); ks = list(map(int, sys.argv[3].split(','))); S = int(sys.argv[4])
    trials = int(sys.argv[5]); betas = list(map(int, sys.argv[6].split(',')))
    for k in ks:
        for beta in betas:
            res = {}; t0 = time.time()
            for _ in range(trials):
                sizes = [random.randint(1, S) for _ in range(k)]
                r = one(beta, sizes); res[r] = res.get(r, 0) + 1
                if r != 'OK': print('  beta=%d sizes=%s: %s' % (beta, sizes, r))
            print('k=%d sizes<=%d beta=%d: %s (%.0fs)' % (k, S, beta, res, time.time() - t0), flush=True)
