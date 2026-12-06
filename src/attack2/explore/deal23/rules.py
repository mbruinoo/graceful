# Builders (no search) for the new rules; each placement is then tested with lib23.check.
from collections import Counter
from lib23 import rows_base, m1_base, base, seams, deal, check
from pieces import *

def deal_rho(st, p, tau, rho):
    c = p - tau; cnt = Counter(jumps(rho)); sh = {s[1] - c: i for i, s in enumerate(st)}
    d = [0] * len(st)
    for t, n in cnt.items():
        if t not in sh: return None
        d[sh[t]] = n
    return deal(st, p, tau, d, rho)

def layers(sizes):
    C = Counter(sizes); vs = sorted(C, reverse=True); N = []; s = 0
    for v in vs: s += C[v]; N.append(s)
    return vs, N

def theorem_F(sizes):
    """J = 2k = 2 mod 4, J >= 10, sizes >= 2; partial sums N_1..N_{r-1} all in
    C1 = {1,3,..,k}, or all in C2 = {1,4,6,..,k-1}, or N_1 = 2 with v_1 - v_2 even and
    N_2..N_{r-1} in {3,5,..,k}."""
    J = len(sizes); k = J // 2
    vs, N = layers(sizes); r = len(vs)
    if J % 4 != 2 or J < 10 or vs[-1] < 2: return None
    inner = N[:-1]; D = [vs[j] - vs[j+1] for j in range(r - 1)]
    C1 = set(range(1, k + 1, 2)); C2 = {1} | set(range(4, k, 2))
    def piece(n, fam):
        if n == 1: return [1]
        if n == 2: return [3, 4, 1, 2]          # {2,2,-2,-2}: used with an even count, as pairs
        return reversal(n) if fam == 1 else Y_even(n)
    if all(n in C1 for n in inner): fam = 1
    elif all(n in C2 for n in inner): fam = 2
    elif inner and inner[0] == 2 and D[0] % 2 == 0 and all(n in C1 and n >= 3 for n in inner[1:]): fam = 1
    else: return None
    rho = []
    for n, dl in zip(inner, D):
        cp = dl // 2 if n == 2 else dl
        for _ in range(cp): rho = concat(rho, piece(n, fam))
    st = rows_base(J, vs[-1])
    return deal_rho(st, 2*J, J, rho)

def nested_windows(inner, D):
    """Theorem 21.5 layers: N even -> punctured radius N/2, odd -> window radius (N-1)/2."""
    rho = []
    for n, dl in zip(inner, D):
        pc = punct(n // 2) if n % 2 == 0 else window((n - 1) // 2)
        for _ in range(dl): rho = concat(rho, pc)
    return rho

def theorem_G(sizes):
    """J = 3 mod 4, J >= 7, smallest size 1; no even N_j after an odd one (j < r), N_{r-1} <= J-4."""
    J = len(sizes); vs, N = layers(sizes); r = len(vs)
    if J % 4 != 3 or J < 7 or vs[-1] != 1: return None
    inner = N[:-1]; D = [vs[j] - vs[j+1] for j in range(r - 1)]
    if inner and inner[-1] > J - 4: return None
    seen_odd = False
    for n in inner:
        if n % 2: seen_odd = True
        elif seen_odd: return None
    st = m1_base(J); p, tau, el = seams(st)[0]
    assert len(el) == J and p - tau == J
    return deal_rho(st, p, tau, nested_windows(inner, D))

def minimal_atoms(X):
    """Split a zero-sum multiset of nonzero integers into minimal zero-sum sub-multisets."""
    X = sorted(X); out = []
    while X:
        # find a smallest zero-sum sub-multiset by subset-sum DP over sizes
        best = None
        reach = {0: []}
        for i, v in enumerate(X):
            new = {}
            for s, idx in reach.items():
                s2 = s + v
                if s2 == 0 and (best is None or len(idx) + 1 < len(best)): best = idx + [i]
                if s2 not in reach and s2 not in new: new[s2] = idx + [i]
            reach.update(new)
        A = [X[i] for i in best]; out.append(A)
        for i in sorted(best, reverse=True): X.pop(i)
    return out

def theorem_M(J, assign):
    """Full-interval base; assign = {shift: size}.  Middle hub (shift 0) absorbs: needs
    size(0) - b0 >= sum over atoms of (span - |A|)."""
    st, M0, p, tau = base(J); c = p - tau
    E = [t for t, M in assign.items() if t != 0 for _ in range(M - M0)]
    if sum(E): return None
    atoms = minimal_atoms(E)
    need = sum(max(A) - min(A) - len(A) for A in atoms)
    spare = assign[0] - M0 - need
    if spare < 0: return None
    rho = []
    for A in atoms: rho = concat(rho, atom(A))
    rho = concat(rho, list(range(1, spare + 1)))
    return deal_rho(st, p, tau, rho)
