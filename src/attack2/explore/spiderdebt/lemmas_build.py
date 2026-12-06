# Run the lower-bound lemmas on given builds (lines "k=.. build: ..." as printed by sd).
import sys, re
for line in sys.stdin:
    if not line.startswith('build'): continue
    br = [(int(a), int(b)) for a, b in re.findall(r"[a-zA-Z](\d+)-(\d+)", line)]
    m = len(br); k = m // 2
    deg = {}
    for a, b in br: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
    cl = [v for v in deg if deg[v] == k][0]
    used = set(br[0]); D = 0; steps = []
    for i, (p, c) in enumerate(br[1:]):
        L = m - 1 - i
        a, b = sorted((p, c)); D = max(D, sum(1 for z in used if a < z < b)); used.add(c); steps.append((L, p, c))
    cs = [(L, c - cl) for L, p, c in steps if p == cl and L >= 2 * D + 2]
    dirs = set(1 if s > 0 else -1 for L, s in cs)
    assert len(dirs) <= 1, "centre direction lemma fails"
    sgn = dirs.pop()
    rl = lambda x: sgn * (x - cl)
    A = {L: c for L, p, c in steps if p == cl and L >= 2 * D + 2}
    tip = {p: (L, c) for L, p, c in steps if p != cl}
    Ap = []
    for L, x in A.items():
        ell, t = tip[x]
        if rl(t) > rl(x): assert ell <= 2 * D + 1, "tip direction lemma fails"
        elif ell >= 2 * D + 2: Ap.append((L, ell, rl(t)))
    S = [(L, min(r, ell)) for L, ell, r in Ap]
    for L, s in S: assert sum(1 for z in A if L - s < z < L) <= D, "(P) fails"
    for tau in range(m + 1): assert sum(1 for L, s in S if L - s < tau < L) <= D + 1, "cover fails"
    n = len(Ap); tot = sum(s - 1 for L, s in S)
    print(f"k={k} D={D} |A|={len(A)} n=|A'|={n} >= k-4D-3={k-4*D-3}; sum(s-1)={tot} <= (D+1)(2k-1)={(D+1)*(2*k-1)}")
