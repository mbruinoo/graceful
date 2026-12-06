# stretch.py: look for a solution of the index problem (idx.py) made of reversal blocks whose
# end points move linearly with K: solve K0, K0+D, K0+2D, ... together; a block (part, s, v, n) at K0
# becomes (part, s + i*as, v + i*av, n + i*an) at K0 + i*D, with the same (as, av, an) at every step.
#   reversal block: u = s+j -> v+n-1-j  (j = 0..n-1), displacement v-s+n-1-2j.
import sys, json, itertools
from ortools.sat.python import cp_model
from idx import sets


def block_ok(K, part, s, v, n, Uset, Vset, Dset):
    for j in range(n):
        u = s + j; w = v + n - 1 - j
        if u not in Uset or w not in Vset[part] or (w - u) not in Dset[part]: return False
    return True


def run(K0, D, steps, nmax, secs, incs=(0, 2, 4, 6, 8, 10, 12, 14, 16), ninc=(0, 2, 4, 6, 8), workers=4):
    Ks = [K0 + i * D for i in range(steps)]
    data = {}
    for K in Ks:
        U, Vo, Do, Ve, De = sets(K)
        data[K] = (set(U), {"o": set(Vo), "e": set(Ve)}, {"o": set(Do), "e": set(De)}, U, {"o": Vo, "e": Ve}, {"o": Do, "e": De})
    md = cp_model.CpModel()
    U0, V0, D0 = data[K0][0], data[K0][1], data[K0][2]
    fam = []
    for part in "oe":
        for s in sorted(U0):
            for v in sorted(V0[part]):
                for n in range(1, nmax + 1):
                    if not block_ok(K0, part, s, v, n, U0, V0, D0): continue
                    for a_s in incs:
                        for a_v in incs:
                            for a_n in (ninc if n > 1 else (0,)):
                                ok = True
                                for i, K in enumerate(Ks[1:], 1):
                                    Us, Vs, Ds = data[K][0], data[K][1], data[K][2]
                                    if not block_ok(K, part, s + i * a_s, v + i * a_v, n + i * a_n, Us, Vs, Ds): ok = False; break
                                if ok: fam.append((part, s, v, n, a_s, a_v, a_n))
    print("families", len(fam), flush=True)
    x = [md.NewBoolVar("") for _ in fam]
    for i, K in enumerate(Ks):
        Uset, Vset, Dset, U, V, Dl = data[K]
        cu = {u: [] for u in U}; cv = {(p, w): [] for p in "oe" for w in V[p]}; cd = {(p, d): [] for p in "oe" for d in Dl[p]}
        for f, var in zip(fam, x):
            part, s, v, n, a_s, a_v, a_n = f
            s_, v_, n_ = s + i * a_s, v + i * a_v, n + i * a_n
            for j in range(n_):
                u = s_ + j; w = v_ + n_ - 1 - j
                cu[u].append(var); cv[part, w].append(var); cd[part, w - u].append(var)
        for d in (cu, cv, cd):
            for key, lst in d.items(): md.AddExactlyOne(lst)
    md.Minimize(sum(x))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None
    return sv.StatusName(st), [f for f, var in zip(fam, x) if sv.Value(var)]


if __name__ == "__main__":
    K0, D, steps, nmax, secs = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]))
    st, sol = run(K0, D, steps, nmax, secs)
    print(K0, D, steps, st, len(sol) if sol else None)
    if sol:
        for f in sorted(sol): print("  ", f)
        json.dump(dict(K0=K0, D=D, steps=steps, blocks=sol), open(f"stretch_{K0}_{D}_{steps}.json", "w"))
