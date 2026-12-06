"""Independent checker straight from the definition of a top block.
A leg of length 2 is given as (inner label, outer label).  The block at
offset m is valid when: the deal, run with numbers m+N..m+1 dealt longest
first, is legal; equivalently each leg's numbers (a, b) satisfy a > b, a = inner,
outer = inner +- b, and labels and numbers are both exactly [m+1, m+N]."""
def check(m, k, legs):
    if len(legs) != k: return "wrong leg count"
    N = 2*k
    labels, numbers = [], []
    for (u, v) in legs:
        a = u - 0          # first move up from centre 0 by a lands at u
        b = abs(v - u)     # second move up or down by b
        if not (a > b > 0): return f"leg {u,v}: numbers not strictly decreasing"
        labels += [u, v]; numbers += [a, b]
    target = list(range(m+1, m+N+1))
    if sorted(labels) != target: return "labels wrong"
    if sorted(numbers) != target: return "numbers wrong"
    # simulate the deal longest first: each number goes to the leg that owns it,
    # inner numbers must precede the outer number of the same leg (a > b ensures it)
    return True
