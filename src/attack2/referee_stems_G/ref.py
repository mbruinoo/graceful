"""Independent referee checker. Written from the tables in REPORT.md only.
Run: python3 -B ref.py
"""
import sys, itertools, random


def check_placement(stems, J, M):
    """stems: list of (mid, hub, [leaves]).  Test the definition directly:
    shape, labels 0..m once, lengths 1..m once, strictly decreasing away from 0."""
    m = J * (M + 2)
    if len(stems) != J:
        return "stem count"
    labels = [0]
    edges = []  # (parent_label, child_label)
    for mid, hub, lv in stems:
        if len(lv) != M:
            return "leaf count %d" % len(lv)
        labels += [mid, hub] + list(lv)
        edges.append((0, mid))
        edges.append((mid, hub))
        for l in lv:
            edges.append((hub, l))
    if sorted(labels) != list(range(m + 1)):
        return "labels not 0..m once"
    if len(edges) != m:
        return "edge count"
    L = {}
    for p, c in edges:
        d = abs(p - c)
        if d in L:
            return "length repeated %d" % d
        L[(p, c)] = d
    if sorted(L.values()) != list(range(1, m + 1)):
        return "lengths not 1..m"
    for mid, hub, lv in stems:
        if not (L[(0, mid)] > L[(mid, hub)]):
            return "centre-mid not > mid-hub at mid %d" % mid
        for l in lv:
            if not (L[(mid, hub)] > L[(hub, l)]):
                return "mid-hub not > hub-leaf at hub %d leaf %d" % (hub, l)
    return None


# ---------- Theorem A / B builders (generic) ----------
def build_A(J, M, e, f):
    return [(J * M + e[h], h, [f[h]] + [e[h] + J * t for t in range(1, M)]) for h in e]


def build_B(J, M, e, f1, f2):
    """f1: hub->first leaf (hubs other than J, J+1); f2: the two low leaves of J+1."""
    st = []
    for h in e:
        if h == J:
            st.append((J * M + J + 2, h, [J + 1 + J * t for t in range(1, M + 1)]))
        elif h == J + 1:
            st.append((J * M + J, h, list(f2) + [2 * J + J * t for t in range(1, M - 1)]))
        else:
            st.append((J * M + e[h] + 1, h, [f1[h]] + [e[h] + J * t for t in range(1, M)]))
    return st


def rng(a, b):
    return list(range(a, b + 1))  # empty if b<a


def pair_conditions_A(J, e, f):
    H = set(e)
    ok = (sorted(e.values()) == rng(J + 1, 2 * J)
          and sorted(e[h] - h for h in e) == rng(1, J)
          and sorted(f.values()) == sorted(set(rng(1, 2 * J)) - H)
          and sorted(abs(f[h] - h) for h in f) == rng(1, J)
          and set(f) == H and len(H) == J)
    return ok


def pair_conditions_B(J, e, f1, f2):
    H = set(e)
    if len(H) != J or J not in H or J + 1 not in H:
        return False
    if e[J] != J + 1 or e[J + 1] != 2 * J:
        return False
    if sorted(e.values()) != rng(J + 1, 2 * J):
        return False
    if sorted(e[h] - h for h in e) != rng(1, J):
        return False
    if set(f1) != H - {J, J + 1}:
        return False
    leaves = list(f1.values()) + list(f2)
    if sorted(leaves) != sorted(set(rng(1, 2 * J)) - H):
        return False
    lens = [abs(f1[h] - h) for h in f1] + [abs(x - (J + 1)) for x in f2]
    return sorted(lens) == rng(1, J)


# ---------- the four families, transcribed from the tables ----------
def fam_1mod4(s):
    k = 2 * s
    J = 4 * s + 1
    e = {}
    for i in range(1, k + 2):
        e[J - 1 + i] = J - 1 + 2 * i
    for i in range(k + 2, J + 1):
        e[i - 1] = 2 * i - 1
    f = {}
    for j in range(1, s + 1): f[k + j] = k + 1 - j                       # A
    f[k + s + 1] = 4 * k + 2 - s                                         # B
    for j in range(1, s + 1): f[k + s + 1 + j] = s + 1 - j               # C
    f[2 * k + 2] = 3 * k + 2                                             # D
    for j in range(1, s + 1): f[2 * k + 2 + j] = 4 * k + 3 - j           # E
    for j in range(1, s): f[2 * k + 2 + s + j] = 3 * k + 2 + s - j       # F
    return J, e, f


def fam_0mod4(s):
    k = 2 * s
    J = 4 * s
    e = {}
    for h in range(k, 2 * k): e[h] = 4 * k - h
    for h in range(2 * k + 1, 3 * k + 1): e[h] = 6 * k + 1 - h
    f = {}
    for j in range(1, s + 1): f[k - 1 + j] = k - j                       # A
    f[k + s] = 3 * k + s                                                 # B
    for j in range(1, s): f[k + s + j] = s - j                           # C
    for j in range(1, s + 1): f[2 * k + j] = 4 * k + 1 - j               # D
    for j in range(1, s): f[2 * k + s + j] = 3 * k + s - j               # E
    f[3 * k] = 2 * k                                                     # F
    return J, e, f


def fam_3mod4(s):
    k = 2 * s + 1
    J = 4 * s + 3
    e = {}
    for h in range(k + 1, 2 * k + 2): e[h] = 4 * k + 3 - h
    for h in range(2 * k + 2, 3 * k + 2): e[h] = 6 * k + 4 - h
    f = {}
    for j in range(1, s + 2): f[k + j] = k - j                           # A
    f[k + s + 2] = 3 * k + s + 3                                         # B
    for j in range(1, s): f[k + s + 2 + j] = s - j                       # C
    f2 = [k, 4 * k + 2]                                                  # D (hub J+1=2k+2)
    for j in range(1, s): f[2 * k + 2 + j] = 4 * k + 2 - j               # E
    f[2 * k + 2 + s] = 3 * k + s + 2                                     # F
    for j in range(1, s + 1): f[2 * k + 2 + s + j] = 3 * k + s + 2 - j   # G
    return J, e, f, f2


def fam_2mod4(r):
    k = 2 * r + 1
    J = 4 * r + 2
    e = {}
    e[k - 1] = 2 * k + 2
    for h in range(k + 1, k + r): e[h] = 4 * k + 2 - h
    for h in range(k + r, 2 * k - 1): e[h] = 4 * k + 1 - h
    e[2 * k] = 2 * k + 1
    for h in range(2 * k + 1, 2 * k + r): e[h] = 6 * k + 1 - h
    e[2 * k + r] = 2 * k + r + 3
    for h in range(2 * k + r + 1, 3 * k + 1): e[h] = 6 * k + 2 - h
    f = {}
    f[k - 1] = k - 2
    for j in range(1, r): f[k + j] = k - 2 - j
    f[k + r] = 3 * k + r
    for j in range(1, r): f[k + r + j] = r - j
    f2 = [2 * k - 1, 4 * k - 1]                                          # hub 2k+1 = J+1
    for j in range(1, r): f[2 * k + 1 + j] = 4 * k - 1 - j
    for j in range(1, r): f[2 * k + r + j] = 3 * k + r - j
    f[3 * k - 1] = k
    f[3 * k] = 4 * k
    return J, e, f, f2


def main():
    S = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    MM = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    cnt = 0
    for s in range(1, S + 1):
        for fam in (fam_1mod4, fam_0mod4):
            J, e, f = fam(s)
            assert pair_conditions_A(J, e, f), (fam.__name__, s)
            for M in list(range(1, MM + 1)) + [37]:
                r = check_placement(build_A(J, M, e, f), J, M)
                assert r is None, (fam.__name__, s, M, r)
                cnt += 1
        J, e, f, f2 = fam_3mod4(s)
        assert pair_conditions_B(J, e, f, f2), ("3mod4", s)
        for M in list(range(2, MM + 1)) + [37]:
            r = check_placement(build_B(J, M, e, f, f2), J, M)
            assert r is None, ("3mod4", s, M, r)
            cnt += 1
    for r_ in range(2, S + 1):
        J, e, f, f2 = fam_2mod4(r_)
        assert pair_conditions_B(J, e, f, f2), ("2mod4", r_)
        for M in list(range(2, MM + 1)) + [37]:
            r = check_placement(build_B(J, M, e, f, f2), J, M)
            assert r is None, ("2mod4", r_, M, r)
            cnt += 1
    print("families ok: s,r <= %d, M<=%d (and 37): %d trees" % (S, MM, cnt))
    # what do the hooked families do at M = 1 (should be refused by shape)?
    J, e, f, f2 = fam_3mod4(1)
    print("hooked at M=1:", check_placement(build_B(J, 1, e, f, f2), J, 1))
    # smallest parameter that is NOT allowed: r=1 (J=6) and s=0 (J=3)
    try:
        J, e, f, f2 = fam_2mod4(1)
        print("r=1 pair conditions:", pair_conditions_B(J, e, f, f2))
    except Exception as ex:
        print("r=1 error", ex)
    J, e, f, f2 = fam_3mod4(0)
    print("s=0 (J=3) pair conditions:", pair_conditions_B(J, e, f, f2))
    J, e, f = fam_1mod4(0)
    print("J=1 layered s=0:", pair_conditions_A(J, e, f))

    # mutation sanity: swapping two labels in a valid tree must be rejected
    J, e, f = fam_1mod4(3)
    st = build_A(J, 3, e, f)
    bad = 0; tot = 0
    rnd = random.Random(1)
    for _ in range(500):
        flat = [x for t in st for x in ([t[0], t[1]] + t[2])]
        i, j = rnd.sample(range(len(flat)), 2)
        flat[i], flat[j] = flat[j], flat[i]
        st2 = []; p = 0
        for t in st:
            n = 2 + len(t[2]); st2.append((flat[p], flat[p + 1], flat[p + 2:p + n])); p += n
        tot += 1
        if check_placement(st2, J, 3) is not None: bad += 1
    print("mutations rejected: %d/%d" % (bad, tot))


if __name__ == "__main__":
    main()
