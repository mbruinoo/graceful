"""Two cheap tests for the leaf case of Younso, hexagon 2612.01789v4.

Re-implemented from the printed description (Appendix J.3, two-port section); no
code of the paper is used.

1. Lemma 10 ('signed'): every rooted tree of order s has labels in [-512s, 512s],
   root 0, whose nonzero absolute values are distinct and equal, as a multiset,
   to the edge lengths.  Run the printed greedy rule, then check the statement.
   A second pass lowers the constant (G = c*s instead of 256*s) to see the slack.
2. The last case of 'Opening the two ports': the explicit graceful labelling of
   a two-edge path with leaves at both ends.

Run:  python3 lemma10.py
"""
import random
import sys

sys.setrecursionlimit(10000)


def random_tree(n, kind, rng):
    """parent list; node 0 is the root."""
    par = [None]
    for v in range(1, n):
        if kind == "uniform":
            p = rng.randrange(v)
        elif kind == "path":
            p = v - 1
        elif kind == "long":          # mostly paths, a few branchings
            p = v - 1 if rng.random() < 0.8 else rng.randrange(v)
        elif kind == "binary":
            p = (v - 1) // 2
        elif kind == "ternary":
            p = (v - 1) // 3
        elif kind == "broom":
            p = v - 1 if v < n // 2 else n // 2 - 1
        elif kind == "star":
            p = 0
        else:                         # spider with legs of 3 nodes
            p = 0 if v % 3 == 1 else v - 1
        par.append(p)
    return par


KINDS = ["uniform", "path", "long", "binary", "ternary", "broom", "star", "spider"]


def signed_labelling(par, c, rng, tries=2000):
    """The greedy rule of Lemma 10 with G = c*s.  Returns labels or None."""
    n = len(par)
    kids = [[] for _ in range(n)]
    for v in range(1, n):
        kids[par[v]].append(v)
    s = n
    G = c * s
    lab = [None] * n
    lab[0] = 0
    reserved = set()                  # entries are 4 * value, so halves stay integral

    def res(z):
        a = abs(z)
        return {4 * a, 2 * a, a}

    def fresh(make):
        """make(y) -> list of labels that become new seeds."""
        def ok(y):
            zs = make(y)
            seen = set()
            for z in zs:
                if z == 0:
                    return False
                r = res(z)
                if r & reserved or r & seen:
                    return False
                seen |= r
            return True
        return ok

    def draw(lo, hi, make):
        ok = fresh(make)
        first = lo + (-lo) % 4
        for _ in range(tries):
            y = rng.randrange(first, hi + 1, 4)
            if ok(y):
                for z in make(y):
                    reserved.update(res(z))
                return y
        for y in range(first, hi + 1, 4):
            if ok(y):
                for z in make(y):
                    reserved.update(res(z))
                return y
        raise RuntimeError("no admissible trial")

    done = [False] * n                # node's edge to its parent already labelled

    def deep(v):
        """a descending path of three edges from v through unprocessed children"""
        for a in kids[v]:
            if done[a]:
                continue
            for b in kids[a]:
                for d in kids[b]:
                    return a, b, d
        return None

    def put(v, z):
        lab[v] = z
        done[v] = True

    def process(v):
        p = lab[v]
        rest = [k for k in kids[v] if not done[k]]
        if v == 0:
            for k in rest:
                put(k, draw(G, 2 * G, lambda y: [y]))
        else:
            lo, hi = p // 2 - G // 2, p // 2 + G // 2
            if len(rest) % 2 == 1:
                path = deep(v)
                if path:
                    a, b, d = path
                    y = draw(lo, hi, lambda y: [y, p - y, p - 2 * y])
                    put(a, y)
                    put(b, p - y)
                    put(d, p - 2 * y)
                    rest.remove(a)
                else:
                    a = rest.pop()
                    if p % 2:
                        raise RuntimeError("odd halving")
                    put(a, p // 2)
            while rest:
                a, b = rest.pop(), rest.pop()
                y = draw(lo, hi, lambda y: [y, p - y])
                put(a, y)
                put(b, p - y)
        for k in kids[v]:
            process(k)

    try:
        process(0)
    except RuntimeError as e:
        return None, str(e)
    return lab, G


def check_signed(par, lab, bound):
    n = len(par)
    nz = [abs(lab[v]) for v in range(1, n)]
    lengths = [abs(lab[v] - lab[par[v]]) for v in range(1, n)]
    return (lab[0] == 0 and all(x > 0 for x in nz) and len(set(nz)) == len(nz)
            and sorted(nz) == sorted(lengths) and max(nz, default=0) <= bound)


def test_lemma10():
    rng = random.Random(1)
    trees = [(random_tree(n, kind, rng), kind)
             for n in range(20, 61) for kind in KINDS for _ in range(5)]
    for c in (256, 32, 16, 8, 4, 2):
        fail = []
        widest = 0.0
        for par, kind in trees:
            lab, info = signed_labelling(par, c, rng)
            if lab is None:
                fail.append((len(par), kind, info))
            elif not check_signed(par, lab, 2 * c * len(par)):
                fail.append((len(par), kind, "check failed"))
            else:
                widest = max(widest, max(map(abs, lab)) / len(par))
        print(f"Lemma 10, G = {c}s: {len(trees) - len(fail)}/{len(trees)} trees pass; "
              f"largest |label|/s = {widest:.1f}"
              + (f"; first failure {fail[0]}" if fail else ""))


def test_two_edge_path():
    """ends labelled 0 and 1, middle c+2; leaves of node 1 get 2..c+1, leaves of
    node 0 get c+3..N.  Here c = leaves at node 1, a = leaves at node 0 (the
    middle node is not counted), N = a + c + 2."""
    count = 0
    for a in range(0, 58):
        for c in range(0, 58 - a):
            N = a + c + 2
            middle = c + 2
            edges = [(0, middle), (1, middle)]
            edges += [(1, x) for x in range(2, c + 2)]
            edges += [(0, x) for x in range(c + 3, N + 1)]
            verts = [0, 1, middle] + list(range(2, c + 2)) + list(range(c + 3, N + 1))
            assert sorted(verts) == list(range(N + 1)), (a, c)
            assert sorted(abs(u - v) for u, v in edges) == list(range(1, N + 1)), (a, c)
            count += 1
    print(f"two-edge path with leaves at both ends: graceful for all {count} pairs (a, c) "
          "up to 60 nodes")


if __name__ == "__main__":
    test_lemma10()
    test_two_edge_path()
