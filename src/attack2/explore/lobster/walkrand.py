"""walkrand.py -- E3: random seeds + every gap + budgeted DFS over two-pointer walks.
Usage: python3 walkrand.py N COUNT SEED TRIES BUDGET"""
import sys, random, time
import lob as LB, stair, walkany as W

def rand_seed(lob, R):
    lb = LB.Lobster(lob.betas[::-1], lob.arms[::-1]) if R.random() < .5 else lob
    zs = [R.randint(0, b) for b in lb.betas]
    blocks = {}
    for j in range(lb.L):
        items = [('a', j, i) for i in range(len(lb.arms[j]))] + [('l', j, t) for t in range(zs[j])]
        R.shuffle(items); blocks[j] = items
    return lb, blocks, zs

def attempt(lob, R, tries, budget):
    for _ in range(tries):
        lb, blocks, zs = rand_seed(lob, R)
        P, lab, _ = LB.build_seed(lb, blocks); M = len(P)
        dem = [lb.arms[v[1]][v[2]] if v[0] == 'a' else (lb.betas[v[1]] - zs[v[1]] if v[0] == 'h' else 0) for v in lab]
        gaps = list(range(M + 2)); R.shuffle(gaps)
        for g0 in gaps:
            cross = sorted(b - a for a, b in P if a < g0 <= b); r0 = M + 1 - len(cross)
            dfs = W.find_walk(dem, g0, M, budget)
            try: res = dfs(g0 - r0, g0 + r0 - 1, tuple(dem), sum(dem))
            except TimeoutError: res = None
            if res is not None:
                Pf, labf, c = LB.replay(lb, blocks, res, gap=g0)
                assert LB.check_final(lb, Pf, labf, c, blocks) == 'ok'
                return g0, len(res)
    return None

if __name__ == '__main__':
    N, count, seed, tries, budget = map(int, sys.argv[1:6])
    R = random.Random(seed); ok = 0; t0 = time.time()
    for it in range(count):
        lob = stair.rand_lobster(N, R, sys.argv[6] if len(sys.argv) > 6 else 'mixed')
        res = attempt(lob, R, tries, budget)
        if res: ok += 1
        print(('OK  ' if res else 'NONE'), 'n=%d' % lob.n(), lob, res); sys.stdout.flush()
    print('N=%d: %d of %d found a walk (tries=%d budget=%d, %.0fs)' % (N, ok, count, tries, budget, time.time() - t0))
