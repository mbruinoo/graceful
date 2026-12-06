# jv.py -- joint CP-SAT for R(u), u = M*v + r, windows at a*v + e (a = 0..3M), shared contents and stretch d's.
import sys, json
from ortools.sat.python import cp_model
from joint import Rdata

def mkwins(M, w):
    W = []
    for a in range(0, 3*M+1):
        W.append((a, 1, w) if a == 0 else ((a, -w, 0) if a == 3*M else (a, -w, w)))
    return W

def concrete(des, v):
    """pairs (i, j) of R(u) from a design, u = M v + r."""
    M, r, wins, ds, pairs = des['M'], des['r'], des['wins'], des['d'], des['pairs']
    u = M*v + r; N = 3*u
    P = []
    pos = lambda a, e: a*v + e + (r*3 if a == 3*M else 0)
    for (ta, te), (la, le) in pairs: P.append((pos(wins[ta][0], te), pos(wins[la][0], le)))
    for s in range(len(wins)-1):
        a, b = wins[s], wins[s+1]
        lo = pos(a[0], a[2]) + 1; hi = pos(b[0], b[1]) - 1
        for i in range(lo, hi+1): P.append((i, i + ds[s]))
    return u, P

def checkR(u, P):
    N, L, S = Rdata(u)
    if sorted(i for i, j in P) != list(range(1, N+1)): return 'hubs'
    if sorted(j for i, j in P) != sorted(L): return 'leaves'
    if sorted(i+j for i, j in P) != sorted(S): return 'sums'
    return 'ok'

def solve(M, r, vs, w, D=(-5, -3, -1, 1, 3, 5, 7), lpad=8, secs=60, workers=4):
    # top window anchored at N = 3u = 3Mv + 3r: positions a*v + e, plus 3r for the top window only
    wins = mkwins(M, w)
    md = cp_model.CpModel()
    pos = lambda a, e, v: a*v + e + (3*r if a == 3*M else 0)
    hubs = [(t, e) for t, (a, lo, hi) in enumerate(wins) for e in range(lo, hi+1)]
    leaves = sorted(set((t, e) for t, (a, lo, hi) in enumerate(wins) for e in range(lo-lpad, hi+lpad+2)))
    y = {}
    for h in hubs:
        for l in leaves:
            ok = True
            for v in vs:
                N, L, S = Rdata(M*v + r)
                hv, lv = pos(wins[h[0]][0], h[1], v), pos(wins[l[0]][0], l[1], v)
                if lv not in L or hv + lv not in S: ok = False; break
            if ok: y[h, l] = md.NewBoolVar("")
    for h in hubs: md.AddExactlyOne([b for (hh, l), b in y.items() if hh == h])
    z = {}
    def srange(s, v):
        a, b = wins[s], wins[s+1]
        return pos(a[0], a[2], v) + 1, pos(b[0], b[1], v) - 1
    for s in range(len(wins)-1):
        for d in D:
            ok = True
            for v in vs:
                N, L, S = Rdata(M*v + r); lo, hi = srange(s, v)
                if any(i+d not in L or 2*i+d not in S for i in range(lo, hi+1)): ok = False; break
            if ok: z[s, d] = md.NewBoolVar("")
        md.AddExactlyOne([z[s, d] for d in D if (s, d) in z])
    for v in vs:
        N, L, S = Rdata(M*v + r)
        cl = {x: [] for x in L}; cs = {x: [] for x in S}
        for (h, l), b in y.items():
            hv, lv = pos(wins[h[0]][0], h[1], v), pos(wins[l[0]][0], l[1], v)
            cl[lv].append(b); cs[hv+lv].append(b)
        for (s, d), b in z.items():
            lo, hi = srange(s, v)
            for i in range(lo, hi+1): cl[i+d].append(b); cs[2*i+d].append(b)
        for x in L:
            if cl[x]: md.AddExactlyOne(cl[x])
            else: md.AddBoolOr([])
        for x in S:
            if cs[x]: md.AddExactlyOne(cs[x])
            else: md.AddBoolOr([])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None
    des = {'M': M, 'r': r, 'wins': wins, 'd': [next(d for d in D if (s, d) in z and sv.Value(z[s, d])) for s in range(len(wins)-1)],
           'pairs': sorted([list(h), list(l)] for (h, l), b in y.items() if sv.Value(b))}
    return 'FOUND', des

if __name__ == "__main__":
    M, r, w = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    vs = list(map(int, sys.argv[4].split(','))); secs = float(sys.argv[5])
    st, des = solve(M, r, vs, w, secs=secs)
    print(st, flush=True)
    if des:
        bad = []; good = 0
        for v in range(1, 400):
            u = M*v + r
            if u > 760: break
            try:
                uu, P = concrete(des, v); res = checkR(uu, P)
            except Exception as e: res = 'exc'
            if res == 'ok': good += 1
            else: bad.append(v)
        print('good', good, 'bad v', bad[:40])
        json.dump(des, open('des_M%d_r%d.json' % (M, r), 'w'))
