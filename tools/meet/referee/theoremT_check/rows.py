"""Every row of the two tables of section 4 and every fork, small counts of inner nodes, s = 0..5.
usage: rows.py [tries] [apart,passing,fork].  Where the page leaves a choice (2h, 2h-1 or three at a time; which
number is "small"; what the further nodes before a fork get) the program tries several, at random."""
import os, random, sys, itertools, collections
from core import *
TRIES = int(sys.argv[1]) if len(sys.argv) > 1 else 12

def allowed(i, dist):            # a pile at distance dist from node i of Q; q stays a nearest pile
    return dist >= i

def run(name, build, results, m):
    why = collections.Counter()
    good = 0
    for seed in range(TRIES):
        c = Core(m, rng=random.Random("%s|%d" % (name, seed)))
        build(c)
        res = c.feasible()
        why[res.split("(")[0]] += 1
        if res == "ok":
            good += 1
            if good >= 3: break
    results[name] = (good, dict(why))

NS = [0, 1, 2, 3, 4, 5, 6]
S = range(0, 6)

def apart(res):
    for i, j in itertools.product(S, S):
        for a, b in itertools.product(NS, NS):
            if not (allowed(i, a + 1) and allowed(j, b + 1)): continue
            if (i != 0 and i % 2 == 0 and a == 0) or (j != 0 and j % 2 == 0 and b == 0): continue
            if i >= 3 and i % 2 == 1 and a == 0: continue
            if j >= 3 and j % 2 == 1 and b == 0: continue
            if i == 1 and a == 0 and j == 1 and b == 0: pass
            m = max(i, j)
            for pr in p_rows(i, a):
                supplies = pr in ("P1", "P2", "P3", "P4")
                if supplies:
                    def build(c, pr=pr):
                        do_p(c, pr, i, a)
                        last = c.small(c.w(j), b); c.pile(last, 1, "u")
                    run(("apart", pr, "-", i, a, j, b), build, res, m)
                else:
                    for ur in u_rows(j, b):
                        def build(c, pr=pr, ur=ur):
                            do_p(c, pr, i, a); do_u(c, ur, j, b)
                        run(("apart", pr, ur, i, a, j, b), build, res, m)

def passing(res):
    for j in S:
        for b, k in itertools.product(NS, NS):
            if (j != 0 and j % 2 == 0 and b == 0) or (j >= 3 and b == 0) or not allowed(j, b + 1): continue
            for ur in u_rows(j, b):              # v ... u ... p
                def build(c, ur=ur):
                    u = do_u(c, ur, j, b)
                    last = c.small(u, k); c.pile(last, c.P, "p")
                run(("v-u-p", "-", ur, j, b, k), build, res, j)
            for pr in p_rows(j, b):              # v ... p ... u
                if pr in ("P5", "P6"): continue
                def build(c, pr=pr):
                    p = do_p(c, pr, j, b)
                    last = c.small(p, k); c.pile(last, 1, "u")
                run(("v-p-u", pr, "-", j, b, k), build, res, j)

def between(c, x, n, l):
    """The table does not say what the further nodes before z get: try several readings."""
    if n == 0:
        return x
    way = c.rng.choice(["small", "free", "near-l", "owed"])
    if way == "small":
        return c.small(x, n)
    for k in range(n):
        y = {"free": lambda: c.free(), "near-l": lambda: l + c.rng.choice([-1, 1]) * c.rng.randrange(1, 40) * (k + 1),
             "owed": lambda: c.md(2 * x - c.rng.choice([1, 2, 3]))}[way]()
        x = c.node(x, y)
    return x

def fork(res):
    for i in S:
        for d, a, b in itertools.product([1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5]):
            if not (allowed(i, d + a + 1) and allowed(i, d + b + 1)): continue
            low = kind(i) != "top"
            if low and d == 1 and (a == 0 or (a == 2 and b in (0, 1))): row = "F1"
            elif low and d == 1: row = "F2"
            else: row = "F3"
            if row == "F2" and a == 0: continue
            def build(c, row=row):
                P = c.P; g = c.w(i); t, l = c.t(), c.l()
                if row == "F1":
                    z = c.node(g, P + 5 * c.tiny + c.rng.randrange(c.tiny))
                    last = c.small(z, a); c.pile(last, P, "p")
                    if b == 0: last = z
                    elif b == 1: last = c.node(z, c.t() + 4 * c.tiny)
                    else: last = c.start(z, [c.t() + 4 * c.tiny], b)
                    c.pile(last, 1, "u")
                elif row == "F2":
                    z = c.node(g, P + l + t)
                    last = c.start(z, [l], a); c.pile(last, P, "p")
                    if b == 0: last = z
                    elif b == 1: last = c.node(z, c.t())
                    else: last = c.small(z, b)
                    c.pile(last, 1, "u")
                else:
                    if not low:
                        if d == 1: z = c.node(g, l, "z")
                        else:
                            x = c.node(g, g - P - 3 * l)
                            y = between(c, x, d - 2, l); z = c.node(y, l, "z")
                    else:
                        if d == 1: raise SystemExit("low d=1 in F3")
                        if d == 2:
                            x = c.node(g, P + 5 * l); z = c.node(x, l, "z")
                        else:
                            x = c.node(g, P + 11 * l); x = c.node(x, 8 * l)
                            y = between(c, x, d - 3, l); z = c.node(y, l, "z")
                    if a == 0: last = z
                    elif a == 1: last = c.node(z, P - c.t() if b == 1 else P + l + c.t())
                    else: last = c.small(z, a)
                    c.pile(last, P, "p")
                    if b == 0: last = z
                    elif b == 1: last = c.node(z, P + l + c.t())
                    else: last = c.small(z, b)
                    c.pile(last, 1, "u")
            run(("fork", row, kind(i), i, d, a, b), build, res, i)

if __name__ == "__main__":
    which = sys.argv[2].split(",") if len(sys.argv) > 2 else ["apart", "passing", "fork"]
    for w in which:
        res = {}
        {"apart": apart, "passing": passing, "fork": fork}[w](res)
        bad = {k: v for k, v in res.items() if v[0] == 0}
        weak = sum(1 for v in res.values() if v[0] and len(v[1]) > 1)
        import pickle
        pickle.dump(res, open(os.path.join(os.environ.get("OUT", "."), w + ".pkl"), "wb"))
        print(w, "shapes", len(res), "never labelled", len(bad), "labelled after a failed try", weak)
        grp = collections.defaultdict(list)
        for k, v in bad.items():
            grp[(k[1], k[2] if k[0] != "fork" else k[2])].append((k, v[1]))
        for g, lst in sorted(grp.items()):
            print("  ", g, len(lst), "e.g.", lst[:4])
        if w == "apart":      # the names p and u may be exchanged: does every tree have a working naming?
            tree = collections.defaultdict(bool)
            for k, v in res.items():
                tree[tuple(sorted([(k[3], k[4]), (k[5], k[6])]))] |= v[0] > 0
            print("apart trees", len(tree), "with no working naming", sum(not x for x in tree.values()))
