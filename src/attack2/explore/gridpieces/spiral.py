"""Spiral tools. spiral(m, H): the leg 0, x_N, x_1, x_{N-1}, ... over X=[0..m] minus H.
lengths_missing(m,H): {1..m} minus the spiral's lengths (= the shadows, Spiral Lemma).
shadow_map(m,H): hole -> shadow, by the Spiral Lemma's facing rule (computed independently)."""
def spiral(m, H):
    X = [x for x in range(m+1) if x not in H]
    seq = []; i, j = 0, len(X)-1
    while i <= j:
        seq.append(X[i]); i += 1
        if i <= j: seq.append(X[j]); j -= 1
    return seq            # starts with 0
def missing(m, H):
    s = spiral(m, H); used = {abs(s[i+1]-s[i]) for i in range(len(s)-1)}
    return sorted(set(range(1, m+1)) - used)
def shadow_map(m, H):
    X = [x for x in range(m+1) if x not in H]; N = len(X)-1
    nlo = (N+2)//2; Lo = X[:nlo]; Hi = X[nlo:]
    HiDesc = sorted(Hi, reverse=True); res = {}
    for h in sorted(H):
        if h < max(Lo):
            j = sum(1 for x in Lo if x < h); f = HiDesc[j-1]
        elif h > min(Hi):
            j = sum(1 for x in Hi if x > h); f = X[j]
        else: f = max(Lo)
        res[h] = abs(f-h)
    return res
def deal_from(m, H, shortlegs):
    """shortlegs: list of label lists (each from centre outward); long leg = spiral over [0..M]
    where the labels > M are exactly the top labels. Returns legs for check_deal."""
    s = spiral(m, H)
    return [s[1:]] + [list(l) for l in shortlegs]
