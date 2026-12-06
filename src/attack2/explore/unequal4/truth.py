# truth.py -- does S(J,4,(M_1..M_J)) have a growth placement with the centre at 0?  CP-SAT on the whole tree
# (labels 0..m bijective, lengths 1..m bijective, centre labelled 0, lengths strictly decrease away from the
# centre: Theorem 7 rooted at label 0).  Every feasible answer is re-checked with lib.check (direct growth
# simulation).  Usage: python3 truth.py J maxsize [minsize] [secs]  -> appends JSON lines to truth.jsonl
import sys, json, time
from itertools import combinations_with_replacement as cwr
from ortools.sat.python import cp_model
from lib import check
A = 4
import os
OUT = os.environ.get("TRUTH_OUT", "truth.jsonl")
def solve(J, sizes, secs=120):
    m = J * A + sum(sizes)
    md = cp_model.CpModel()
    V = lambda: md.NewIntVar(1, m, "")
    edges = []                     # (u, v, parent_edge_index or None)
    stems = []
    for i, M in enumerate(sizes):
        w = [V() for _ in range(A)]
        e_prev = None
        prev = 0
        for x in w:
            edges.append((prev, x, e_prev)); e_prev = len(edges) - 1; prev = x
        lv = [V() for _ in range(M)]
        for f in lv: edges.append((w[-1], f, e_prev))
        for a, b in zip(lv, lv[1:]): md.Add(a < b)
        stems.append((w, lv))
    labs = [x for w, lv in stems for x in w + lv]
    md.AddAllDifferent(labs)
    L = []
    for u, v, pe in edges:
        l = md.NewIntVar(1, m, "")
        if isinstance(u, int): md.Add(l == v - u)
        else: md.AddAbsEquality(l, u - v)
        L.append(l)
    md.AddAllDifferent(L)
    for k, (u, v, pe) in enumerate(edges):
        if pe is not None: md.Add(L[pe] > L[k])
    for i in range(J - 1):                     # equal sizes: order the stems
        if sizes[i] == sizes[i + 1]: md.Add(stems[i][0][0] < stems[i + 1][0][0])
    so = cp_model.CpSolver(); so.parameters.max_time_in_seconds = secs; so.parameters.num_workers = 4
    r = so.Solve(md)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        val = lambda x: x if isinstance(x, int) else so.Value(x)
        E = [(val(u), val(v)) for u, v, pe in edges]
        res = check(J, A, list(sizes), m, E)
        assert res is True, res
        return "yes", [[val(x) for x in w + lv] for w, lv in stems]
    return ("no" if r == cp_model.INFEASIBLE else "timeout"), None
if __name__ == "__main__":
    J, hi = int(sys.argv[1]), int(sys.argv[2])
    lo = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    secs = float(sys.argv[4]) if len(sys.argv) > 4 else 120
    done = set()
    try:
        for l in open(OUT):
            r = json.loads(l)
            if r["status"] != "timeout": done.add((r["J"], tuple(r["sizes"])))
    except FileNotFoundError: pass
    for sz in cwr(range(hi, lo - 1, -1), J):
        if (J, sz) in done: continue
        t0 = time.time(); st, E = solve(J, list(sz), secs)
        rec = {"J": J, "sizes": list(sz), "status": st, "secs": round(time.time() - t0, 1)}
        if E: rec["stems"] = E
        with open(OUT, "a") as f: f.write(json.dumps(rec) + "\n")
        print(J, sz, st, rec["secs"], flush=True)
