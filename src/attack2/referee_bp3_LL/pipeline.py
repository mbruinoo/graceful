# Referee LL: R_J solution -> (I)+(II) -> BP_J (literal) -> Lemma 22.22 core -> Lemma 22.1 hyps + tree check.
# R_J solutions: (a) extracted from the certificates (shift of each pair = h' - J), (b) own backtracking solver.
import json, sys, time
from check_certs import hyps, tree_check, family_top, own_dcc
from check_args import zigzag, B0

def dcc_pairs(J):
    prs, left = own_dcc(J)
    return sorted(prs + ([tuple(left)] if len(left) == 2 else []))

def check_RJ(J, shift):  # shift: dict pair -> t
    T = sorted(h - J for h in family_top(J)); Tr = [t for t in T if t not in (0, 1)]
    if sorted(shift.values()) != Tr: return False
    img = sorted(x + t for p, t in shift.items() for x in p)
    return img == [0, 2] + list(range(6, 2 * J))

def to_bp(J, shift):
    parts = {J: (3, 4, 5), J + 1: (2 * J - 1,)}
    for p, t in shift.items(): parts[J + t] = p
    zz = zigzag(J)
    sol = {}
    for h, p in parts.items():
        b = min(p); s, w = zz[b]
        sol[h] = (w, b, sorted(set(p) - {b}))
    return sol

def check_bp(J, sol):
    H = sorted(family_top(J))
    if sorted(sol) != H: return "hubs"
    if sorted(w for w, b, L in sol.values()) != list(range(J)): return "w"
    for h, (w, b, L) in sol.items():
        want = 2 if h == J else 0 if h == J + 1 else 1
        if len(L) != want: return "leafcount"
        if any(l <= b for l in L): return "leaf>b"
    if sorted([b for w, b, L in sol.values()] + [l for w, b, L in sol.values() for l in L]) != list(range(1, 2*J+1)): return "cells"
    sums = [b - w for w, b, L in sol.values()] + [b + h for h, (w, b, L) in sol.items()] + \
           [l + h for h, (w, b, L) in sol.items() for l in L]
    if sorted(sums) != list(range(1, 3*J + 1)): return "sums"
    return None

def check_I_II(J, sol):
    """(I) and (II) of Lemma A, evaluated literally from the same data."""
    Mset = [0] + list(range(2, 2*J + 1))
    phi = sorted(x + (h - J) for h, (w, b, L) in sol.items() for x in [b] + L)
    I = phi == Mset and all(b < min(L, default=10**9) for w, b, L in sol.values())
    Sp = list(range(1, J)) + [J + 1]
    II = sorted(b - w for w, b, L in sol.values()) == Sp and sorted(w for w, b, L in sol.values()) == list(range(J))
    return I and II

def to_core(J, sol, certcore):
    top = {}
    for c, leaves, d in certcore:
        top[c[2]] = ([f for same, f in leaves if same], d)
    core = []
    for h, (w, b, L) in sol.items():
        c3 = h + J - 1; tl, d = top[c3]
        core.append([[J - 1 - w, b, c3], [[True, f] for f in tl] + [[False, l] for l in L], d])
    return core

def solve_RJ(J, tlimit=60):
    prs = dcc_pairs(J); T = sorted(h - J for h in family_top(J)); Tr = [t for t in T if t not in (0, 1)]
    target = [0, 2] + list(range(6, 2 * J)); free = set(target)
    used_p = set(); used_t = set(); asg = {}; t0 = time.time(); cnt = [0]
    by_cell = {}
    for p in prs:
        for x in p: by_cell.setdefault(x, []).append(p)
    def rec():
        if time.time() - t0 > tlimit: raise TimeoutError
        if not free: return True
        y = min(free)
        for p in prs:
            if p in used_p: continue
            for x in p:
                t = y - x
                if t in used_t or t not in Tset: continue
                im = [z + t for z in p]
                if all(z in free for z in im):
                    for z in im: free.discard(z)
                    used_p.add(p); used_t.add(t); asg[p] = t
                    if rec(): return True
                    for z in im: free.add(z)
                    used_p.discard(p); used_t.discard(t); del asg[p]
        return False
    Tset = set(Tr)
    try:
        return dict(asg) if rec() else "INF"
    except TimeoutError:
        return "TO"

if __name__ == "__main__":
    certs = {json.loads(l)['J']: json.loads(l)['core'] for l in open(sys.argv[1])}
    Mmax = int(sys.argv[2])
    # (a) shifts from certificates
    for J, core in sorted(certs.items()):
        shift = {}
        prs = dcc_pairs(J)
        for c, leaves, d in core:
            h = c[2] - (J - 1); part = tuple(sorted([c[1]] + [f for s, f in leaves if not s]))
            if len(part) == 2: shift[part] = h - J
        assert sorted(shift) == prs
        okR = check_RJ(J, shift); sol = to_bp(J, shift); e = check_bp(J, sol); i2 = check_I_II(J, sol)
        nc = to_core(J, sol, core); eh, _ = hyps(J, nc)
        et = [M for M in range(2, Mmax + 1) if tree_check(J, nc, M)]
        print(f"cert J={J}: R_J ok={okR} BP_J={'ok' if e is None else e} (I)+(II)={i2} core hyps={eh or 'ok'} tree M=2..{Mmax} fails={et}", flush=True)
    # (b) own solver
    for J in [int(x) for x in sys.argv[3].split(",")]:
        t0 = time.time(); r = solve_RJ(J, float(sys.argv[4]))
        if isinstance(r, str): print(f"solver J={J}: {r} ({time.time()-t0:.1f}s)"); continue
        okR = check_RJ(J, r); sol = to_bp(J, r); e = check_bp(J, sol); i2 = check_I_II(J, sol)
        msg = f"solver J={J}: R_J ok={okR} BP_J={'ok' if e is None else e} (I)+(II)={i2} ({time.time()-t0:.1f}s)"
        if J in certs:
            nc = to_core(J, sol, certs[J]); eh, _ = hyps(J, nc)
            et = [M for M in range(2, Mmax + 1) if tree_check(J, nc, M)]
            msg += f" core hyps={eh or 'ok'} tree fails={et}"
        print(msg, flush=True)
