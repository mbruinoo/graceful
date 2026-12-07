"""Independent checker from the definition. A leg is (inner, outer)."""
def check(m, k, legs):
    if len(legs) != k: return "count %d != %d" % (len(legs), k)
    want = list(range(m+1, m+2*k+1))
    labs = sorted([a for a, b in legs] + [b for a, b in legs])
    if labs != want: return "labels"
    nums = sorted([a for a, b in legs] + [abs(a-b) for a, b in legs])
    if nums != want: return "numbers"
    for a, b in legs:
        d = abs(a-b)
        if not (0 < d < a): return "d<inner fails at %r" % ((a, b),)
    return None

def is_split(legs, T):
    for u, v in legs:
        x = abs(u-v)
        a, b, c = (v, x, u) if v < u else (u, x, v)
        if (a > T) + (b > T) != (c > T): return False
    return True
