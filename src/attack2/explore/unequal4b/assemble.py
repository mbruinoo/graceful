# assemble.py -- the construction of Theorem B (REPORT): for odd J = 2k+1 >= 5 and a size vector with
# exactly one odd multiplicity, not (alpha)/(beta), build the deal permutation from explicit pieces and
# gadget certificates, then the placement (core.py).  No search.
import json, gzip
from collections import Counter

def shuffle(n):                 # jump multiset P_n on [1, 2n]   (Lemma 21.4)
    return {x: (2 * x if x <= n else 2 * x - 2 * n - 1) for x in range(1, 2 * n + 1)}
def reversal(n):                # jump multiset R_n on [1, n]
    return {x: n + 1 - x for x in range(1, n + 1)}
def interleave(r1, r2):         # parity split, Lemma 22.18(a): jumps 2*J(r1) + 2*J(r2)
    out = {}
    for i, y in r1.items(): out[2 * i - 1] = 2 * y - 1
    for i, y in r2.items(): out[2 * i] = 2 * y
    return out
def concat(perms):
    out, off = {}, 0
    for r in perms:
        for x, y in r.items(): out[x + off] = y + off
        off += len(r)
    return out

def load_gadgets(path):
    G = {}
    with gzip.open(path, "rt") as f:
        for line in f:
            g = json.loads(line); G[tuple(sorted(g["O"]))] = {i + 1: y for i, y in enumerate(g["rho"])}
    return G

def profile(J, sizes):
    """c (odd multiplicity), z = c - 2, f (non-increasing), O (multiset of layers b, b repeated Delta_b)."""
    k = (J - 1) // 2; cnt = Counter(sizes)
    odd = [v for v in cnt if cnt[v] % 2]
    assert len(sizes) == J and min(sizes) >= 2 and len(odd) == 1
    c = odd[0]; rest = sorted(sizes, reverse=True); rest.remove(c)
    p = rest[0::2]; assert rest[0::2] == rest[1::2] and len(p) == k
    f = [x - 2 for x in p] + [0]
    O = [b for b in range(1, k + 1) for _ in range(f[b - 1] - f[b])]
    return c, c - 2, f[:k], O

def excluded(z, O):
    return z == 0 and (len(O) == 1 or (len(O) % 2 == 1 and set(O) == {1}))

def deal_perm(z, O, G):
    """permutation whose jump multiset is 2X(O, z); pieces as in the proof of Theorem B."""
    cnt = Counter(O); pairs = []; single = []
    for b in sorted(cnt):
        pairs += [b] * (cnt[b] // 2)
        if cnt[b] % 2: single.append(b)
    pieces = []
    if len(single) >= 2:
        groups = [single[i:i + 2] for i in range(0, len(single) - 3 if len(single) % 2 else len(single), 2)]
        if len(single) % 2: groups.append(single[-3:])
        for g in groups: pieces.append(G[tuple(sorted(g))])
    elif len(single) == 1:
        b = single[0]
        if z >= 1: pieces.append(reversal(2 * b + 1)); z -= 1        # window: 2(P_b + {0}) = R_{2b+1}
        else:
            c = next((x for x in pairs if (b, x) != (1, 1)), None)
            assert c is not None, "excluded case"
            pairs.remove(c); pieces.append(G[tuple(sorted((b, c, c)))])
    for b in pairs: pieces.append(interleave(shuffle(b), shuffle(b)))   # 2(P_b + P_b)
    pieces += [{1: 1}] * z                                                # zeros: fixed points
    return concat(pieces)

def build(J, sizes, G):
    from core import placement
    k = (J - 1) // 2; c, z, f, O = profile(J, sizes)
    if excluded(z, O): return None
    rho = deal_perm(z, O, G)
    # hubs: stem j has half-shift j - k; middle gets c, pair a (size f_a + 2) on half-shifts +-a
    pool = {0: [k] * z}
    for a in range(1, k + 1):
        pool[a] = [k + a] * f[a - 1]; pool[-a] = [k - a] * f[a - 1]
    items = []
    for x in sorted(rho):
        h2 = rho[x] - x; assert h2 % 2 == 0
        items.append((pool[h2 // 2].pop(), x, rho[x]))
    assert all(not v for v in pool.values())
    return placement(J, items)
