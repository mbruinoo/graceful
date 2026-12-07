# Jump rule (leaf moves only).  Stuck = no removable leaf.
# RULE: a stuck placement is freed by one jump at a leaf v that stays a leaf  iff  v has defect exactly 1 and its one
#       offending bracket [a, a+d] can be re-placed at some [a', a'+d] with a', a'+d in different parts of the tree
#       once that bracket is cut, on the right side of v (over v if d is longer than v's bracket, clear of v if shorter).
# Compared with brute force over every jump (which also finds jumps that create a NEW leaf).
import sys, itertools
from core import tree, leaves, defect
def comp(E, n, skip):
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for i, (a, b) in enumerate(E):
        if i != skip: par[f(a)] = f(b)
    return [f(x) for x in range(n)]
for n in range(5, int(sys.argv[1]) + 1):
    m = n - 1; stuck = rule = brute = d1 = 0
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = [(pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1)]
        if not tree(E, n): continue
        L = leaves(E, n)
        if any(defect(E, v) == 0 for v in L): continue
        stuck += 1; ok = False; has1 = False
        for v in L:
            if defect(E, v) != 1: continue
            has1 = True; r = [b - a for a, b in E if v in (a, b)][0]
            i = [i for i, (a, b) in enumerate(E) if v not in (a, b) and ((b - a > r) != (a < v < b))][0]; d = i + 1
            c = comp(E, n, i)
            for a in range(n - d):
                if c[a] != c[a + d] and v not in (a, a + d) and ((d > r) == (a < v < a + d)): ok = True; break
            if ok: break
        d1 += has1; rule += ok; b = False
        for d in range(1, m + 1):
            for a in range(n - d):
                if a == pos[d - 1]: continue
                F = E[:d - 1] + [(a, a + d)] + E[d:]
                if tree(F, n) and any(defect(F, v) == 0 for v in leaves(F, n)): b = True; break
            if b: break
        brute += b
        if ok and not b: print("RULE WRONG", E)
    print(f"n={n}: stuck {stuck}; with a defect-1 leaf {d1}; freed by the rule {rule} ({100*rule/stuck:.1f}%); freed by any one jump {brute} ({100*brute/stuck:.1f}%)", flush=True)
