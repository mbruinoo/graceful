"""Follow the argument of MIDDLE.md on large words: cut, or four pieces at the windows the argument names, or 'last crossing near the end' (left to nearend.cpp).
Every layout goes through cert() and by_T() of check_tri.py.   usage: follow.py words nodes C pairs seed [S]"""
import sys, random
from collections import Counter
from check_tri import cnt, cert, by_T, info
def pre(w):
    A, B = [0], [0]
    for i, c in enumerate(w):
        own, oth = (2, 1) if c == "2" else (1, int(c)); A.append(A[-1] + (oth if i % 2 else own)); B.append(B[-1] + (own if i % 2 else oth))
    return A, B
def layout_cut(w, A, T, p, q):  # T: counts on the side of the last spine node
    for i in range(1, len(w)):
        dl, ep = A[i] - 1 - p, q - T[i]
        if dl < 0 or ep < 0 or (min(dl, ep) == 0 and max(dl, ep) > 4): continue
        if i and (A[i] == A[i - 1] and T[i] == T[i - 1]): continue
        s = (i - 1) % 2; side = cnt(w[:i])[s]
        for d in ([1, 2, 3, 4] if min(dl, ep) else [5, 6]):
            P = [(w[:i], p, side - 1 - d), (w[i:], d, ep)]
            if all(by_T(*x) for x in P): return ["L", p, q, 0, 2, i, 0, p, side - 1 - d, 1, d, ep], P
    return None
def window(w, A, B, p, q, E=30, J=7):  # the seven windows of the argument; -> layout, 'near', or 'no room'
    L = len(w); j = 0; win = []
    for i in range(1, L):
        j = max(j, i)
        while j < L and A[j] - A[i] <= p: j += 1
        if A[j] - A[i] <= p: break
        win.append((i, j))
    c = [k for k, (i, j) in enumerate(win) if B[L] - B[i] >= q + E and (A[L] - A[j]) + (B[L] - B[j]) >= E]
    if not c: return "near"
    ax, bx = cnt(w[0]); why = "near"
    if any(B[j] - B[i] > q for i, j in win[max(0, c[-1] - J + 1):c[-1] + 1]): return "near"
    for i, j in reversed(win[max(0, c[-1] - J + 1):c[-1] + 1]):
        k = j
        while A[k] - A[i] > p: k -= 1
        while A[k] - A[i] == p and B[k] - B[i] > q - 1: k -= 1
        if A[k] - A[i] != p: why = "no good window"; continue
        ay, by, bm = A[L] - A[k], B[L] - B[k], B[k] - B[i]; q1 = q - bm - bx
        if not (p >= by + bx + 1 and bm >= ay + ax + 1 and B[i] - bx >= ay + ax): return "no room"
        s, v = (i - 1) % 2, (k - 1) % 2; vx = (ax, bx)[v]; m = (p, bm)
        h = 5 if q1 == 0 else next(h for h in (2, 3) if h != q1); d2 = h - vx; d1 = (ax, bx)[s] + (ay, by)[s]
        P = [(w[0], 0, 0), (w[1:i], ay + ax - 1, 0), (w[i:k], m[1 - s] - 1 - d1, m[v] - 1 - d2), (w[k:], h, q1)]
        z = ["L", p, q, 0, 4, 1, i, k]
        for o, (_, e, f) in zip((1, 3, 0, 2), P): z += [o, e, f]
        return z, P[1:]
    return why
def ask(w, p, q):
    A, B = pre(w); r = w[::-1]; Ar, Br = pre(r); a, b = A[-1], B[-1]; reads = [(w, A, B, p, q, 0), (r, Ar, Br, q, p, 1)]
    reads += [(x[0], x[1], x[2], x[1][-1] - 1 - x[3], x[2][-1] - 1 - x[4], x[5] + 2) for x in reads[:2]]
    for x in reads[:2]:  # the other two readings give the same cuts
        z = layout_cut(*x[:5])
        if z: return "cut", x[0], z
    use = reads[:2] if 2 * (p + q) >= a + b - 2 else reads[2:]; got = []
    for x in use:
        z = window(*x[:5])
        if not isinstance(z, str): return "four pieces", x[0], z
        got.append(z)
    return ("near the end" if "near" in got else "FAIL " + "/".join(got)), None, None
def rand(g, n, S):
    pats = ["10", "01", "12", "21", "1021", "2100", "112", "1002", "221", "1", "20", "R", "R", "11112", "20201"]; w = ""; m = 0
    while m < n:
        P = g.choice(pats); t = m + n // g.choice((2, 3, 5, 9))
        while m < min(n, t):
            c = g.choice("012") if P == "R" else P[len(w) % len(P)]
            while w[-2:] + c == "000" or (w + c)[-S:] in ("1" * S, ("20" * S)[:S], ("02" * S)[:S]): c = g.choice("012")
            w += c; m += int(c) + 1
    return w
if __name__ == "__main__":
    N, n, C, K, seed = map(int, sys.argv[1:6]); S = int(sys.argv[6]) if len(sys.argv) > 6 else 6; g = random.Random(seed); H = Counter()
    for _ in range(N):
        w = rand(g, n, S)
        if len(w) % 2: w = w[:-1]
        a, b = cnt(w)
        for _ in range(K):
            if g.random() < .5: p, q = g.randrange(C, a - C), g.randrange(C, b - C)
            else:  # near the profile of some window: rarely a cut
                A, B = pre(w); i = g.randrange(len(w)); k = g.randrange(i, len(w)); p, q = A[k] - A[i], B[k] - B[i] + g.randrange(-3, 4)
                if not (C <= p < a - C and C <= q < b - C): continue
            kind, x, z = ask(w, p, q)
            if z:
                c = cert(x, [str(t) for t in z[0]]); ok = c is not None and all(y in c for y in z[1]) and all(by_T(*y) for y in z[1]); H[kind + ("" if ok else " BAD")] += 1
            else: H[kind] += 1
            if kind.startswith("FAIL") and H["shown"] < 3: H["shown"] += 1; print(kind, len(w), a, b, p, q, w[:80])
    print(f"{N} words of about {n} nodes, C={C}, no stretch of {S}:", dict(H))
