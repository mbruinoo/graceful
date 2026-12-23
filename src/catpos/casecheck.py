"""casecheck.py LO HI : the cut chosen exactly as in section 4 of THEOREM.md, tested against U1-U5 of section 3, for all words of class S with LO..HI letters and every node v."""
import sys
from collections import Counter
class W:
    def __init__(s, w, eO):  # eO: steps (from 1) with parity eO are on side O
        s.w = w; s.L = len(w); s.eO = eO; s.a = " " + w
    def onO(s, k): return k % 2 == s.eO
    def rev(s): return W(s.w[::-1], (s.L + 1 - s.eO) % 2)
    def one(s, k): return s.a[k] == "1"
    def z(s, a, b): return sum(1 for k in range(a, b + 1) if s.a[k] == "0" and not s.onO(k))
    def inn(s, a, b): return sum(1 for k in range(a, b + 1) if s.a[k] == "0" and 1 < k < s.L)
    def eps(s): return int(s.a[1] == "0" and s.onO(1)), int(s.a[s.L] == "0" and s.onO(s.L))
    def cnt(s, a, b, O): return sum((s.onO(k) == O) + (s.one(k) and s.onO(k) != O) for k in range(a, b + 1))
def tight(w, s, leaf):  # 1 left, 2 right, 0
    z = w[1:-1].count("0")
    if z > 1: return 0
    for e, u, p in ((1, w, s), (2, w[::-1], len(w) + 1 - s)):
        if z == 1 and ((leaf and p == 2 and u[2] == "0") or (not leaf and p == 1 and u[:2] == "00") or (leaf and p == 1 and u[1] == "0")): return e
        if z == 0 and leaf and p == 1: return e
    return 0
def usable(q, s, leaf, c):
    """U1-U5 for v in y"""
    L = q.L
    if not (2 <= c <= L - 2 and c <= s - 2): return "range"
    RO = q.onO(s) != leaf; PO = q.onO(c)
    Rx, Ry = q.cnt(1, c, RO), q.cnt(c + 1, L, RO); Px = q.cnt(1, c, PO); Qy = q.cnt(c + 1, L, not PO)
    if Rx > Ry: return "U1"
    if Qy - Px > 5: return "U2"
    xi = q.inn(2, c - 1); yi = q.inn(c + 2, L - 1); vb = (not leaf and not q.one(s) and 1 < s < L)
    if not q.one(c) and not (xi or q.a[1] == "0"): return "U3"
    if not q.one(c + 1) and not (yi - vb > 0 or (q.a[L] == "0" and not vb)): return "U4"
    k = tight(q.w[c:], s - c, leaf)
    if k and not q.one(c + 1): return "U5"
    if k and not (xi or (k == 2 and Ry >= Rx + 2)): return "U5"
    return ""
def Efirst(q, cs): return next(c for c in cs if not q.onO(c))
def choose(q, s, leaf):
    """returns (word or its mirror image, step, c, case)"""
    L = q.L; R = q.rev(); m = lambda c, t: (R, L + 1 - s, L - c, t)  # cut after letter c, seen from the right
    k = tight(q.w, s, leaf)
    if k == 1: a = choose(R, L + 1 - s, leaf); return a
    if k == 2: return (q, s, (L - 1) // 2 - 1 if L % 2 else L // 2 - 2, "tight")
    e1, e2 = q.eps(); RE = q.onO(s) == leaf
    if RE:
        if 2 * s < L + 1: return choose(R, L + 1 - s, leaf)
        up = L // 2 - 1 if L % 2 == 0 else (L - 3) // 2; c = up if not q.onO(up) else up - 1
        if L % 2 and c == (L - 5) // 2 and e1 and q.z(c + 1, L) == 0:
            if 2 * s >= L + 3: return (q, s, (L - 1) // 2, "1'a")
            if q.z(1, up) <= 2: return (q, s, up, "1'b")
            return m(L - (L - 5) // 2, "1'c")
        if q.one(c) or q.inn(2, c - 1) or q.a[1] == "0": return (q, s, c, "1")
        if c == up:
            if L % 2 == 0 or q.z(c - 1, L) >= 2: return (q, s, c - 2, "2up")
            if 2 * s >= L + 3: return (q, s, c + 1, "2up+1")
            h = next(h for h in ((L - 3) // 2, (L - 5) // 2) if not q.onO(L + 1 - h)); return m(L - h, "2up right")
        if q.one(c + 2): return (q, s, c + 1, "2low+1")
        if s >= c + 4:
            if not (L % 2 == 0 and e2): return (q, s, c + 2, "2low+2")
            if q.z(c + 3, L) == 0: return (q, s, c + 1, "2low+1 again")
            return (q, s, c - 2, "2low-2")
        assert s == c + 3
        if q.one(c + 6) or q.inn(c + 7, L - 1) or q.a[L] == "0": return m(c + 5, "2low right6")
        return m(c + 4, "2low right5")
    g = lambda c: 2 * c - L - q.z(1, c) + q.z(c + 1, L); c1 = max(c for c in range(L + 1) if g(c) <= 0); g1 = g(c1); assert g1 in (0, -1) and q.one(c1 + 1)
    U3l = lambda c: q.one(c) or q.inn(2, c - 1) or q.a[1] == "0"; U3r = lambda c: q.one(c + 1) or q.inn(c + 2, L - 1) or q.a[L] == "0"
    if s >= c1 + 2: c = Efirst(q, (c1, c1 - 1)); return (q, s, c, "a") if U3l(c) and not (not q.one(c) and not q.inn(2, c - 1) and g(c) >= -1) else (q, s, c - 2, "a-2")
    if s <= c1:
        c2 = c1 + 1
        if not q.onO(c2 + 1): return m(c2, "b") if U3r(c2) and not (not q.one(c2 + 1) and not q.inn(c2 + 2, L - 1) and g(c2) <= 1) else m(c2 + 2, "b+2")
        if U3r(c2 + 1): return m(c2 + 1, "b1")
        if g1 == -1: return m(c2 + 3, "b1+2")
        return m(c1, "b1 c1") if s <= c1 - 1 else (q, s, c1 - 2, "b1 left")
    if not q.onO(s): return (q, s, c1 - 1, "cE") if U3l(c1 - 1) else (q, s, c1 - 3, "cE-2")
    if not q.one(c1): return (q, s, c1 - 2, "c0") if U3l(c1 - 2) else (q, s, c1 - 4, "c0-2")
    if not (g1 == -1 and e1 and q.z(1, c1 - 2) == 0):
        if U3l(c1 - 2): return (q, s, c1 - 2, "c1")
        return (q, s, c1 - 1, "c1-1") if q.z(c1, L) <= 3 + e2 + g1 else m(c1 + 3, "c1 right3")
    return m(c1 + 3, "c1* right3") if U3r(c1 + 3) else m(c1 + 2, "c1* right2")
def words(L, eO):
    I = [k for k in range(2, L) if k % 2 != eO]
    for b in range(1 << len(I)):
        w = ["1"] * (L + 1)
        for i, k in enumerate(I):
            if b >> i & 1: w[k] = "0"
        for f in "01":
            for l in "01": w[1] = f; w[L] = l; yield b, "".join(w[1:])
if __name__ == "__main__":
    for L in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        C = Counter(); F = Counter(); ex = {}
        for eO in (0, 1):
            for b, w in words(L, eO):
                q = W(w, eO)
                if b == 0:
                    if q.eps() == (1, 1): continue     # sides are named the other way
                for s in range(1, L + 1):
                    for leaf in (False, True)[:1 + (w[s - 1] == "1")]:
                        a, t, c, case = choose(q, s, leaf); r = usable(a, t, leaf, c); C[case] += 1
                        if r: F[case, r] += 1; ex.setdefault((case, r), (w, eO, s, leaf, c))
        print("L=%d checked %d failures %d" % (L, sum(C.values()), sum(F.values())), dict(C), {k: (v, ex[k]) for k, v in F.items()}); sys.stdout.flush()
