"""Shared pieces for the check of step_B_30dec.md (reader B's own; pure Python)."""
import itertools, math, random
def vec(k, z, y, sign=-1):
    """v_z(y): one node of value y, lengths y - z_i (sign=-1) or sums y + z_i (sign=+1)."""
    v = [0]*(2*k); v[y] += 1
    for c in z: v[k + (y + sign*c) % k] += 1
    return v
def patterns(k, d): return list(itertools.product(range(k), repeat=d))
def hermite(rows):
    """Integer row echelon form; returns list of (pivot column, row)."""
    rows = [r[:] for r in rows if any(r)]; out = []; c = 0
    while rows and c < len(rows[0]):
        while True:
            nz = [r for r in rows if r[c]]
            if len(nz) <= 1: break
            p = min(nz, key=lambda r: abs(r[c]))
            for r in nz:
                if r is not p:
                    f = r[c]//p[c]
                    for j in range(len(r)): r[j] -= f*p[j]
        if nz:
            out.append((c, nz[0])); rows = [r for r in rows if r is not nz[0] and any(r)]
        c += 1
    return out
def member(H, t):
    t = t[:]
    for c, r in H:
        if t[c] % r[c]: return False
        f = t[c]//r[c]
        for j in range(len(t)): t[j] -= f*r[j]
    return not any(t)
def gens(k, d, zs=None):
    g = []
    for z in (zs or patterns(k, d)):
        a = vec(k, z, 0)
        g += [[p-q for p, q in zip(vec(k, z, y), a)] for y in range(1, k)]
    return g
def cd(a):
    a %= 1.0
    return min(a, 1-a)
def random_tree(n, rng, mode):
    par = [-1]
    for v in range(1, n):
        if mode == 0: par.append(rng.randrange(v))
        elif mode == 1: par.append(max(0, v-1-rng.randrange(3)))
        else: par.append(v-1 if rng.random() < .97 else rng.randrange(v))
    return par
