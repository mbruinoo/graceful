"""Independent referee check of src/attack2/explore/cpsum/REPORT.md (CP(h,s) explicit solutions).

Re-implements identity, R7 and the slide construction from the REPORT text only (piece lists for
G and T(t) are stated in the REPORT's "Low patches"/"Top patches" lines; slide.py is NOT imported).
Every solution is checked against the ORIGINAL definition of CP(h,s), not the (n,q) form:
    n = 2h+1-s, c = n+1, sums {i+sigma(i)} = [c-h, c+h] minus {c-s+1, c-s+3, ..., c+s-1}.

usage: python3 referee.py H NMAX      (defaults 400 120)
"""
import sys


def cp_target(h, s):
    n = 2*h + 1 - s; c = n + 1
    removed = {c - s + 1 + 2*j for j in range(s)}
    return n, sorted(x for x in range(c - h, c + h + 1) if x not in removed)


def is_cp(h, s, sig):
    n, T = cp_target(h, s)
    if len(sig) != n or sorted(sig) != list(range(1, n+1)): return False
    if sorted(sig.values()) != list(range(1, n+1)): return False
    return sorted(i + y for i, y in sig.items()) == T


def hs_from_nq(n, q):
    return n - q, n + 1 - 2*q          # h = n - q, s = n + 1 - 2q


def par(q):
    Q, e = divmod(q, 2)
    r = 2*Q - 1 + 2*e
    return Q, e, r, Q + r, r - Q        # Q, e, r, p, g


def from_pieces(P):
    """P = list of (a, b, d); empty pieces (b = a-1) allowed; negative lengths -> None."""
    sig = {}
    for a, b, d in P:
        if b < a - 1: return None
        for i in range(a, b + 1):
            if i in sig: return None
            sig[i] = i + d
    return sig


# ---- Rule 2: R7 (REPORT table) ----
def r7_pieces(n, q, L):
    Q, e, r, p, g = par(q)
    return [(1, n-2*Q-2*L, 2*Q+2*L),
            (n-2*Q-2*L+1, Q, 2*L),
            (Q+1, n+1-2*e-2*Q-L, 2*e-1),
            (n+2-2*e-2*Q-L, 2*n+1-2*e-5*Q-2*L, 6*Q+2*L-2*n-2+4*e),
            (2*n+2-2*e-5*Q-2*L, 2*n+1-2*e-4*Q-2*L, 6*Q+4*L-2*n-1+2*e),
            (2*n+2-2*e-4*Q-2*L, n-L, 4*Q+2*L-2*n-1+2*e),
            (n-L+1, n, -2*Q)]


def r7_admissible(n, q, L):
    return all(b >= a - 1 for a, b, d in r7_pieces(n, q, L))


def r7_L_range_formula(n, q):
    """my hand-derived admissible set: max(0, ceil((n-3Q)/2), n+1-2e-4Q) <= L <= min(floor((n-2Q)/2), n-3Q-e)"""
    Q, e, r, p, g = par(q)
    lo = max(0, -(-(n-3*Q)//2), n+1-2*e-4*Q)
    hi = min((n-2*Q)//2, n-3*Q-e)
    return set(range(lo, hi+1))


# ---- Rule 3: slide (REPORT "Rule 3") ----
def low_patch(q, u):
    Q, e, r, p, g = par(q)
    if u == 'G':
        if e == 0:
            P = [(1, Q, r), (Q+1, 2*Q-1, 0), (2*Q, 3*Q-1, 2*r), (3*Q, 4*Q-2, 0), (4*Q-1, 5*Q-2, -2*r)]
            return p + 2*Q - 1 + 2*e, P
        P = [(1, Q+1, 2*Q), (Q+2, 2*Q+1, -1), (2*Q+2, 3*Q+1, 2*r), (3*Q+2, 4*Q+2, 0), (4*Q+3, 5*Q+2, -2*r)]
        return p + 2*Q - 1 + 2*e, P
    return p + u, [(1, u, r), (u+1, Q+u, 2*r), (Q+u+1, 2*Q, 2*e-1), (2*Q+1, p+u, -2*Q)]


def top_patch(q, t):
    Q, e, r, p, g = par(q)
    return r + 1 + t, [(1, Q-1-t, r+2+2*t), (Q-t, r, 2+2*t), (r+1, r+1+t, -r)]


def patch_ok(J, P, images, sums):
    sig = from_pieces(P)
    if sig is None or sorted(sig) != list(range(1, J+1)): return False
    return sorted(sig.values()) == sorted(images) and sorted(i+y for i, y in sig.items()) == sorted(sums)


def slide_build(n, q, u, t, m):
    Q, e, r, p, g = par(q)
    J1, LP = low_patch(q, u)
    J2, TP = top_patch(q, t)
    if J1 + J2 + m*p != n: return None
    low = from_pieces(LP); top = from_pieces(TP)
    if low is None or top is None: return None
    sig = dict(low)
    for k in range(m):
        a = J1 + k*p
        for i in range(a+1, a+Q+1): sig[i] = i + 2*r
        for i in range(a+Q+1, a+p+1): sig[i] = i - 2*Q
    for x, y in top.items():
        sig[n+1-x] = n+1-y
    return sig


def slide_choices(q):
    Q, e, r, p, g = par(q)
    return [(u, t) for u in list(range(Q+1)) + ['G'] for t in range(-1, Q)]


def slide_find(n, q):
    Q, e, r, p, g = par(q)
    for u, t in slide_choices(q):
        J1 = low_patch(q, u)[0]; J2 = top_patch(q, t)[0]
        if n - J1 - J2 >= 0 and (n - J1 - J2) % p == 0:
            return slide_build(n, q, u, t, (n - J1 - J2)//p)
    return None


def solve(h, s):
    n, q = 2*h + 1 - s, h + 1 - s
    if q <= 1: return 'I', {i: i for i in range(1, n+1)}
    Q, e, r, p, g = par(q)
    if n <= 5*Q - 1 + 4*e: return 'R', from_pieces(r7_pieces(n, q, -(-(n-3*Q)//2)))
    return 'S', slide_find(n, q)


def main():
    H = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 120

    # 0. (n,q) reformulation == CP target, all h <= H
    bad = 0
    for h in range(1, H+1):
        for s in range(h+2):
            n, q = 2*h+1-s, h+1-s
            Q, e, r, p, g = par(q)
            W = [2*Q+1+2*e+2*j for j in range(Q)]
            T = sorted([2*y for y in range(Q+1, n-Q+1)] + W + [2*n+2-w for w in W])
            if T != cp_target(h, s)[1]: bad += 1; print("REFORM FAIL", h, s)
    print(f"[0] (n,q) target == CP target for all h<={H}, 0<=s<=h+1: failures {bad}")

    # 1. rule map for small h
    for h in range(1, 9):
        print("   h=%d " % h + ' '.join(f"s{s}:{solve(h, s)[0]}" for s in range(h+2)))

    # 2. solve every (h,s), h <= H, check from the definition
    cnt = bad = 0; rules = {'I': 0, 'R': 0, 'S': 0}
    for h in range(1, H+1):
        for s in range(h+2):
            rule, sig = solve(h, s); cnt += 1; rules[rule] += 1
            if sig is None or not is_cp(h, s, sig): bad += 1; print("FAIL", h, s, rule)
    print(f"[2] solve(h,s) for all h<={H}, 0<=s<=h+1: {cnt} instances {rules}, failures {bad}")

    # 3. R7: admissible-L set equals the hand formula; every admissible L works; default-L range
    tot = bad = mism = rangebad = extbad = 0
    for q in range(2, NMAX+1):
        Q, e, r, p, g = par(q)
        for n in range(max(2*q-1, q+1), NMAX+1):
            Ls = {L for L in range(0, n+1) if r7_admissible(n, q, L)}
            if Ls != r7_L_range_formula(n, q): mism += 1; print("L-SET MISMATCH", n, q)
            Ld = -(-(n-3*Q)//2)
            if (Ld in Ls) != (n <= 5*Q-1+4*e): rangebad += 1; print("DEFAULT RANGE MISMATCH", n, q)
            Lx = max(Ld, n+1-2*e-4*Q)
            if (n <= 6*Q-2+4*e) and Lx not in Ls: extbad += 1; print("EXT FAIL", n, q)
            if (n > 6*Q-2+4*e) and Ls: extbad += 1; print("ADMISSIBLE BEYOND 6Q-2+4e", n, q, Ls)
            h, s = hs_from_nq(n, q)
            for L in Ls:
                tot += 1
                if not is_cp(h, s, from_pieces(r7_pieces(n, q, L))): bad += 1; print("R7 FAIL", n, q, L)
    print(f"[3] R7 every admissible L, CP cases n<={NMAX}: {tot} instances, failures {bad}; "
          f"L-set formula mismatches {mism}; default-range mismatches {rangebad}; ext-L problems {extbad}")

    # 4. patches as stand-alone lemmas, every q <= 2*NMAX
    bad = cnt = 0
    for q in range(2, 2*NMAX+1):
        Q, e, r, p, g = par(q)
        W = [2*Q+1+2*e+2*j for j in range(Q)]
        for u in list(range(Q+1)) + ['G']:
            J1, P = low_patch(q, u); cnt += 1
            img = list(range(1, J1-Q+1)) + list(range(J1+g+1, J1+r+1))
            if not patch_ok(J1, P, img, W + [2*y for y in range(Q+1, J1+1)]): bad += 1; print("LOW FAIL", q, u)
        for t in range(-1, Q):
            J2, P = top_patch(q, t); cnt += 1
            img = list(range(1, J2-r+1)) + list(range(J2-r+Q+1, J2+Q+1))
            if not patch_ok(J2, P, img, W + [2*y for y in range(Q+1, J2+1)]): bad += 1; print("TOP FAIL", q, t)
    print(f"[4] patch lemmas P'(J1) (F(u), G) and P(J2) (T(t)) for q<={2*NMAX}: {cnt} patches, failures {bad}")

    # 5. slide: every (u,t,m) with n <= NMAX; and coverage n >= p+r
    tot = bad = 0; cover_bad = 0
    for q in range(2, NMAX+1):
        Q, e, r, p, g = par(q)
        covered = set()
        for u, t in slide_choices(q):
            J1 = low_patch(q, u)[0]; J2 = top_patch(q, t)[0]
            m = 0
            while J1 + J2 + m*p <= NMAX:
                n = J1 + J2 + m*p
                h, s = hs_from_nq(n, q)
                tot += 1; covered.add(n)
                if not is_cp(h, s, slide_build(n, q, u, t, m)): bad += 1; print("SLIDE FAIL", n, q, u, t, m)
                m += 1
        miss = [n for n in range(p+r, NMAX+1) if n not in covered]
        if miss: cover_bad += 1; print("SLIDE COVER MISS", q, miss[:5])
        if p + r - 1 in covered: print("note: slide also reaches n=p+r-1 at q", q)
    print(f"[5] slide every (u,t,m>=0), n<={NMAX}: {tot} instances, failures {bad}; q with a missed n>=p+r: {cover_bad}")


if __name__ == "__main__":
    main()
