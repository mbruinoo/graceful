"""Referee's own core. A leg is (u, v): u = inner label, v = outer label, numbers u and x = |u-v|.
Valid block at offset m with k legs: labels {u,v} = numbers {u,x} = [m+1, m+2k], and 0 < x < u in every leg."""
import json, os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'explore', 'topblock4')

def valid(m, legs, k=None):
    n = len(legs)
    if k is not None and n != k: return False
    tgt = list(range(m + 1, m + 2 * n + 1))
    lab = sorted([u for u, v in legs] + [v for u, v in legs])
    num = sorted([u for u, v in legs] + [abs(u - v) for u, v in legs])
    if lab != tgt or num != tgt: return False
    return all(0 < abs(u - v) < u for u, v in legs)

def equations(legs):
    """(a, b, c) with a + b = c for each leg: sum leg (v<u): v + x = u ; difference leg (v>u): u + x = v"""
    out = []
    for u, v in legs:
        x = abs(u - v)
        out.append((v, x, u) if v < u else (u, x, v))
    return out

def is_split(legs, T):
    return all((a > T) + (b > T) == (c > T) for a, b, c in equations(legs))

def all_splits(m, legs):
    top = m + 2 * len(legs)
    return [T for T in range(m, top + 1) if is_split(legs, T)]

def lift(legs, T, d):
    f = lambda z: z + d if z > T else z
    return [(f(u), f(v)) for u, v in legs]

def merge(B, m, T, H, S):
    """From the statement of L2: B block at offset m with split T; H block at offset T with split S.
    Labels of B above T move by S-T; labels of H above S move by t_B = top_B - T."""
    top_B = m + 2 * len(B)
    tB = top_B - T
    return lift(B, T, S - T) + lift(H, S, tB)

def graph_to_legs(edges):
    """edges: (a, b, kind). kind '+': edge label a+b (both endpoints outer labels).
    kind '-': a = o*, b = x*, label a-b, oriented a -> b.  Every vertex must have degree 2 (loop counts 2).
    Orient each cycle; the leg of o with out-neighbour y: sum leg (o+y, o); difference edge: leg (o-y, o)."""
    inc = {}
    for i, (a, b, k) in enumerate(edges):
        inc.setdefault(a, []).append(i); inc.setdefault(b, []).append(i)
    if any(len(l) != 2 for l in inc.values()): return None
    used = [False] * len(edges); legs = []
    def walk(start, first, forced):
        cur, i = start, first
        while True:
            used[i] = True
            a, b, k = edges[i]
            if k == '-':
                if (cur, ) != (a, ): return False
                nxt = b
                legs.append((cur - nxt, cur))
            else:
                nxt = b if a == cur else a
                legs.append((cur + nxt, cur))
            cur = nxt
            if cur == start: return True
            rest = [j for j in inc[cur] if not used[j]]
            if not rest: return False
            i = rest[0]
    for i, (a, b, k) in enumerate(edges):
        if k == '-' and not used[i]:
            if not walk(a, i, True): return None
    for v in sorted(inc):
        for i in inc[v]:
            if not used[i]:
                if not walk(v, i, False): return None
    return legs
