"""Checks web/operations.json against src/ops/ops.py: on every small input, the record's "test" expression is true
exactly when the function returns a tree.
    python3 src/ops/check_json.py"""
import itertools, json, os, random, re
from ops import *

HERE = os.path.dirname(os.path.abspath(__file__))
rnd = random.Random(2)
G = {n: list(all_labelled(n)) for n in range(1, 7)}
A = {n: [E for E in G[n] if is_alpha(E)] for n in G}
ANY = [E for n in range(2, 7) for E in G[n]]
ANY += [[(0, 1), (2, 3), (0, 2)]]                        # one input that is not graceful

def leaves(E): return [x for x in range(size(E)) if len(nbrs(E, x)) == 1]

def inputs(name):
    """(function arguments) for every small case of one operation"""
    for E in ANY:
        n = size(E)
        if name in ("flip", "flip_sides", "two_bracket_step", "subdivide", "twin_path4"): yield dict(E=E)
        if name == "leaf_at_end": yield from (dict(E=E, v=v) for v in range(n))
        if name == "leaves_at_gap": yield dict(E=E, l=1, m=2)
        if name == "insert_leaf": yield from (dict(E=E, g=g, v=v) for g in range(n + 1) for v in range(n))
        if name == "remove_leaf" and n >= 3: yield from (dict(E=E, x=x) for x in range(n))
        if name == "clone" and n >= 3:
            yield from (dict(E=E, D=D) for r in (1, 2) for D in itertools.combinations(range(n), r))
        if name == "remove_two" and n >= 4:
            yield from (dict(E=E, x1=a, x2=b) for a, b in itertools.combinations(leaves(E), 2))
        if name == "jump": yield from (dict(E=E, old=e, new=(a, a + length(e))) for e in E for a in range(n - length(e)))
        if name == "transfer":
            yield from (dict(E=E, u=u, v=v, moved=list(m)) for u in range(n) for v in range(n) for r in (1, 2)
                        for m in itertools.combinations(nbrs(E, u), r))
        if name == "loop_move": yield from (dict(E=E, Z=list(Z)) for r in (1, 2, 3) for Z in itertools.combinations(range(1, n), r))
        if name == "gap_split": yield from (dict(E=E, g=g, y=y, moved=nbrs(E, y)[:1]) for g in range(n + 1) for y in range(n))
        if name == "double": yield dict(E=E, choice=[0] * (n - 1))
        if name == "two_copies": yield from (dict(G=E, v=v) for v in range(n))
        if name == "twin_path2": yield from (dict(E=E, x=x) for x in range(n))
    small = [E for n in range(2, 6) for E in G[n]]
    if name in ("join", "glue"):
        for P, Q in itertools.product(small, small):
            x, y = ("x", "y") if name == "join" else ("u", "v")
            for a in range(size(P)):
                for b in range(size(Q)): yield {"A": P, "B": Q, x: a, y: b}
    if name == "copies":
        for H, Q in itertools.product(small, small): yield from (dict(H=H, G=Q, r=r) for r in range(size(Q)))
    if name == "leaves_everywhere":
        for H in [E for n in (2, 3, 4) for E in G[n]]:
            for c in itertools.product((0, 1, 2, 4), repeat=size(H)):
                if sum(c) <= 8: yield dict(H=H, count=c)
    if name == "stack":
        for _ in range(2000):
            P = [rnd.choice(A[rnd.randint(2, 4)]) for _ in range(2)]
            yield dict(pieces=P, order=rnd.sample([0, 1], 2), cuts=[(0, rnd.randrange(size(P[0])), 1, rnd.randrange(size(P[1])), 1)])

def main():
    data = json.load(open(os.path.join(HERE, "..", "..", "web", "operations.json")))
    for op in data["operations"]:
        f, total, yes = globals()[op["id"]], 0, 0
        for args in inputs(op["id"]):
            if op["id"] == "join" and args["x"] >= size(args["A"]): continue
            out = f(**args)
            said = bool(eval(op["test"], dict(globals(), re=re, **args)))
            assert said == (not isinstance(out, str)), (op["id"], args, said, out)
            total += 1; yes += said
            if op["id"] == "join" and said and is_alpha(args["B"]):
                low_x, low_y = args["x"] <= boundary(args["A"]), args["y"] <= boundary(args["B"])
                if low_x != low_y: assert is_alpha(out), ("join alpha", args)
        assert yes, op["id"]
        print("%-18s %7d inputs, %6d applicable, test and function agree" % (op["id"], total, yes))

if __name__ == "__main__": main()
