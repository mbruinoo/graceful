# design D: odd hubs 2t-1 (t in [k+1,3k] minus {a,b}); cross leaf of odd hub t: even cell 2(2t-c1) (t<=x), 2(2t-c2-J) (t>x)
import sys, time, itertools
sys.path.insert(0, '../a4family')
from lay import *
from check import hyp
def cross(J, c1, c2, x):
    k = J//2; out = {}
    for t in range(k+1, 3*k+1):
        z = 2*t - c1 if t <= x else 2*t - c2 - J
        out[t] = (2*z, abs(2*z - (2*t-1)))
    return out
def drops(J, cr):
    k = J//2; T = list(cr)
    for a, b in itertools.combinations(T, 2):
        rest = [t for t in T if t not in (a, b)]
        cells = [cr[t][0] for t in rest]; lens = [cr[t][1] for t in rest]
        if len(set(cells)) == len(rest) and len(set(lens)) == len(rest) and all(2 <= c <= 4*J for c in cells) \
           and all(1 <= l <= 2*J for l in lens):
            yield a, b, rest
def run(J, c1, c2, x, a, b, rest, cr, secs=20):
    md, R, W, Bs, Hs, Lf, Y = model(J)
    for t in range(1, 2*J+1): md.Add(Hs[2*t-1] == (1 if t in rest else 0))
    md.Add(sum(Bs[x2] for x2 in range(1, 4*J+1, 2)) == 2)
    for t in rest:
        if (2*t-1, cr[t][0]) not in Y: return 'noY'
        md.Add(Y[2*t-1, cr[t][0]] == 1)
    for h in range(J+1, 3*J):
        md.Add(sum(Y[h,f] for f in range(1,4*J+1) if (h,f) in Y and (h-f)%2==0) == Hs[h])
    s, st = solve(md, secs)
    return s.StatusName(st)
if __name__ == "__main__":
    J = int(sys.argv[1]); k = J//2
    for c1 in range(-2, 5):
        for c2 in range(-4, 4):
            if (c1 - c2) % 2 == 0: continue
            for x in range(k, 3*k+1):
                cr = cross(J, c1, c2, x)
                for a, b, rest in drops(J, cr):
                    r = run(J, c1, c2, x, a, b, rest, cr)
                    if r in ('OPTIMAL', 'FEASIBLE'):
                        print(J, 'c1', c1, 'c2', c2, 'x-2k', x-2*k, 'a-k', a-k, 'b-k', b-k, r, flush=True)
