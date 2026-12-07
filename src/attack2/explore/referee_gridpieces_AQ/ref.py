"""Referee AQ: independent rebuild of the (L,2,2,2) rule and the odd-k tops rule,
checked from the definition of a valid deal (centre 0, labels 1..N once, lengths 1..N once,
lengths strictly decreasing outward along every leg, correct leg shape)."""
import sys

def valid(legs, shape):
    N = sum(len(l) for l in legs)
    if sorted(len(l) for l in legs) != sorted(shape): return "shape"
    labs = [v for l in legs for v in l]
    if sorted(labs) != list(range(1, N + 1)): return "labels"
    lens = []
    for l in legs:
        prev, last = 0, None
        for v in l:
            d = abs(v - prev)
            if last is not None and d >= last: return "decrease"
            lens.append(d); last = d; prev = v
    if sorted(lens) != list(range(1, N + 1)): return "lengths"
    return None

def spiral_leg(m, used):
    X = [x for x in range(m + 1) if x == 0 or x not in used]   # X[0] = 0
    seq, i, j, take_hi = [], 1, len(X) - 1, True    # 0, x_N, x_1, x_{N-1}, ...
    while i <= j:
        if take_hi: seq.append(X[j]); j -= 1
        else: seq.append(X[i]); i += 1
        take_hi = not take_hi
    return seq

def rule3(L):
    m = L + 6; p, s = divmod(m, 3)
    ends = {0: (2*p-2, 2*p, 2*p-3), 1: (2*p-2, 2*p, 2*p-1), 2: (2*p+1, 2*p-2, 2*p)}[s]
    short = [[m-2, ends[0]], [m-1, ends[1]], [m, ends[2]]]
    used = {0} | {v for l in short for v in l}
    if len(used) != 7: return None
    return [spiral_leg(m, used)] + short

def tops(L, k, G, T):
    m = L + 2*k; M = L + k; q, rho = divmod(M, 3)
    short = [[m - t, 2*q + g] for g, t in zip(G, T)]
    used = {0} | {v for l in short for v in l}
    if len(used) != 2*k + 1 or min(used) < 0: return None
    return [spiral_leg(m, used)] + short

def oddrule(L, k):
    G = [(k+1)//2 - r for r in range(k)]
    T = [(2*r) % k for r in range(k)]
    return tops(L, k, G, T)

def lemma_conditions(L, k, G):
    """Range conditions of the Tops Lemma as derived by the referee:
    q >= gmax - rho and q >= rho - k + 3 - 2*gmin (and L >= 1)."""
    M = L + k; q, rho = divmod(M, 3)
    return L >= 1 and q >= max(G) - rho and q >= rho - k + 3 - 2*min(G)

if __name__ == "__main__":
    LA = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    bad = []
    for L in range(1, LA + 1):
        d = rule3(L)
        e = "collision" if d is None else valid(d, [L, 2, 2, 2])
        if e: bad.append((L, e))
    print(f"(A) rule3, L=1..{LA}: failures {bad}")

    KC = int(sys.argv[2]) if len(sys.argv) > 2 else 25
    LC = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    for k in range(1, KC + 1, 2):
        fails, first_ok, condfail = [], None, []
        for L in range(1, LC + 1):
            if (L + k) % 3 != 1: continue
            d = oddrule(L, k)
            e = "collision" if d is None else valid(d, [L] + [2]*k)
            G = [(k+1)//2 - r for r in range(k)]
            cond = lemma_conditions(L, k, G)
            if cond and e: condfail.append(L)   # lemma claims valid but it is not
            if e: fails.append(L)
            elif first_ok is None: first_ok = L
        last_fail = max(fails) if fails else None
        print(f"k={k:2d}: smallest valid L={first_ok}, failing L in class={fails}, "
              f"bound (k-1)/2={(k-1)//2}, lemma-condition-but-invalid={condfail}")
