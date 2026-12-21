# indep.py BRACKETS: does the rooted tree (root = v on slot 0) have a universal / par-universal line, class A?  Independent of fam/par: lists ALL graceful lines of the
# tree with v on slot 0 by placing brackets longest first, then decides "can be built" from the top down by peeling (memo), as referee sib_A did. Pure Python, fine to 16-17 dots on thin trees.
import sys
sys.setrecursionlimit(10000)
def parse(t):
    P = []; st = []
    for ch in t:
        if ch == '(': P.append(st[-1] if st else -1); st.append(len(P) - 1)
        elif ch == ')': st.pop()
    return P
def graceful_lines(P):          # vertices placed along the tree is slow; instead: longest bracket first, each bracket = a tree edge with at least one end still free or both placed
    n = len(P); E = [(P[i], i) for i in range(1, n)]; pos = {0: 0}; at = {0: 0}; used = [False] * n; out = []
    kids = [[] for _ in range(n)]
    for i in range(1, n): kids[P[i]].append(i)
    names = {}
    def nm(x): return names.setdefault(tuple(sorted(nm(y) for y in kids[x])), len(names))
    cls = [nm(i) for i in range(n)]
    def put(x, s):
        if x in pos: return pos[x] == s
        if s in at: return False
        pos[x] = s; at[s] = x; return True
    def rec(d):
        if d == 0: out.append(tuple(at[s] for s in range(n))); return
        for a in range(n - d):
            b = a + d
            for i in range(1, n):
                if used[i]: continue
                p = P[i]
                # equal sibling subtrees: use them in order (first use decides)
                if any(q < i and not used[q] and cls[q] == cls[i] and q not in pos and i not in pos and not any(used[z] or z in pos for z in sub[q]) and not any(used[z] or z in pos for z in sub[i]) for q in kids[p]): continue
                for x, y in ((p, i), (i, p)):
                    px, py = x in pos, y in pos
                    if (px and pos[x] != a) or (py and pos[y] != b): continue
                    if (not px and a in at) or (not py and b in at): continue
                    if not px: pos[x] = a; at[a] = x
                    if not py: pos[y] = b; at[b] = y
                    # every used/placed pair must stay consistent: an unused edge with both ends placed must have an unused length (shorter than d)
                    ok = all(used[j] or j == i or j not in pos or P[j] not in pos or abs(pos[j] - pos[P[j]]) < d for j in range(1, n))
                    if ok: used[i] = True; rec(d - 1); used[i] = False
                    if not px: del pos[x]; del at[a]
                    if not py: del pos[y]; del at[b]
    sub = [[] for _ in range(n)]
    for i in range(n):
        st = [i]
        while st: x = st.pop(); sub[i].append(x); st += kids[x]
    rec(n - 1); return set(out), kids, cls
def grac(o, P):
    pos = {x: i for i, x in enumerate(o)}; return len({abs(pos[x] - pos[P[x]]) for x in o if x}) == len(o) - 1
memo = {}
def leaves(o, P):
    par = {P[x] for x in o if x}; return [x for x in o if x and x not in par]
def rest(o, S): return tuple(x for x in o if x not in S)
def buildable(o, P):
    if len(o) == 2: return True
    if o in memo: return memo[o]
    memo[o] = False; lf = leaves(o, P); one = [y for y in lf if grac(rest(o, (y,)), P)]
    r = any(buildable(rest(o, (y,)), P) for y in one) or any(grac(rest(o, (y, z)), P) and buildable(rest(o, (y, z)), P) for i, y in enumerate(lf) for z in lf[:i] if y not in one and z not in one)
    memo[o] = r; return r
def run(t):
    P = parse(t); L, kids, cls = graceful_lines(P); memo.clear(); n = len(P)
    path = [None] * n
    for i in range(n): path[i] = (path[P[i]] if i else ()) + (cls[i],)
    lines = uni = par = 0; last = set(); allorb = {path[y] for y in range(1, n) if not kids[y] and P[y]}; most = 0
    # a set of names per line: relabelling by symmetry does not matter for the counts of lines with a property up to symmetry
    seen = set()
    for o in L:
        key = tuple(sorted((min(a, b), max(a, b)) for a, b in ((o.index(x), o.index(P[x])) for x in range(1, n))))
        if key in seen: continue
        seen.add(key)
        if not buildable(o, P): continue
        lines += 1; lf = leaves(o, P); one = [y for y in lf if grac(rest(o, (y,)), P)]; ok = {y for y in one if buildable(rest(o, (y,)), P)}
        for i, y in enumerate(lf):
            for z in lf[:i]:
                if y not in one and z not in one and grac(rest(o, (y, z)), P) and buildable(rest(o, (y, z)), P): ok |= {y, z}
        orb = {path[y] for y in ok if P[y]}; last |= orb; uni += orb == allorb; most = max(most, len(orb))
        par += {P[y] for y in ok if P[y]} == {P[y] for y in lf if P[y]}
    print(t, 'n', n, 'graceful lines', len(seen), 'buildable', lines, 'universal', uni, 'par-universal', par, 'leaf classes', len(allorb), 'most served by one line', most, 'classes served by some line', len(last))
for t in sys.argv[1:]: run(t)
