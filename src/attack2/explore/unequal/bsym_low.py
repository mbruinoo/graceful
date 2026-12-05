"""(J,B,M0): seam forced at p = 2K (K = JB): labels 1..2K are the hubs and one leaf per hub
(lengths 1..K); everything else above. Prints the top gadget."""
import sys
from tsat import solve, sym, show_sym
from check import check_banana_BM
from ublocks import realize
def make_extra(K):
    def ex(md, lab, ln, par, verts):
        n = len(lab); m = n - 1
        mids = [v for v in range(1, n) if par[v] == 0]
        hubs = [v for v in range(1, n) if par[v] in mids]
        p = 2 * K
        for h in hubs: md.Add(lab[h] <= p)
        for x in mids: md.Add(lab[x] > p)
        for v in range(1, n):
            up = md.NewIntVar(0, m, ""); md.AddMaxEquality(up, [lab[v], lab[par[v]]])
            b = md.NewBoolVar("")
            md.Add(up > p).OnlyEnforceIf(b); md.Add(up <= p).OnlyEnforceIf(b.Not())
            md.Add(ln[v] > p - K).OnlyEnforceIf(b); md.Add(ln[v] <= p - K).OnlyEnforceIf(b.Not())
        md.Add(sum(lab[h] for h in hubs) == K * K)
        sg = [md.NewIntVar(1, K, "") for h in hubs]; pi = [md.NewIntVar(1, K, "") for h in hubs]
        md.AddAllDifferent(sg); md.AddAllDifferent(pi)
        for i, h in enumerate(hubs): md.Add(pi[i] - sg[i] == lab[h] - K)
    return ex
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for spec in sys.argv[2:]:
        J, B, M = map(int, spec.split(','))
        r = solve(sym(J, B, M), secs, extra=make_extra(J * B))
        if r is None or r == "UNKNOWN": print((J, B, M), r, flush=True); continue
        st = show_sym(J, B, M, *r); assert check_banana_BM(J, B, M, st) is None
        H = [h for x, hs in st for h, L in hs]
        print((J, B, M), "realizable:", realize([h - J * B for h in H]) is not None, flush=True)
        for x, hs in st:
            print("   mid", x, [(h, x - h, L, [abs(l - h) for l in L]) for h, L in hs])
