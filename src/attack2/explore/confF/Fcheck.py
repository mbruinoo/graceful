# Build F(p,q) for all p <= N, 1 <= q <= N from (1) the hand-proved families of Fproved.py and
# (2) the block-family catalogue catalogue.txt (each entry: a folded block type whose lengths are
# affine in (p,q); its correctness for every admissible (p,q) follows from the Block Lemma once the
# chunk equations hold identically, which famlib.solve_type checks in exact arithmetic).
# Every permutation is built from the formula and its jump multiset is checked.
# Usage: python3 Fcheck.py N [catalogue.txt]   -> prints summary, writes coverage_N.txt
import sys
from Fproved import build_proved, check, unfold
from famlib import parse, solve_type, build

def load_catalogue(fn):
    cat = []
    try:
        for line in open(fn):
            T = parse(line); part, basis, free = solve_type(T); K = T[0]
            bp = basis[free.index(K)]; bq = basis[free.index(K+1)]
            cat.append((T, [(part[i], bp[i], bq[i]) for i in range(K)]))
    except FileNotFoundError:
        pass
    return cat

def build_catalogue(cat, p, q):
    for idx, (T, L) in enumerate(cat):
        ls = [a + b*p + c*q for a, b, c in L]
        if all(x.denominator == 1 and x >= 1 for x in ls):
            tau, typ = build(T, [int(x) for x in ls], p, q)
            return idx, unfold(tau, typ)
    return None, None

if __name__ == "__main__":
    N = int(sys.argv[1]); cat = load_catalogue(sys.argv[2] if len(sys.argv) > 2 else "catalogue.txt")
    grid = {}; fails = 0; counts = {}
    for p in range(0, N+1):
        for q in range(1, N+1):
            name, rho = build_proved(p, q)
            mark = None
            if rho is not None:
                mark = name if name != "old" else "o"
            else:
                idx, rho = build_catalogue(cat, p, q)
                if rho is not None: mark = "c"
            if rho is not None and not check(rho, p, q):
                fails += 1; print("FAIL", p, q, mark)
            grid[p, q] = mark or "."
            counts[grid[p, q]] = counts.get(grid[p, q], 0) + 1
    with open("coverage_%d.txt" % N, "w") as fo:
        fo.write("rows q = %d..1, columns p = 0..%d; A..E = families A..E; o = earlier proved cases;\n" % (N, N))
        fo.write("c = catalogue family; . = not covered\n")
        for q in range(N, 0, -1):
            fo.write("%3d " % q + "".join(grid[p, q] for p in range(0, N+1)) + "\n")
    print("N =", N, "catalogue families:", len(cat), "counts:", counts, "failures:", fails)
