"""(J,B,M0) with a ROW: a seam p (all hubs <= p < all mids; an edge's upper end > p iff its
length > p-K, K=JB), and the labels p+1..p+K are leaves of K different hubs (so p+K is a seam
too and the row can be repeated: Lemma U1). Usage: python3 bsym_row.py SECS J,B,M0 ..."""
import sys
from ortools.sat.python import cp_model
from tsat import solve, sym, show_sym
from check import check_banana_BM
def make_extra(K):
    def ex(md, lab, ln, par, verts):
        n = len(lab); m = n - 1
        mids = [v for v in range(1, n) if par[v] == 0]
        hubs = [v for v in range(1, n) if par[v] in mids]
        leaves = [v for v in range(1, n) if par[v] in hubs]
        p = md.NewIntVar(1, m, "p")
        for h in hubs: md.Add(lab[h] <= p)
        for x in mids: md.Add(lab[x] > p + K)
        for v in range(1, n):  # edge v-par[v]; upper end is max label
            up = md.NewIntVar(0, m, ""); md.AddMaxEquality(up, [lab[v], lab[par[v]]])
            b = md.NewBoolVar("")
            md.Add(up > p).OnlyEnforceIf(b); md.Add(up <= p).OnlyEnforceIf(b.Not())
            md.Add(ln[v] > p - K).OnlyEnforceIf(b); md.Add(ln[v] <= p - K).OnlyEnforceIf(b.Not())
        # row: for each hub exactly one leaf with label in (p, p+K]
        for h in hubs:
            bs = []
            for l in leaves:
                if par[l] != h: continue
                b = md.NewBoolVar(""); bs.append(b)
                md.Add(lab[l] > p).OnlyEnforceIf(b); md.Add(lab[l] <= p + K).OnlyEnforceIf(b)
                c1 = md.NewBoolVar("")
                md.Add(lab[l] <= p).OnlyEnforceIf(c1); md.Add(lab[l] > p + K).OnlyEnforceIf(c1.Not())
                # b false -> outside the window: either <= p or > p+K
                c2 = md.NewBoolVar("")
                md.Add(lab[l] > p + K).OnlyEnforceIf(c2)
                md.AddBoolOr([b, c1, c2])
            md.Add(sum(bs) == 1)
    return ex
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for spec in sys.argv[2:]:
        J, B, M = map(int, spec.split(','))
        r = solve(sym(J, B, M), secs, extra=make_extra(J * B))
        if r is None or r == "UNKNOWN": print((J, B, M), r, flush=True); continue
        st = show_sym(J, B, M, *r); assert check_banana_BM(J, B, M, st) is None
        print((J, B, M), st, flush=True)
