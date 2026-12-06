import sys, subprocess
sys.path.insert(0, "/home/user/graceful/src/attack2/explore/jumps")
from rotsplit import gen_IS
def greedy(X, order, place):
    D = len(X); src = [False]*(D+2); tgt = [False]*(D+2)
    for v in order(X):
        xs = [x for x in range(1, D+1) if not src[x] and 1 <= x+v <= D and not tgt[x+v]]
        if not xs: return False
        x = place(xs, v); src[x] = True; tgt[x+v] = True
    return True
orders = {
 "absdesc_posfirst": lambda X: sorted(X, key=lambda v: (-abs(v), -v)),
 "absdesc_negfirst": lambda X: sorted(X, key=lambda v: (-abs(v), v)),
 "desc": lambda X: sorted(X, reverse=True),
}
places = {
 "min": lambda xs, v: min(xs),
 "minpos_maxneg": lambda xs, v: min(xs) if v > 0 else max(xs),
 "maxpos_minneg": lambda xs, v: max(xs) if v > 0 else min(xs),
}
for on, o in orders.items():
    for pn, p in places.items():
        bad = 0; tot = 0; ex = None
        for D in range(1, 13):
            for X in gen_IS(D):
                tot += 1
                if not greedy(X, o, p):
                    bad += 1; ex = ex or X
        print(on, pn, bad, "/", tot, ex)
