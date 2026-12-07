"""Shared helpers: the definition checker and the generalised coin bound.

A count vector n = (n1, n2, ..., nL): n_i legs of length i (n1 = leaves), all hung at the centre 0.
"""
import math
import sys
sys.dont_write_bytecode = True


def check_block(m, legs):
    """legs: list of label tuples (x1 nearest the centre). Returns None if this is a top block at offset m,
    otherwise a string saying what is wrong. Uses only the definition."""
    N = sum(len(l) for l in legs)
    labs, lens = [], []
    for leg in legs:
        prev, pl = 0, None
        for x in leg:
            d = abs(x - prev)
            if pl is not None and d >= pl:
                return f"lengths not decreasing on {leg}"
            labs.append(x); lens.append(d)
            prev, pl = x, d
    want = list(range(m + 1, m + N + 1))
    if sorted(labs) != want:
        return "labels are not m+1..m+N"
    if sorted(lens) != want:
        return "lengths are not m+1..m+N"
    return None


def counts_of(legs):
    L = max(len(l) for l in legs)
    n = [0] * L
    for l in legs:
        n[len(l) - 1] += 1
    return tuple(n)


def stats(n):
    """n = (n1, ..., nL). Returns k, N, D = N - k, E (even legs), O (odd legs)."""
    k = sum(n)
    N = sum((i + 1) * c for i, c in enumerate(n))
    E = sum(c for i, c in enumerate(n) if (i + 1) % 2 == 0)
    O = k - E
    return k, N, N - k, E, O


def coin_ok(m, n):
    """Generalised coin bound (README section 15): 2m(N-k) <= (k-1)(N-k) + E*O."""
    k, N, D, E, O = stats(n)
    return 2 * m * D <= (k - 1) * D + E * O


def coin_slack(m, n):
    k, N, D, E, O = stats(n)
    return (k - 1) * D + E * O - 2 * m * D


def leaf_price(m, rest):
    """rest = (n2, ..., nL). Least n1 >= 0 allowed by the coin bound:
    n1 >= ceil((D(2m+1-K') - E*O')/(D+E)), K' = #legs in rest, O' = #odd legs in rest."""
    n = (0,) + tuple(rest)
    k, N, D, E, O = stats(n)
    if D == 0:
        return 0
    num = D * (2 * m + 1 - k) - E * O
    return max(0, -((-num) // (D + E)))


def leg_increments(l):
    """Coin profile bound of one leg of length l: its j lowest labels carry at most min(4j, 2l-1) coins;
    increments 4,...,4,r (r = 3 if l even, 1 if l odd)."""
    if l == 1:
        return [1]
    inc = [4] * ((l + 1) // 2 - 1) + [3 if l % 2 == 0 else 1]
    return inc


def window_bound_ok(m, n):
    """Window coin bound. Let k' = number of legs of length >= 2 (n = (n1, ..., nL)).
    The top m+1 labels are first labels, so at least J_t = max(0, min(N-t, m+1) - k') leaves lie above rank t;
    W_t <= G^{(-J_t)}_t (ladder of all legs but J_t leaves). Then
        m(N-k) <= N(N+1)/2 - sum_{t=0}^{N-1} (T - U_t),  T = 2N - k.
    Returns True if the inequality holds (block not excluded)."""
    k = sum(n); N = sum((i + 1) * c for i, c in enumerate(n)); T = 2 * N - k
    kp = k - n[0]
    if n[0] < max(0, m + 1 - kp):
        return False  # the top window cannot be filled by first labels
    nonleaf = []
    for i, c in enumerate(n):
        if i >= 1:
            for _ in range(c):
                nonleaf += leg_increments(i + 1)
    nonleaf.sort(reverse=True)
    S = 0
    for t in range(N):
        J = max(0, min(N - t, m + 1) - kp)
        leaves = n[0] - J
        # t largest increments among nonleaf increments and `leaves` ones
        incs = nonleaf + [1] * leaves  # nonleaf sorted desc; all nonleaf increments >= 1
        U = sum(incs[:t])
        S += T - U
    return m * (N - k) * 2 <= N * (N + 1) - 2 * S


def window_price(m, rest):
    a = 0
    while not window_bound_ok(m, (a,) + tuple(rest)):
        a += 1
    return a


def window_closed_ok(m, n):
    """Closed form of the window coin bound:
        2m(N-k) <= (k-1)(N-k) + E*O - 2*J*P,   J = max(0, m+1-k'),  P = sum over legs of length l >= 2 of (floor(l/2) - 1),
    together with n1 >= J (the top m+1 labels are first labels)."""
    k, N, D, E, O = stats(n)
    kp = k - n[0]
    J = max(0, m + 1 - kp)
    if n[0] < J:
        return False
    P = sum(c * ((i + 1) // 2 - 1) for i, c in enumerate(n) if i >= 1)
    return 2 * m * D <= (k - 1) * D + E * O - 2 * J * P
