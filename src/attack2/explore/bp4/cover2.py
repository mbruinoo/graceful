# cover2.py: no fixed frame.  Exact cover of the B0 bottom by
#   * domino blocks (shuffles / mirrors of m >= 2 consecutive aligned source dominoes),
#   * single pairs (b, l, t) of any gap (b in B0 \ {3}, l a leaf), and Q (single cell, shift 1),
# minimising the number of blocks (singles count 1 each).
import sys, json
from ortools.sat.python import cp_model
from cover import perms


def solve(k, mmax, secs, workers=4, Gmax=None, hint=None):
    J = 2 * k + 1; N = 2 * J
    F = [t for t in range(-k, k + 1) if t not in (0, 1)]; Fs = set(F)
    src = [x for x in range(1, N + 1) if x not in (3, 4, 5)]
    tgt = [x for x in range(0, N + 1) if x not in (1, 3, 4, 5)]
    mins = [1, 6] + list(range(7, N, 2)); leaves = [2] + list(range(8, N + 1, 2))
    T = set(tgt)
    md = cp_model.CpModel()
    cs = {x: [] for x in src}; ct = {x: [] for x in tgt}; cf = {t: [] for t in F}
    cands = []; v = []
    def add(c, scells, tcells, shs):
        x = md.NewBoolVar(""); cands.append(c); v.append(x)
        for a in scells: cs[a].append(x)
        for a in tcells: ct[a].append(x)
        for t in shs: cf[t].append(x)
    # Q
    for q in range(7, N, 2):
        if q + 1 in T: add(("Q", q), [q], [q + 1], [])
    # singles
    for b in mins:
        for l in leaves:
            if l <= b or (Gmax and l - b > Gmax and b not in (1, 6)): continue
            for t in F:
                if b + t in T and l + t in T: add(("P", b, l, t), [b, l], [b + t, l + t], [t])
    # domino blocks m >= 2
    for m in range(2, mmax + 1):
        P = perms(m)
        for s in range(7, N, 2):
            if s + 2 * m - 1 > N: break
            for y in range(0, N):
                if any(y + 2 * j not in T or y + 2 * j + 1 not in T for j in range(m)): continue
                for name, sg in P.items():
                    shs = [y - s + 2 * (sg[p] - p) for p in range(m)]
                    if all(t in Fs for t in shs):
                        add(("B", name, s, y, m, tuple(shs)), [s + i for i in range(2 * m)],
                            [y + 2 * sg[p] + e for p in range(m) for e in (0, 1)], shs)
    for d in (cs, ct, cf):
        for key, lst in d.items(): md.AddExactlyOne(lst)
    md.Minimize(sum(v))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None, len(cands)
    return sv.StatusName(st), [cands[i] for i in range(len(cands)) if sv.Value(v[i])], len(cands)


if __name__ == "__main__":
    k = int(sys.argv[1]); mmax = int(sys.argv[2]); secs = float(sys.argv[3])
    G = int(sys.argv[4]) if len(sys.argv) > 4 else None
    st, bl, nc = solve(k, mmax, secs, Gmax=G)
    print("k", k, st, "cands", nc, "blocks", len(bl) if bl else None, flush=True)
    if bl:
        for b in sorted(bl, key=lambda b: b[1] if b[0] != "B" else b[2]): print("  ", b)
        json.dump(dict(k=k, blocks=bl), open(f"cover2_{k}.json", "w"))
