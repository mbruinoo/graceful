"""The smallest examples behind "no operation exists for this" (OPERATIONS.md, part 3).  Exhaustive.
    python3 src/ops/nogo.py"""
import itertools
from ops import *

def canon(E):
    def code(x, p): return "(" + "".join(sorted(code(y, x) for y in nbrs(E, x) if y != p)) + ")"
    return min(code(r, None) for r in range(size(E)))

def trees(n):
    """one of each tree on n nodes, grown leaf by leaf"""
    ts = [[]]
    for m in range(1, n):
        new = {}
        for E in ts:
            for v in range(m):
                new.setdefault(canon(E + [(v, m)]), E + [(v, m)])
        ts = list(new.values())
    return ts

def degrees(E): return sorted(sum(x in e for e in E) for x in range(size(E)))

def first_without_alpha():
    for n in range(2, 9):
        bad = [E for E in trees(n) if not any(map(is_alpha, graceful_labellings(E)))]
        if bad: return n, len(bad), [degrees(E) for E in bad]

def numbers_a_node_can_take(E, test):
    """for each node of the shape E: the set of numbers it gets in some labelling that passes the test"""
    got = [set() for _ in range(size(E))]
    for perm in itertools.permutations(range(size(E))):
        F = norm([(perm[a], perm[b]) for a, b in E])
        if test(F):
            for x in range(size(E)): got[x].add(perm[x])
    return got

def first_node_not_zero(test):
    for n in range(2, 9):
        out = []
        for E in trees(n):
            if not any(map(test, graceful_labellings(E))): continue
            for x, s in enumerate(numbers_a_node_can_take(E, test)):
                if 0 not in s: out.append((E, x, sorted(s)))
        if out: return n, out

def first_stuck_leaf():
    """a labelled tree and a node on which no gap takes a new leaf"""
    for n in range(2, 7):
        out = []
        for E in all_labelled(n):
            for v in range(n):
                if all(isinstance(insert_leaf(E, g, v), str) for g in range(n + 1)): out.append((E, v))
        if out: return n, out

def first_no_removal():
    for n in range(3, 10):
        out = [E for E in all_labelled(n) if all(isinstance(remove_leaf(E, x), str) for x in range(n))]
        if out: return n, len(out), out[:3]

if __name__ == "__main__":
    print("trees without an alpha-labelling, smallest:", first_without_alpha())
    for name, t in (("graceful", is_graceful), ("alpha", is_alpha)):
        n, out = first_node_not_zero(t)
        print("smallest node that cannot be 0 (%s): n=%d" % (name, n), [(E, x, s, degrees(E)) for E, x, s in out][:4])
    n, out = first_stuck_leaf(); print("no gap takes a leaf on v: n=%d, %d cases," % (n, len(out)), out[:6])
    print("no leaf can be deleted:", first_no_removal())
