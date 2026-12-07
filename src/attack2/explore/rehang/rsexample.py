import sys
sys.argv = ["brute.py", "7"]
src = open("/home/user/graceful/src/attack2/explore/rehang/brute.py").read().split("N = int(sys.argv[1])")[0]
exec(src)
def draw(pos):
    m = len(pos) + 1; rows = []
    for k in range(m - 1, 0, -1):
        a = pos[k - 1]; b = a + k
        row = [" "] * (3 * m)
        for i in range(1, m + 1): row[3 * i - 2] = "."
        row[3 * a - 2] = "|"; row[3 * b - 2] = "|"
        for i in range(3 * a - 1, 3 * b - 2): row[i] = "_"
        rows.append(f"{k:3d} " + "".join(row))
    rows.append("    " + "".join(f"{i:<3d}" for i in range(1, m + 1)))
    return "\n".join(rows)
PL = {m: placements(m) for m in range(2, 8)}
# E0-reachable sets
reach = {2: [PL[2][0]]}
for m in range(3, 8):
    reach[m] = [Q for Q in PL[m] if any(Edist(P, Q) == 0 and canon(m-1, edges(P)) in down(m, edges(Q)) for P in reach[m-1])]
m = int(sys.argv[1]) if False else 7
cnt = 0
for Q in PL[m]:
    if Q in reach[m]: continue
    for P in reach[m-1]:
        n = m - 1
        for x in range(2, n + 1):   # interior cell
            sh = lambda a: a + 1 if a >= x else a
            pe = {(sh(a), sh(b)) for a, b in edges(P)}; qe = set(edges(Q))
            D, A = pe - qe, qe - pe
            atx = [e for e in qe if x in e]
            if len(atx) != 1 or len(D) != 1 or len(A) != 2 or atx[0] not in A: continue
            (a, b), = D; g, = A - {atx[0]}
            if g not in ((a + 1, b + 1), (a - 1, b - 1)): continue
            # faithful: Q - x isomorphic to T(P)
            E2 = [(u - (u > x), v - (v > x)) for u, v in edges(Q) if x not in (u, v)]
            if canon(n, E2) != canon(n, edges(P)): continue
            cnt += 1
            if cnt <= 2:
                print(f"P (E0-reachable, {n} labels), cell x={x}, bracket {a-(a>x)}-{b-(b>x)} (old labels) slides to {g}; leaf bracket {atx[0]}")
                print(draw(P)); print("Q:"); print(draw(Q)); print()
print("count", cnt)
