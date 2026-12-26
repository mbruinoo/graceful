"""Could the 40-node examples be built, along the same joining edges, with Rosa's zigzag labellings alone?
In a zigzag the place of a spine node is fixed: the number of nodes of its side that come before it (or, read backwards, after it).
Counts the choices of joining nodes for which some chain of zigzags fits. Used to choose the example of new_trees_join.py."""
import itertools
from join import caterpillar, sides
def zplaces(w, i):
    """zigzag places of spine step i, and the size of its side"""
    pl = sum(1 if (k-i) % 2 == 0 else int(w[k]) for k in range(i))
    n, e, sp = caterpillar(w); c, _ = sides(n, e); s = c.count(c[sp[i]])
    return {pl, s-1-pl}, s
def fits(core_labels, core_n, W, J):
    """J[i] = (step of W[i] that is joined, step of W[i-1] it is joined to)"""
    ok = [(l, core_n) for l in core_labels]                      # possible (number of the next joining node, size so far)
    for i, w in enumerate(W):
        zx, sx = zplaces(w, J[i][0]); out = set()
        for l, m in ok:
            if l in zx or m-1-l in zx:                           # depth of x equals the number of y from one end
                n = caterpillar(w)[0]
                if i+1 == len(W): return True               # (steps are counted from 0)
                zy, _s = zplaces(w, J[i+1][1])                   # the next y lies in this outermost piece
                out |= {(p, m+n) for p in zy}                    # its distance from the nearer end is its place (both readings kept)
        ok = out
        if not ok: return False
if __name__ == "__main__":
    W = ["1011001101", "10110100111", "110110011011"]; core = {1, 2, 3, 4}
    tot = bad2 = 0
    for a in range(1, 9):
        for y2, x2 in itertools.product(range(1, 9), range(1, 10)):
            tot += 1; r = fits(core, 6, W[:2], [(a, None), (x2, y2)]); bad2 += not r
    print(f"40 nodes: zigzags alone fit for {tot-bad2} of {tot} choices of inner spine nodes")
