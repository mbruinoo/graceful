# shapes.py FILE a b c : from gm SHAPES output, list sub-spider shapes (x<=y<=z) dominated by sorted (a,b,c),
# reachable or not, per size; print unreachable shapes that are minimal, and maximal reachable shapes.
import sys
f = sys.argv[1]; A = sorted(map(int, sys.argv[2:5]))
R = {}
for l in open(f):
    if l.startswith("SHAPE"):
        p = l.split(); legs = tuple(map(int, p[1:p.index(':')])); R[legs] = int(p[-1])
sp = {k: v for k, v in R.items() if len(k) == 3}
allsh = [(x, y, z) for x in range(1, A[0]+1) for y in range(x, A[1]+1) for z in range(y, A[2]+1)
         if sorted([x, y, z]) <= A and all(s <= t for s, t in zip(sorted([x, y, z]), A))]
unr = [s for s in allsh if s not in sp]
print("dominated shapes", len(allsh), "reachable", len(sp), "unreachable", len(unr))
def below(s):  # shapes one vertex smaller (sorted)
    out = set()
    for i in range(3):
        t = list(s); t[i] -= 1
        if t[i] >= 1: out.add(tuple(sorted(t)))
    return out
U = set(unr)
minimal = [s for s in unr if not (below(s) & U)]
print("minimal unreachable (all one-smaller shapes reachable):", len(minimal))
for s in sorted(minimal, key=lambda s: (sum(s), s)): print("  ", s, "n=%d" % (sum(s)+1), "below counts:", {b: sp.get(b, 0) for b in sorted(below(s))})
