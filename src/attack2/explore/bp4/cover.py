# cover.py: with the frame of frame.py fixed, cover the domino part by as few "shuffle blocks" as
# possible (exact cover of source slots, target slots and shifts, CP-SAT).
#   block = (type, s, y, m): source dominoes s+2p, targets y+2 sigma(p), shift y-s+2(sigma(p)-p).
import sys, json, time
from ortools.sat.python import cp_model


def perms(m):
    out = {}
    if m == 1: out["one"] = [0]; return out
    if m % 2 == 1:
        sh = [(2 * p) % m for p in range(m)]
        out["sh"] = sh
        inv = [0] * m
        for p, q in enumerate(sh): inv[q] = p
        out["ish"] = inv
    else:
        n = m // 2
        ins = [2 * p + 1 if p < n else 2 * (p - n) for p in range(m)]
        out["in"] = ins
        inv = [0] * m
        for p, q in enumerate(ins): inv[q] = p
        out["iin"] = inv
    out["mir"] = [m - 1 - p for p in range(m)]
    for key in list(out):
        if key in ("mir", "one"): continue
        s = out[key]; out[key + "R"] = [m - 1 - s[m - 1 - p] for p in range(m)]
    # keep only those with distinct displacements
    import os
    allowed = os.environ.get("TYPES")
    if allowed: out = {k: v for k, v in out.items() if k in allowed.split(",")}
    return {k: v for k, v in out.items() if len({v[p] - p for p in range(m)}) == m}


def frame_data(k):
    N = 4 * k + 2; Q = 3 * k + 4
    frame = [(6, 8, -6), (7, k + 7, k - 5), (k + 6, Q + 1, -(k - 4))]
    F = [t for t in range(-k, k + 1) if t not in (0, 1)]
    Fr = sorted(set(F) - {t for _, _, t in frame})
    used_src = {3, 4, 5, Q} | {x for b, l, t in frame for x in (b, l)}
    used_tgt = {3, 4, 5, Q + 1} | {x + t for b, l, t in frame for x in (b, l)}
    src = [x for x in range(1, N + 1) if x not in used_src]
    tgt = [x for x in range(0, N + 1) if x != 1 and x not in used_tgt]
    return N, Q, frame, Fr, src, tgt


def candidates(k, mmax):
    N, Q, frame, Fr, src, tgt = frame_data(k)
    S = set(src); T = set(tgt); Fs = set(Fr)
    sslots = [x for x in src if x % 2 == 1 and x + 1 in S]
    tslots = set(y for y in tgt if y + 1 in T)
    cands = []
    for m in range(1, mmax + 1):
        P = perms(m)
        for s in sslots:
            if any(s + 2 * p not in S or s + 2 * p + 1 not in S or (s + 2 * p) % 2 == 0 for p in range(m)): continue
            for y in range(0, N):
                if any(y + 2 * j not in tslots for j in range(m)): continue
                for name, sg in P.items():
                    shs = [y - s + 2 * (sg[p] - p) for p in range(m)]
                    if all(t in Fs for t in shs):
                        cands.append((name, s, y, m, tuple(shs)))
    return cands, src, tgt, Fr


def solve(k, mmax, secs, workers=4):
    cands, src, tgt, Fr = candidates(k, mmax)
    md = cp_model.CpModel(); v = [md.NewBoolVar("") for _ in cands]
    cs = {x: [] for x in src}; ct = {x: [] for x in tgt}; cf = {t: [] for t in Fr}
    for i, (name, s, y, m, shs) in enumerate(cands):
        for p in range(m):
            cs[s + 2 * p].append(v[i]); cs[s + 2 * p + 1].append(v[i])
        P = perms(m)[name]
        for p in range(m):
            yy = y + 2 * P[p]; ct[yy].append(v[i]); ct[yy + 1].append(v[i])
        for t in shs: cf[t].append(v[i])
    for d in (cs, ct, cf):
        for key, lst in d.items(): md.AddExactlyOne(lst)
    md.Minimize(sum(v))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None, len(cands)
    return sv.StatusName(st), [cands[i] for i in range(len(cands)) if sv.Value(v[i])], len(cands)


if __name__ == "__main__":
    k = int(sys.argv[1]); mmax = int(sys.argv[2]); secs = float(sys.argv[3])
    st, bl, nc = solve(k, mmax, secs)
    print("k", k, st, "cands", nc, "blocks", len(bl) if bl else None)
    if bl:
        for b in sorted(bl, key=lambda b: b[1]): print("  ", b[0], "src", b[1], "tgt", b[2], "m", b[3], "shifts", b[4])
        json.dump(dict(k=k, blocks=bl), open(f"cover_{k}.json", "w"))
