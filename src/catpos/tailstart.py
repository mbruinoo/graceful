"""tailstart.py LO HI COUNT SEED : one start for all long stuck tails of X, X a random word of class S, by one cut.
R = side of v.  Cut X = x1|r with z = last node of x1 on side R, a = nodes of x1 on R, P = nodes of x1 on the other side, h = a - P >= 0.  Tail t0 chosen so that r+tail has a+1 nodes on R: then v on place 0 of the inner half is in the middle (R0 = 2a+1).
Inner half: zigzag from v (sums 0,1,2,... walking along the tail).  Outer half: any labelling with z on the depth that u's place asks for.  Tail edge number h (from v, from 0) has sum |x1| + h = 2a = R0 - 1: the edge of the insertion rule.
Reports the least tail length from which this settles all stuck tails, against the sizes of X."""
import sys, random, subprocess
from tailinsert import insert, ok
def tree(w):
    L = len(w); lv = [i for i in range(L) if w[i] == "1"]; return [(i, i + 1) for i in range(L - 1)] + [(i, L + k) for k, i in enumerate(lv)], [i % 2 for i in range(L)] + [1 - i % 2 for i in lv]
def zigzag(w):
    """from the last node; at a leafed node the leaf goes before the next spine node"""
    L = len(w); E, S = tree(w); lf = {}; k = L
    for i in range(L):
        if w[i] == "1": lf[i] = k; k += 1
    c = [0, 0]; P = [0] * len(S)
    for i in range(L - 1, -1, -1):
        if i == L - 1 or True:
            P[i] = c[S[i]]; c[S[i]] += 1
        if i in lf: P[lf[i]] = c[S[lf[i]]]; c[S[lf[i]]] += 1
    return P
FIX = True; second = [0]
def lone(x1):
    """is the last node of x1 the only one with two neighbours? then it takes only even places"""
    L = len(x1); return [i for i in range(L) if (i > 0) + (i < L - 1) + int(x1[i]) == 2] == [L - 1]
def inner(r, t0, a, even):
    """r + tail with v on place 0: the tail in zigzag outside, r inside with its last node on place 0 of its side and u = first node not on the last place"""
    E, S = tree(r); L = len(r); m = S.count(S[0])
    for pr in (0, 1):
        l = subprocess.run(["out/request", "3000", "4000"], input="%s %d 0 2 0 1 %d -1\n" % (r, L - 1, pr), capture_output=True, text=True).stdout.split("\n"); l = [x for x in l if " :" in x][0].split(" :")[1].split()
        if l[0] in ("open", "none"): continue
        A = list(map(int, l)); w = r + "0" * t0; E2, S2 = tree(w); P = [0] * len(S2); T = [(L + i) for i in range(t0)]; cnt = [0, 0]
        for i in reversed(T): P[i] = cnt[S2[i]]; cnt[S2[i]] += 1
        for i in range(L): P[i] = A[i] + cnt[S2[i]]
        for i in range(r.count("1")): P[L + t0 + i] = A[L + i] + cnt[S2[L + t0 + i]]
        assert ok(E2, S2, P)
        if P[0] > a - 1 or (even and (a - 1 - P[0]) % 2): continue
        second[0] += 1; return P
def starts(X, vs):
    """all cuts for X with v on side vs (parity of its step): (c, t0, h, a, depth)"""
    out = []; E, S = tree(X); L = len(X); lx = L
    for c in range(2, L):
        if (c - 1) % 2 != vs: continue
        x1, r = X[:c], X[c:]; S1 = tree(x1)[1]; a = S1.count(vs); P = len(S1) - a; h = a - P; rr = sum((c + i) % 2 == vs or ch == "1" for i, ch in enumerate(r))
        if h < 0: continue
        need = a + 1 - rr       # tail nodes on side vs; tail starts at step L, ends on side vs
        if need < 1: continue
        t0 = 2 * need - (1 if L % 2 == vs else 0)
        if t0 < h + 1: continue
        y = r + "0" * t0; Py = zigzag(y); d = Py[0]
        if d > a - 1:                                      # zigzag asks for a depth one too large: label r with its last node on place 0 and u not last (second way)
            if FIX: out.append((c, t0, h, a, None, None))
            continue
        out.append((c, t0, h, a, d, Py))
    return out
if __name__ == "__main__":
    LO, HI, C, sd = map(int, sys.argv[1:5]); R = random.Random(sd); cases = []; none = []; tot = 0
    while tot < C:
        m = R.randrange(LO, HI + 1); e = R.randrange(2); q = R.choice((0, .1, .3, .6, .9, 1)); X = R.choice("01")
        while len(X) + X.count("1") < m - 2: X += "0" if len(X) % 2 == e and R.random() < q else "1"
        X += "1"; vs = R.randrange(2); E, S = tree(X); r, o = S.count(vs), S.count(1 - vs); s = r - o + (1 if len(X) % 2 == vs else 0)   # difference with a tail ending on vs
        if s <= 0: continue
        tot += 1; best = None
        for z in sorted(starts(X, vs), key=lambda z: (z[5] is None, z[1] + 4 * (z[3] + 1 - (z[2] + 1) // 2))):
            c, t0, h, a, d, Py = z; ev = lone(X[:c])
            if Py is None: Py = inner(X[c:], t0, a, ev)
            if Py is None or (ev and (a - 1 - Py[0]) % 2): continue
            best = (X, vs, c, t0, h, a, Py[0], Py); break
        if best: cases.append(best)
        else: none.append((X, vs))
    print("  second way used", second[0])
    req = []
    for X, vs, c, t0, h, a, d, Py in cases: req.append("%s %d %d 0 0 5 -1 -1" % (X[:c], c - 1, a - 1 - d))
    res = subprocess.run(["out/request", "3000", "4000"], input="\n".join(req) + "\n", capture_output=True, text=True).stdout.split("\n"); D = {l.split(" :")[0]: l.split(" :")[1].split() for l in res if " :" in l}
    good = bad = nol = 0; ratio = []; ins = 0; nl = []
    for q, (X, vs, c, t0, h, a, d, Py) in zip(req, cases):
        A = D[q]
        if A[0] in ("open", "none"): nol += 1; nl.append((X[:c], c - 1, a - 1 - d, A[0])); continue
        x1 = X[:c]; w = X + "0" * t0; E, S = tree(w); L = len(w); S1 = tree(x1)[1]; cnt = [S1.count(0), S1.count(1)]; pl = [0] * len(S); A = list(map(int, A)); n1 = x1.count("1")
        for i in range(c): pl[i] = A[i]
        for i in range(n1): pl[L + i] = A[c + i]
        ly = L - c
        for i in range(ly): pl[c + i] = Py[i] + cnt[S[c + i]]
        for i in range(w.count("1") - n1): pl[L + n1 + i] = Py[ly + i] + cnt[S[L + n1 + i]]
        v = L - 1; f = ok(E, S, pl) and pl[v] * 2 == S.count(vs) - 1; u, t = v - h, v - h - 1; x, y = (u, t) if S[t] == vs else (t, u); f = f and pl[x] + pl[y] == S.count(vs) - 1; bad += not f; good += f
        p = pl[x]; k = t0 + 4 * (p + 1); e, SX = tree(X); ratio.append((k / (2 * SX.count(vs)), k - 2 * SX.count(vs)))
        if p + 1 <= 10:
            Z = insert(E, S, pl, x, y, p + 1); bad += not ok(*Z); ins += 1
    print("X of %d to %d nodes: %d cases, no cut %d, outer half not found %d, start built and checked %d, wrong %d, insertions checked %d; settled from tail >= 2*(X on v's side) + %s" % (LO, HI, tot, len(none), nol, good, bad, ins, (min(r[1] for r in ratio), max(r[1] for r in ratio)))); print("  no cut:", none, "not found:", nl[:4])
