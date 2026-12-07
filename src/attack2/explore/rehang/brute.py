# Independent brute force (no shared code with rehang.cpp): every tree placement on m labels,
# E(P,Q) = min over inserted cell x of the number of old brackets (shifted) that are not brackets of Q,
# chains from K2 with E <= c per step; also the classification of E=1 steps into the named types.
import itertools, sys
from collections import Counter

def placements(m):
    out = []
    for pos in itertools.product(*[range(1, m - k + 1) for k in range(1, m)]):
        par = list(range(m + 1))
        def f(a):
            while par[a] != a: a = par[a]
            return a
        ok = True
        for k in range(1, m):
            a, b = f(pos[k - 1]), f(pos[k - 1] + k)
            if a == b: ok = False; break
            par[a] = b
        if ok: out.append(pos)
    return out

def edges(pos):
    return [(pos[k - 1], pos[k - 1] + k) for k in range(1, len(pos) + 1)]

def canon(n, E):
    adj = {v: [] for v in range(1, n + 1)}
    for a, b in E: adj[a].append(b); adj[b].append(a)
    def rooted(v, p):
        return "(" + "".join(sorted(rooted(w, v) for w in adj[v] if w != p)) + ")"
    return min(rooted(v, 0) for v in adj)   # min over all roots: a complete invariant

def down(n, E):
    deg = Counter(); [deg.update([a, b]) for a, b in E]
    res = set()
    for u in range(1, n + 1):
        if deg[u] == 1:
            E2 = [(a - (a > u), b - (b > u)) for a, b in E if u not in (a, b)]
            res.add(canon(n - 1, E2))
    return res

def Edist(P, Q):
    n = len(P) + 1
    qe = set(edges(Q))
    best = 99
    for x in range(1, n + 2):
        sh = lambda a: a + 1 if a >= x else a
        best = min(best, sum((sh(a), sh(b)) not in qe for a, b in edges(P)))
    return best

N = int(sys.argv[1])
PL = {m: placements(m) for m in range(2, N + 1)}
SH = {m: [canon(m, edges(p)) for p in PL[m]] for m in PL}
DN = {m: [down(m, edges(p)) for p in PL[m]] for m in PL if m > 2}
for c in (0, 1):
    reach = {2: [0]}
    out = []
    for m in range(3, N + 1):
        new = [j for j, Q in enumerate(PL[m])
               if any(SH[m - 1][i] in DN[m][j] and Edist(PL[m - 1][i], Q) <= c for i in reach[m - 1])]
        reach[m] = new
        out.append(f"m={m}: {len(new)} placements, {len(set(SH[m][j] for j in new))}/{len(set(SH[m]))} trees")
    print(f"E<={c}: " + " | ".join(out)); sys.stdout.flush()

# E0 + rail slide (RS) menu, defined directly: Q = P' - e + g + f with f the only bracket at the new cell x
# and g = e moved one step along its own rail.
def rs_or_e0(P, Q):
    n = len(P) + 1
    qe = set(edges(Q))
    for x in range(1, n + 2):
        sh = lambda a: a + 1 if a >= x else a
        pe = {(sh(a), sh(b)) for a, b in edges(P)}
        D, A = pe - qe, qe - pe
        atx = [e for e in qe if x in e]
        if len(atx) != 1: continue
        if not D and A == set(atx): return True
        if len(D) == 1 and len(A) == 2 and atx[0] in A:
            (a, b), = D
            g, = A - {atx[0]}
            if g in ((a + 1, b + 1), (a - 1, b - 1)): return True
    return False
reach = {2: [0]}; out = []
for m in range(3, N + 1):
    new = [j for j, Q in enumerate(PL[m]) if any(SH[m - 1][i] in DN[m][j] and rs_or_e0(PL[m - 1][i], Q) for i in reach[m - 1])]
    reach[m] = new
    out.append(f"m={m}: {len(new)} placements, {len(set(SH[m][j] for j in new))} trees")
print("E0+RS: " + " | ".join(out))
