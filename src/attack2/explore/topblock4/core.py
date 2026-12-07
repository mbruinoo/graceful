"""Core tools for top blocks of k legs of length 2 at offset m (topblock4).

A block is a list of legs (u, v): u = inner label, v = outer label.
Definition (checked by `check`): labels {u, v} over all legs are exactly [m+1, m+2k];
the numbers {u, |u-v|} over all legs are exactly [m+1, m+2k]; and |u-v| < u in every leg.

Equation form: a sum leg (v < u) is the equation v + x = u, a difference leg (v > u) is u + x = v,
where x = |u-v|.  T is a *split* if every equation a + b = c has [a>T] + [b>T] = [c>T].
"""
def check(m, legs):
    k = len(legs)
    labels = sorted([u for u, v in legs] + [v for u, v in legs])
    nums = sorted([u for u, v in legs] + [abs(u - v) for u, v in legs])
    tgt = list(range(m + 1, m + 2 * k + 1))
    if labels != tgt: return False
    if nums != tgt: return False
    return all(0 < abs(u - v) < u for u, v in legs)

def eqs(legs):
    out = []
    for u, v in legs:
        x = abs(u - v)
        out.append((v, x, u) if v < u else (u, x, v))
    return out

def is_split(legs, T):
    return all((a > T) + (b > T) == (c > T) for a, b, c in eqs(legs))

def splits(m, legs):
    k = len(legs)
    return [T for T in range(m, m + 2 * k + 1) if is_split(legs, T)]

def shift(legs, T, d):
    s = lambda z: z + d if z > T else z
    return [(s(u), s(v)) for u, v in legs]
