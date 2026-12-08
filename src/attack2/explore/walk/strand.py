# Strand rule for spiders (one conveyor run, deterministic).
#   python3 strand.py check  TRIALS SEED     random spiders: condition W(r) vs. the actual build
#   python3 strand.py uniform                table of uniform spiders: least beta and the r used
# Spider: centre 0 with beta leaves; legs given as lists of leaf counts (leg vertex i has s_i leaves).
import sys, random
from walk import build

def make(beta, legs):
    adj = {0: []}; nxt = [1]; order = {}
    def add(a):
        b = nxt[0]; nxt[0] += 1; adj[b] = []; adj[a].append(b); adj[b].append(a); return b
    for _ in range(beta): add(0)
    for j, leg in enumerate(legs):
        p = 0
        for i, s in enumerate(leg):
            p = add(p); order[p] = (j, i)
            for _ in range(s): add(p)
    return adj, order

def slots(legs):
    """round robin, longer legs first (stable): list of child counts c_1..c_N."""
    L = sorted(legs, key=lambda l: -len(l))
    h = max(len(l) for l in L); c = []
    for depth in range(h):
        for leg in L:
            if depth < len(leg): c.append(leg[depth] + (1 if depth < len(leg) - 1 else 0))
    return L, c

def r_interval(beta, legs):
    """the set of r satisfying W(r) and the seed conditions (as an interval lo < r <= hi), or None."""
    k = len(legs)
    if k % 2 == 0: return None
    if max(map(len, legs)) - min(map(len, legs)) > 1: return None
    d = (k + 1) // 2
    L, c = slots(legs); N = len(c)
    C = [None] + c                                    # 1-based
    lo = 0; hi = (beta + k + 1) // 2                  # beta + k >= 2r - 1
    lo = max(lo, sum(C[s] for s in range(2, k, 2)))   # even s < k
    lo = max(lo, sum(C[s] for s in range(1, k - 1, 2)))  # odd s < k-1
    for s in range(k + 1, N + 1):
        win = [C[s - k + 2 * j] for j in range(d)]
        lo = max(lo, sum(win[1:])); hi = min(hi, sum(win))
    return (lo, hi) if lo < hi else None

def strand_build(beta, legs, r):
    L, _ = slots(legs)
    adj, order = make(beta, L)
    prio = lambda info, v: (order[v][0], v)          # leg order = cyclic order of the round robin
    return build(adj, 0, len(adj[0]), r, prio)[0], adj

def check(T, seed):
    R = random.Random(seed); agree = 0; cond_ok = 0; built_ok = 0; bad = []
    for t in range(T):
        d = R.randint(2, 6); k = 2 * d - 1
        h = R.randint(1, 6); s0 = R.randint(1, 6); spread = R.choice([0, 1, 1, 2, s0])
        legs = []
        for j in range(k):
            ln = h + (1 if R.random() < 0.4 else 0)
            legs.append([R.randint(s0, s0 + spread) for _ in range(ln)])
        beta = R.randint(0, 2 * (d * (s0 + spread + 1)) + 2)
        iv = r_interval(beta, legs)
        if iv:
            cond_ok += 1
            res, adj = strand_build(beta, legs, iv[0] + 1)
            if res == 'ok': built_ok += 1
            else: bad.append((beta, legs, iv, res))
        else:
            # does the same rule work for some r anyway? (sharpness of W for this rule)
            L, _ = slots(legs); adj, order = make(beta, L)
            any_r = any(strand_build(beta, legs, r)[0] == 'ok' for r in range(2, (len(adj[0]) + 1) // 2 + 1)) \
                if k % 2 == 1 else False
            if any_r: bad.append(('built without W', beta, legs))
    print(f'{T} random spiders (k = 3..11 odd, leg lengths h or h+1, leaf counts in [s, s+spread]):')
    print(f'  W(r) holds for {cond_ok}; built (and replayed, Lemma IC) {built_ok}; disagreements {len(bad)}')
    for b in bad[:5]: print('  ', b)

def uniform():
    print('uniform spiders: k legs of h vertices, s leaves each; least beta with W(r), and that beta built?')
    for d in range(2, 6):
        k = 2 * d - 1
        for s in range(1, 6):
            row = []
            for h in (2, 3, 6):
                best = None
                for beta in range(0, 80):
                    iv = r_interval(beta, [[s] * h] * k)
                    if iv: best = (beta, iv[0] + 1); break
                if best:
                    res, _ = strand_build(best[0], [[s] * h] * k, best[1])
                    row.append(f'h={h}: beta>={best[0]} r={best[1]} {res}')
                else: row.append(f'h={h}: none')
            print(f'  k={k} s={s}:  ' + ';  '.join(row))

if __name__ == '__main__':
    if sys.argv[1] == 'check': check(int(sys.argv[2]), int(sys.argv[3]))
    else: uniform()
