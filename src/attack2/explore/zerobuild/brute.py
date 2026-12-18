# brute.py MOVES < instances : independent exhaustive check (small n) of zb's verdicts, straight from definitions.
# State = dict vertex->label with r at 0.  Move: choose k new labels X (k=1 L, k=2 D/P), never 0, any new vertices
# fitting the move type; old labels renumbered into the complement; keep if graceful.
import sys, itertools
MOVES = sys.argv[1]
def run(r, E, n):
    adj = {i: set() for i in range(n)}
    for u, v in E: adj[u].add(v); adj[v].add(u)
    def grace(lab):
        m = len(lab) - 1
        return sorted(abs(lab[a] - lab[b]) for a in lab for b in adj[a] if b in lab and a < b) == list(range(1, m + 1))
    seen = set(); stack = [{r: 0, x: 1} for x in adj[r]]
    while stack:
        lab = stack.pop(); key = frozenset(lab.items())
        if key in seen: continue
        seen.add(key)
        if len(lab) == n: return True
        m = len(lab) - 1; front = [w for w in range(n) if w not in lab and any(y in lab for y in adj[w])]
        opts = []
        if 'L' in MOVES: opts += [(1, (w,)) for w in front]
        if 'D' in MOVES: opts += [(2, (a, b)) for a in front for b in front if a != b]
        if 'P' in MOVES: opts += [(2, (a, b)) for a in front for b in adj[a] if b not in lab]
        if 'T' in MOVES: opts += [(3, (a, b, c)) for a in front for b in front for c in front if len({a, b, c}) == 3]
        for k, ws in opts:
            M = m + k
            for X in itertools.permutations(range(1, M + 1), k):
                free = [z for z in range(M + 1) if z not in X]
                nl = {v: free[z] for v, z in lab.items()}
                for q, w in zip(X, ws): nl[w] = q
                if grace(nl): stack.append(nl)
    return False
for line in sys.stdin:
    p = line.split(); tag, r = p[0], int(p[1]); ed = list(map(int, p[2:])); E = list(zip(ed[::2], ed[1::2])); n = max(ed) + 1
    print(tag, "built" if run(r, E, n) else "exhausted")
