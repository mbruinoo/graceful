# stretch5.py: bp4's stretch.py with options.  Search a linear family of reversal blocks solving the
# index problem (idx.py) at K0, K0+D, ..., K0+(steps-1)D simultaneously.
# usage: python3 stretch5.py K0 D steps nmax secs [obj=0|1] [workers]
import sys, json
from ortools.sat.python import cp_model
from idx import sets


def block_ok(part, s, v, n, Uset, Vset, Dset):
    for j in range(n):
        u = s + j; w = v + n - 1 - j
        if u not in Uset or w not in Vset[part] or (w - u) not in Dset[part]: return False
    return True


def candidates(K0, D, steps, nmax, incs=None, ninc=None):
    st_ = D // 2 if D >= 2 else 1
    if incs is None: incs = tuple(range(0, 4 * D + 1, st_))
    if ninc is None: ninc = tuple(range(0, 2 * D + 1, st_))
    Ks = [K0 + i * D for i in range(steps)]
    data = {}
    for K in Ks:
        U, Vo, Do, Ve, De = sets(K)
        data[K] = (set(U), {"o": set(Vo), "e": set(Ve)}, {"o": set(Do), "e": set(De)}, U, {"o": Vo, "e": Ve}, {"o": Do, "e": De})
    U0, V0, D0 = data[K0][0], data[K0][1], data[K0][2]
    fam = []
    for part in "oe":
        for s in sorted(U0):
            for v in sorted(V0[part]):
                for n in range(1, nmax + 1):
                    if not block_ok(part, s, v, n, U0, V0, D0): break
                    for a_s in incs:
                        for a_v in incs:
                            for a_n in (ninc if n > 1 else (0,)):
                                ok = True
                                for i, K in enumerate(Ks[1:], 1):
                                    if not block_ok(part, s + i * a_s, v + i * a_v, n + i * a_n, *data[K][:3]): ok = False; break
                                if ok: fam.append((part, s, v, n, a_s, a_v, a_n))
    return Ks, data, fam


def build_model(Ks, data, fam, obj):
    md = cp_model.CpModel()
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
    if obj: md.Minimize(sum(x))
    return md, x


def run(K0, D, steps, nmax, secs, obj=0, workers=4, fam=None):
    Ks, data, fam0 = candidates(K0, D, steps, nmax)
    fam = fam0 if fam is None else fam
    print("families", len(fam), flush=True)
    md, x = build_model(Ks, data, fam, obj)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None
    return sv.StatusName(st), [f for f, var in zip(fam, x) if sv.Value(var)]


if __name__ == "__main__":
    a = sys.argv
    K0, D, steps, nmax, secs = int(a[1]), int(a[2]), int(a[3]), int(a[4]), float(a[5])
    obj = int(a[6]) if len(a) > 6 else 0; workers = int(a[7]) if len(a) > 7 else 4
    st, sol = run(K0, D, steps, nmax, secs, obj, workers)
    print(K0, D, steps, st, len(sol) if sol else None, flush=True)
    if sol:
        for f in sorted(sol): print("  ", f)
        fn = f"stretch_{K0}_{D}_{steps}.json"
        json.dump(dict(kind=__import__('os').environ.get('BP5KIND', 'J3'), K0=K0, D=D, steps=steps, blocks=sol), open(fn, "w"))
        from prove import certify
        print("certify", certify([tuple(f) for f in sol], K0, D, __import__('os').environ.get('BP5KIND', 'J3')))
