"""Referee K: own code for banana trees B(M_1..M_J) with the centre at 0.

A placement is a list of stems [mid, hub, [leaf labels]]; the centre is label 0.
Everything here is typed from README section 20 and from the report text of
src/attack2/explore/unequal/REPORT.md; no code from unequal/ or allJ/ is used.
"""


# ---------------------------------------------------------------- checker
def edges(P):
    E = []
    for mid, hub, leaves in P:
        E.append((0, mid))
        E.append((mid, hub))
        for l in leaves:
            E.append((hub, l))
    return E


def check(P, sizes=None):
    """Return None if P is a centre-0 growth placement of the banana (from the
    definition: graceful, and edges taken longest first each have exactly one
    end already used). Also checks Theorem 7 and that both tests agree."""
    E = edges(P)
    m = len(E)
    labels = [0]
    for mid, hub, leaves in P:
        labels += [mid, hub] + list(leaves)
    if sorted(labels) != list(range(m + 1)):
        return "labels"
    L = sorted(abs(a - b) for a, b in E)
    if L != list(range(1, m + 1)):
        return "lengths"
    if sizes is not None and sorted(len(s[2]) for s in P) != sorted(sizes):
        return "sizes"
    # definition: longest first, exactly one foot on a used vertex
    byl = {abs(a - b): (a, b) for a, b in E}
    used = set()
    ok_def = True
    for l in range(m, 0, -1):
        a, b = byl[l]
        if l == m:
            used |= {a, b}
            continue
        if (a in used) == (b in used):
            ok_def = False
            break
        used |= {a, b}
    # Theorem 7 rooted at 0
    ok7 = True
    for mid, hub, leaves in P:
        if not (mid > abs(mid - hub)):
            ok7 = False
        for l in leaves:
            if not (abs(mid - hub) > abs(hub - l)):
                ok7 = False
    if ok_def != ok7:
        raise AssertionError("definition and Theorem 7 disagree")
    return None if ok_def else "growth"


def seams(P):
    """All seams (p, tau): every hub <= p, upper end > p iff length > tau."""
    E = edges(P)
    m = len(E)
    hubs = [s[1] for s in P]
    out = []
    for p in range(max(hubs), m + 1):
        inside = [abs(a - b) for a, b in E if max(a, b) <= p]
        tau = len(inside)
        if sorted(inside) == list(range(1, tau + 1)):
            out.append((p, tau))
    return out


# ---------------------------------------------------------------- bases (README section 20)
def ar(c, J, lo, hi):
    return [c + J * t for t in range(lo, hi + 1)]


def th203(J, M):
    if J == 3:
        m = 3 * M + 6
        return [[m, 2, ar(7, 3, 0, M - 1)], [m - 1, 4, ar(5, 3, 0, M - 1)],
                [m - 3, 3, [1] + ar(6, 3, 0, M - 2)]]
    if J == 6:
        m = 6 * M + 12
        return [[m, 5, [1] + ar(9, 6, 1, M - 1)], [m - 1, 7, ar(7, 6, 1, M)],
                [m - 2, 8, ar(4, 6, 1, M)], [m - 3, 4, ar(5, 6, 1, M)],
                [m - 4, 9, [6] + ar(8, 6, 1, M - 1)], [m - 6, 3, [2] + ar(6, 6, 1, M - 1)]]
    if J == 7:
        m = 7 * M + 14
        return [[m, 10, ar(6, 7, 1, M)], [m - 1, 11, [12] + ar(3, 7, 2, M)],
                [m - 2, 7, ar(8, 7, 1, M)], [m - 3, 5, [3] + ar(7, 7, 1, M - 1)],
                [m - 4, 2, ar(2, 7, 1, M)], [m - 5, 6, [1] + ar(4, 7, 2, M)],
                [m - 7, 8, [4] + ar(5, 7, 2, M)]]
    raise ValueError


def fam1(J):  # J = 4s+1: returns (e, f) with f: hub -> list of first leaves
    s = (J - 1) // 4; k = 2 * s
    e = {}
    for i in range(1, k + 2):
        e[2 * k + i] = 2 * k + 2 * i
    for i in range(k + 2, 2 * k + 2):
        e[i - 1] = 2 * i - 1
    f = {}
    for j in range(1, s + 1):
        f[k + j] = [2 * s + 1 - j]                 # A
    f[k + s + 1] = [3 * k + 2 + s]                 # B
    for j in range(1, s + 1):
        f[k + s + 1 + j] = [s + 1 - j]             # C
    f[2 * k + 2] = [3 * k + 2]                     # D
    for j in range(1, s + 1):
        f[2 * k + 2 + j] = [4 * k + 3 - j]         # E
    for j in range(1, s):
        f[2 * k + s + 2 + j] = [3 * k + 2 + s - j]  # F
    return e, f


def fam2(J):  # J = 4s
    s = J // 4; k = 2 * s
    e = {}
    for h in range(k, 2 * k):
        e[h] = 4 * k - h
    for h in range(2 * k + 1, 3 * k + 1):
        e[h] = 6 * k + 1 - h
    f = {}
    for j in range(1, s + 1):
        f[k - 1 + j] = [2 * s - j]                 # A
    f[k + s] = [3 * k + s]                         # B
    for j in range(1, s):
        f[k + s + j] = [s - j]                     # C
    for j in range(1, s + 1):
        f[2 * k + j] = [4 * k + 1 - j]             # D
    for j in range(1, s):
        f[2 * k + s + j] = [3 * k + s - j]         # E
    f[3 * k] = [2 * k]                             # F
    return e, f


def fam3(J):  # J = 4s+3, hooked
    s = (J - 3) // 4; k = 2 * s + 1
    e = {}
    for h in range(k + 1, 2 * k + 2):
        e[h] = 4 * k + 3 - h
    for h in range(2 * k + 2, 3 * k + 2):
        e[h] = 6 * k + 4 - h
    f = {}
    for j in range(1, s + 2):
        f[k + j] = [2 * s + 1 - j]                 # A
    f[k + s + 2] = [3 * k + s + 3]                 # B
    for j in range(1, s):
        f[k + s + 2 + j] = [s - j]                 # C
    f[2 * k + 1] = []                              # hub J
    f[2 * k + 2] = [k, 4 * k + 2]                  # D
    for j in range(1, s):
        f[2 * k + 2 + j] = [4 * k + 2 - j]         # E
    f[2 * k + s + 2] = [3 * k + s + 2]             # F
    for j in range(1, s + 1):
        f[2 * k + s + 2 + j] = [3 * k + s + 2 - j]  # G
    return e, f


def fam4_hubs(J):  # J = 4r+2, r >= 2: the hub set H only
    k = J // 2
    return sorted({k - 1} | set(range(k + 1, 2 * k - 1)) | set(range(2 * k, 3 * k + 1)))


def th206(J, M, e, f):
    return [[J * M + e[h], h, list(f[h]) + ar(e[h], J, 1, M - 1)] for h in sorted(e)]


def th207(J, M, e, f):
    P = []
    for h in sorted(e):
        if h == J:
            P.append([J * M + J + 2, h, ar(J + 1, J, 1, M)])
        elif h == J + 1:
            P.append([J * M + J, h, list(f[h]) + ar(2 * J, J, 1, M - 2)])
        else:
            P.append([J * M + e[h] + 1, h, list(f[h]) + ar(e[h], J, 1, M - 1)])
    return P


def base(J, M):
    """The base used by Theorem A: (placement, its offset-J seam)."""
    if J == 3:
        return th203(3, M), (5, 2)
    if J == 6:
        return th203(6, M), (10, 4)
    if J % 4 == 1 and J >= 5:
        return th206(J, M, *fam1(J)), (2 * J, J)
    if J % 4 == 0:
        return th206(J, M, *fam2(J)), (2 * J, J)
    if J % 4 == 3 and J >= 7:
        if M < 2:
            raise ValueError("Family 3 needs M >= 2")
        return th207(J, M, *fam3(J)), (2 * J, J)
    raise ValueError("no base")


# ---------------------------------------------------------------- Lemma U1 and U3
def insert(P, p, tau, hubs, sig, pi):
    """Block insertion, typed from Lemma U1. hubs[i] is a hub label."""
    k = len(hubs)
    c = p - tau
    assert sorted(sig) == list(range(1, k + 1)) and sorted(pi) == list(range(1, k + 1))
    for i in range(k):
        assert pi[i] - sig[i] == hubs[i] - c
    sh = lambda x: x if x <= p else x + k
    Q = [[sh(mid), sh(hub), [sh(l) for l in lv]] for mid, hub, lv in P]
    for i, b in enumerate(hubs):
        st = [s for s in Q if s[1] == b]  # hubs are <= p, so labels unchanged
        assert len(st) == 1
        assert st[0][0] > p + k, "mid of an inserted hub must be > p"
        st[0][2] = st[0][2] + [p + pi[i]]
    return Q


def u3(t, r, full):
    if full:
        return (t + 1, 2 * t + 1) if t >= 0 else (t + 2 * r + 2, 2 * t + 2 * r + 2)
    assert t != 0
    return (t, 2 * t) if t > 0 else (t + 2 * r + 1, 2 * t + 2 * r + 1)


def block(c, shifts):
    """shifts: a full or punctured centred interval. Returns hubs, sigma, pi."""
    r = max(abs(t) for t in shifts)
    full = 0 in shifts
    assert sorted(shifts) == [t for t in range(-r, r + 1) if full or t != 0]
    hubs, sig, pi = [], [], []
    for t in shifts:
        a, b = u3(t, r, full)
        hubs.append(c + t); sig.append(a); pi.append(b)
    return hubs, sig, pi


# ---------------------------------------------------------------- Theorem A
def interval(N):
    if N % 2 == 0:
        return [t for t in range(-N // 2, N // 2 + 1) if t != 0]
    return list(range(-(N - 1) // 2, (N - 1) // 2 + 1))


def eligible(J, sizes):
    from collections import Counter
    cnt = Counter(sizes)
    odd = sum(1 for v in cnt.values() if v % 2)
    if J % 2 == 1:
        if J < 3 or odd != 1:
            return False
        if J % 4 == 3 and J >= 7 and min(sizes) < 2:
            return False
        return True
    return (J % 4 == 0 or J == 6) and odd == 0


def theorem_a(J, sizes):
    from collections import Counter
    cnt = Counter(sizes)
    v = sorted(cnt, reverse=True)
    n = [cnt[x] for x in v]
    N = [sum(n[:j + 1]) for j in range(len(v))]
    U = [interval(Nj) for Nj in N]
    for j in range(len(U) - 1):
        if not set(U[j]) <= set(U[j + 1]):
            return None  # nesting fails
    P, (p, tau) = base(J, v[-1])
    c = p - tau
    assert c == J
    assert sorted(s[1] - c for s in P) == sorted(U[-1]), "base hub shifts"
    for j in range(len(v) - 1):
        hubs, sig, pi = block(c, U[j])
        for _ in range(v[j] - v[j + 1]):
            P = insert(P, p, tau, hubs, sig, pi)
    # who got what size
    for s in P:
        t = s[1] - c
        j = min(i for i in range(len(v)) if t in U[i])
        assert len(s[2]) == v[j]
    return P
