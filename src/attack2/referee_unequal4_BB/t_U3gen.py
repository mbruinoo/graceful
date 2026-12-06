import json, random, glob
from collections import Counter
from mylib import check_placement
from t_seam_helpers import find_perm
rnd = random.Random(21)

def load(path):
    for line in open(path):
        d = json.loads(line); yield d

def build_general(J, A, stems, dealt_coords, m):
    """stems: list of (pathcoords c_1..c_A, [(same,coord)]); dealt_coords: list of (stem, coord on hub side)"""
    hub_top = (A % 2 == 1)
    def lab(side_top, c): return m - c if side_top else c
    edges = []
    for (path, lv) in stems:
        prev = 0
        for k, c in enumerate(path, start=1):
            top = (k % 2 == 1)
            cur = lab(top, c); edges.append((prev, cur)); prev = cur
        for (same, c) in lv:
            top = hub_top if same else (not hub_top)
            edges.append((prev, lab(top, c)))
    for (i, c) in dealt_coords:
        path = stems[i][0]
        hubl = lab(hub_top, path[-1])
        edges.append((hubl, lab(hub_top, c)))
    return edges

def run(path, maxJ=12, trials=6):
    ok = bad = 0; skipped = 0
    for d in load(path):
        J, A, q = d["J"], d["A"], d["q"]
        if J > maxJ: continue
        stems = [(c[0], [(sm, cc) for sm, cc in c[1]]) for c in d["core"]]
        hub_top = (A % 2 == 1)
        T = sum(1 for (p, lv) in stems for k in range(A) if k % 2 == 0) + sum(1 for (p, lv) in stems for sm, cc in lv if (sm == hub_top))
        # top path vertices: odd k (1-based) -> index 0,2,..
        s = sum(1 for (p, lv) in stems for sm, cc in lv if sm)
        base_m = J * (A + q)
        B = base_m - T
        beta = B if A % 2 == 0 else T - 1
        t = [p[-1] - (beta - s) for (p, lv) in stems]
        for _ in range(trials):
            # random d with DM-ness
            for _t in range(3000):
                dv = [rnd.randint(0, 3) for _ in range(J)]
                if sum(x * y for x, y in zip(dv, t)) != 0 or sum(dv) == 0: continue
                vals = [t[i] for i in range(J) for _ in range(dv[i])]
                res = find_perm(vals)
                if res: break
            else: skipped += 1; continue
            sg, pi = res
            dealt = []; idx = 0
            for i in range(J):
                for _ in range(dv[i]):
                    dealt.append((i, beta + pi[idx])); idx += 1
            D = sum(dv); m = base_m + D
            edges = build_general(J, A, stems, dealt, m)
            sizes = [q + x for x in dv]
            err = check_placement(J, sizes, edges, m, A=A)
            if err: bad += 1; print("U3 FAIL", path.split("/")[-1], J, A, q, dv, err)
            else: ok += 1
    return ok, bad, skipped

# sanity: d=0 reproduces the stored cores
for path in ["../explore/stems3/certs_A3.jsonl", "../explore/stems3/certs_A4.jsonl", "../explore/stems3/certs_A3q1.jsonl"]:
    print(path.split("/")[-1], run(path))
