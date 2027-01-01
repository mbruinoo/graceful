# C on every graceful arc set, 3..9 nodes: the mirror x -> n-1-x always gives a different arc set,
# and N(T) >= 2 * prod k_v!  (N counted as number of arc sets times |Aut T|, by brute force).
import itertools, math
def key(n, E):
    A = [[] for _ in range(n)]
    for a, b in E: A[a].append(b); A[b].append(a)
    def code(v, p): return "(" + "".join(sorted(code(w, v) for w in A[v] if w != p)) + ")"
    return min(code(v, -1) for v in range(n)), A
for n in range(3, 10):
    sets, trees, fixed = {}, {}, 0
    for xs in itertools.product(*[range(n-l) for l in range(1, n)]):
        E = [(x, x+l) for l, x in enumerate(xs, 1)]
        par = list(range(n))
        def f(a):
            while par[a] != a: a = par[a]
            return a
        ok = True
        for a, b in E:
            ra, rb = f(a), f(b)
            if ra == rb: ok = False; break
            par[ra] = rb
        if not ok: continue
        fixed += set(E) == {(n-1-b, n-1-a) for a, b in E}
        k, A = key(n, E)
        sets[k] = sets.get(k, 0)+1; trees[k] = A
    bad = 0
    for k, A in trees.items():
        E = {frozenset((a, b)) for a in range(n) for b in A[a]}
        aut = sum(all(frozenset((s[a], s[b])) in E for a, b in map(tuple, E)) for s in itertools.permutations(range(n)))
        pile = math.prod(math.factorial(sum(len(A[w]) == 1 for w in A[v])) for v in range(n))
        bad += not (sets[k] >= 2 and aut >= pile and sets[k]*aut >= 2*pile)
    print(n, "trees", len(trees), "mirror-fixed arc sets", fixed, "bad", bad)
