# CP-SAT search for a band placement of D(beta; sizes) satisfying graceful + (i) + (ii) + chain.
# Usage: python3 bandsat.py beta "s1 s2 ..." [p|-] [timeout]
import sys, time
from ortools.sat.python import cp_model
from bandlib import criterion, labelling, verify

def build(sizes, beta, p, symmetric=False):
    k = len(sizes); N = sum(sizes); q = beta + k - p
    M = cp_model.CpModel()
    D = [('B', b) for b in range(1, p + 1)] + [('T', t) for t in range(1, q + 1)]
    def lam(i, d): return i - d[1] if d[0] == 'B' else N + d[1] - p - i
    x = {}
    for i in range(1, N + 1):
        for d in D:
            if 1 <= lam(i, d) <= N: x[i, d] = M.NewBoolVar('')
    for i in range(1, N + 1): M.AddExactlyOne([x[i, d] for d in D if (i, d) in x])
    byl = {}
    for (i, d), v in x.items(): byl.setdefault(lam(i, d), []).append(v)
    for l in range(1, N + 1): M.AddExactlyOne(byl.get(l, []))
    vals = sorted(set(sizes) | {0}); mult = {v: sizes.count(v) for v in vals}; mult[0] = beta
    Z = {}
    for d in D:
        for v in vals:
            if mult[v] > 0: Z[d, v] = M.NewBoolVar('')
        M.AddExactlyOne([Z[d, v] for v in vals if (d, v) in Z])
        M.Add(sum(x[i, d] for i in range(1, N + 1) if (i, d) in x) == sum(v * Z[d, v] for v in vals if (d, v) in Z))
    for v in vals:
        if mult[v] > 0: M.Add(sum(Z[d, v] for d in D) == mult[v])
    # (i) and (ii): pairwise forbids
    for i in range(1, N + 1):
        for g in range(1, max(p, q) + 1):
            j = i + g
            if j > N: break
            for b in range(1, p + 1):
                for b2 in range(b + g, p + 1):
                    if (i, ('B', b)) in x and (j, ('B', b2)) in x:
                        M.AddBoolOr([x[i, ('B', b)].Not(), x[j, ('B', b2)].Not()])
            for t in range(1, q + 1):
                for t2 in range(t + g, q + 1):
                    if (i, ('T', t)) in x and (j, ('T', t2)) in x:
                        M.AddBoolOr([x[i, ('T', t)].Not(), x[j, ('T', t2)].Not()])
    # chain
    isB = [None] + [sum(x[i, d] for d in D if d[0] == 'B' and (i, d) in x) for i in range(1, N + 1)]
    isBv = [None]
    for i in range(1, N + 1):
        v = M.NewBoolVar(''); M.Add(v == isB[i]); isBv.append(v)
    nB = M.NewIntVar(0, N, ''); M.Add(nB == sum(isBv[1:]))
    pref = [0]
    for i in range(1, N + 1):
        v = M.NewIntVar(0, N, ''); M.Add(v == pref[-1] + isBv[i]); pref.append(v)
    lo = [None]; hi = [None]; em = [None]
    for i in range(1, N + 1):
        A = M.NewIntVar(-N, 2 * N, ''); L = M.NewIntVar(-2 * N, 2 * N, '')
        M.Add(A == (i - 1) - pref[i - 1])
        M.Add(L == N - sum(lam(i, d) * x[i, d] for d in D if (i, d) in x) - nB + pref[i])
        l_ = M.NewIntVar(-2 * N, 2 * N, ''); h_ = M.NewIntVar(-2 * N, 2 * N, '')
        M.AddMinEquality(l_, [A, L]); M.AddMaxEquality(h_, [A, L])
        e = M.NewBoolVar(''); M.Add(A == L).OnlyEnforceIf(e); M.Add(A != L).OnlyEnforceIf(e.Not())
        lo.append(l_); hi.append(h_); em.append(e)
    for i in range(1, N + 1):
        for j in range(i + 1, N + 1):
            o = M.NewBoolVar('')
            en = [isBv[i], isBv[j], em[i].Not(), em[j].Not()]
            M.Add(lo[i] <= lo[j]).OnlyEnforceIf(en + [o]); M.Add(hi[j] <= hi[i]).OnlyEnforceIf(en + [o])
            M.Add(lo[j] <= lo[i]).OnlyEnforceIf(en + [o.Not()]); M.Add(hi[i] <= hi[j]).OnlyEnforceIf(en + [o.Not()])
    return M, x, Z, D, lam, N, q

def run(sizes, beta, p, timeout=60.0, workers=4, seed=0):
    M, x, Z, D, lam, N, q = build(sizes, beta, p)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = timeout
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    st = S.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return ('INFEASIBLE' if st == cp_model.INFEASIBLE else 'UNKNOWN'), None, S.WallTime()
    # decode: give each diagonal an arm id with the right size
    cnt = {d: sum(1 for i in range(1, N + 1) if (i, d) in x and S.Value(x[i, d])) for d in D}
    pool = {}
    for a, s in enumerate(sizes): pool.setdefault(s, []).append(a)
    arm = {}
    for d in D:
        arm[d] = pool[cnt[d]].pop() if cnt[d] > 0 else None
    bot = [arm[('B', b)] for b in range(1, p + 1)]; top = [arm[('T', t)] for t in range(1, q + 1)]
    word = [arm[d] for i in range(1, N + 1) for d in D if (i, d) in x and S.Value(x[i, d])]
    return 'FOUND', (p, q, bot, top, word), S.WallTime()

def show(P, sizes):
    p, q, bot, top, word = P
    f = lambda a: '.' if a is None else str(sizes[a])
    tag = {}
    for b, a in enumerate(bot, 1):
        if a is not None: tag[a] = 'B%d' % b
    for t, a in enumerate(top, 1):
        if a is not None: tag[a] = 'T%d' % t
    return 'bot[%s] top[%s] word: %s' % (''.join(f(a) for a in bot), ''.join(f(a) for a in top),
                                         ' '.join(tag[a] for a in word))

if __name__ == '__main__':
    beta = int(sys.argv[1]); sizes = list(map(int, sys.argv[2].split()))
    k = len(sizes)
    ps = [int(sys.argv[3])] if len(sys.argv) > 3 and sys.argv[3] != '-' else range(0, beta + k + 1)
    to = float(sys.argv[4]) if len(sys.argv) > 4 else 60
    for p in ps:
        st, P, t = run(sizes, beta, p, to)
        line = 'beta=%d sizes=%s p=%d: %s %.1fs' % (beta, ''.join(map(str, sizes)), p, st, t)
        if P:
            line += ' crit=%s verify=%s\n   %s' % (criterion(*P), verify(*labelling(*P), beta, sizes), show(P, sizes))
        print(line, flush=True)
