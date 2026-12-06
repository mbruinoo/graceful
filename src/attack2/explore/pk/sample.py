# sample.py K BMAX NSEEDS SECS -- random solutions of P(K) with at most BMAX blocks; report which types extend.
import sys, random, pickle
from ortools.sat.python import cp_model
sys.path.insert(0, '../a4even'); import resP
import typefit
def sample(k, bmax, seed, secs):
    hubs, need, leaves, Ls = resP.data(k)
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in hubs for f in leaves if abs(h-f) in Ls}
    for h in hubs: md.Add(sum(x[h, f] for f in leaves if (h, f) in x) == need[h])
    for f in leaves: md.AddExactlyOne(x[h, f] for h in hubs if (h, f) in x)
    for l in Ls: md.AddExactlyOne(x[e] for e in x if abs(e[0]-e[1]) == l)
    reg = []
    for (h, f) in x:
        if (h+1, f-1) in x:
            b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h+1, f-1]); reg.append(b)
    md.Add(sum(reg) >= len(Ls) - bmax)
    rnd = random.Random(seed)
    md.Maximize(sum(rnd.randint(0, 20) * v for v in x.values()))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4; s.parameters.random_seed = seed
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return sorted(e for e, v in x.items() if s.Value(v))
if __name__ == "__main__":
    k, bmax, ns, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    found = []
    for seed in range(ns):
        P = sample(k, bmax, seed, secs)
        if P is None: print(seed, 'none', flush=True); continue
        r = typefit.fit(k, P)
        print(seed, r[0] if r else 'tilefail', len(typefit.blocks(P)), flush=True)
        if r and r[0] == 'family': found.append((k, P))
    pickle.dump(found, open('/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/fam_%d_%d.pkl' % (k, bmax), 'wb'))
