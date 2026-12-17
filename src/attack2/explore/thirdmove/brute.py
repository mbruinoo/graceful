# brute.py MOVES SEED < trees : straight from the definitions, in the vertex-identity model (as search2/brute_count.py).
# A state is a map vertex of T -> label, on a connected vertex set, graceful.  Moves (letters in MOVES):
#   L,D,T,4: k new labels at gaps g1<=..<=gk (label X_i = g_i + i-1, old z -> z + #{g_i <= z}), k distinct new
#            vertices of T, each adjacent to an OLD placed vertex; every assignment of new vertices to new labels.
#   P:       2 new labels; new vertex a adjacent to an old placed vertex, new vertex b adjacent to a (both orders of labels).
# Seeds: every graceful labelling (labels 0..s-1) of every connected s-vertex subset of T.
# Prints: tag, identity finals, projected labelled states (distinct edge sets {label pairs}), projected labelled finals.
import sys
from itertools import combinations_with_replacement, permutations, combinations
def run(E, MOVES, S):
    n = len(E) + 1; adj = {i: set() for i in range(n)}
    for u, v in E: adj[u].add(v); adj[v].add(u)
    def graceful(lab):
        m = len(lab) - 1
        d = sorted(abs(lab[u] - lab[v]) for u, v in E if u in lab and v in lab)
        return d == list(range(1, m + 1))
    def proj(lab):
        return frozenset((min(lab[u], lab[v]), max(lab[u], lab[v])) for u, v in E if u in lab and v in lab)
    stack = []
    # connected subsets of size S
    subs = set()
    def grow(cur):
        if len(cur) == S: subs.add(frozenset(cur)); return
        for x in list(cur):
            for y in adj[x]:
                if y not in cur: grow(cur | {y})
    for v in range(n): grow({v})
    for sub in subs:
        sub = sorted(sub)
        for p in permutations(range(S)):
            lab = dict(zip(sub, p))
            if graceful(lab): stack.append(lab)
    seen = set(); finals = set(); pstates = set(); pfinals = set()
    while stack:
        lab = stack.pop(); key = frozenset(lab.items())
        if key in seen: continue
        seen.add(key); pstates.add(proj(lab)); m = len(lab) - 1
        if m == n - 1: finals.add(key); pfinals.add(proj(lab)); continue
        fr = [w for w in range(n) if w not in lab and any(y in lab for y in adj[w])]
        for c in MOVES:
            k = {'L': 1, 'D': 2, 'T': 3, '4': 4, '5': 5, 'P': 2}[c]
            if m + k > n - 1: continue
            for gs in combinations_with_replacement(range(m + 2), k):
                base = {x: z + sum(1 for g in gs if g <= z) for x, z in lab.items()}
                X = [gs[i] + i for i in range(k)]
                if c == 'P':
                    for a in fr:
                        for b in adj[a]:
                            if b in lab: continue
                            for xa, xb in ((X[0], X[1]), (X[1], X[0])):
                                t = dict(base); t[a] = xa; t[b] = xb
                                if graceful(t): stack.append(t)
                else:
                    for ws in permutations(fr, k):
                        t = dict(base)
                        for w, x in zip(ws, X): t[w] = x
                        if graceful(t): stack.append(t)
    return len(finals), len(pstates), len(pfinals)
MOVES = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 2
for line in sys.stdin:
    p = line.split()
    if not p: continue
    t = list(map(int, p[1:])); E = [(t[i], t[i + 1]) for i in range(0, len(t), 2)]
    f, ps, pf = run(E, MOVES, S)
    print(p[0], "idfinals=%d states=%d finals=%d" % (f, ps, pf)); sys.stdout.flush()
