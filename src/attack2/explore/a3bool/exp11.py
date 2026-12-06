# exp11: TB + split; bottom pairs consecutive except one "long" block [beta, beta+2m+1]
# (pair (beta, beta+2m+1) around m shifted consecutive pairs).  Optionally the same for x3/x4.
import sys, time, json
from bmodel import solve_sat

def partner_map(lo, hi, blocks):
    """pairing of [lo,hi]: consecutive aligned pairs, except blocks (start, m)."""
    P = {}
    x = lo
    bl = dict(blocks)
    while x <= hi:
        if x in bl:
            m = bl[x]; P[x] = x + 2 * m + 1; P[x + 2 * m + 1] = x
            for j in range(m): P[x + 1 + 2 * j] = x + 2 + 2 * j; P[x + 2 + 2 * j] = x + 1 + 2 * j
            x += 2 * m + 2
        else:
            P[x] = x + 1; P[x + 1] = x; x += 2
    assert max(P) == hi
    return P

def pin_extra(J, bblocks, xblocks):
    def f(E, X, info):
        if bblocks is not None:
            P = partner_map(1, 2 * J, bblocks)
            for i in range(J):
                LB = X[("lb", i)]
                for b, xb in X[("b2", i)].items():
                    p = P[b]
                    E.clause([-xb, LB[p]] if p > b and p in LB else [-xb])
        if xblocks is not None:
            P = partner_map(2 * J, 4 * J - 1, xblocks)
            for i in range(J):
                C4 = X[("C4", i)]
                for w, xw in X[("C3", i)].items():
                    if w < 2 * J: continue
                    p = P[w]
                    E.clause([-xw, C4[p]] if p > w else [-xw])
    return f

if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
    sp = {"x2": set(range(2 * J)), "u1": set(range(2 * J)), "x3": set(range(2 * J, 4 * J))}
    for m in range(max(1, J // 4 - 2), J // 4 + 3):
        row = []
        for beta in range(1, 2 * J - 2 * m, 2):
            for alpha in ([None] if mode == "bot" else range(2 * J, 4 * J - 1 - 2 * m, 2)):
                xb = None if alpha is None else [(alpha, m)]
                t = time.time()
                r = solve_sat(J, J, [1] * J, setpin=sp, extra=pin_extra(J, [(beta, m)], xb), solver="kissat404", secs=secs)
                tag = r if not isinstance(r, dict) else "SAT"
                row.append((beta, alpha, tag, round(time.time() - t, 1)))
                if isinstance(r, dict): open(f"sol/exp11_J{J}_m{m}_b{beta}_a{alpha}.json", "w").write(json.dumps(r))
        print(J, m, [r for r in row if r[2] != "INF"], "INF:", sum(r[2] == "INF" for r in row), flush=True)
