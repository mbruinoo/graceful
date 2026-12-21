"""Item 1b: families F, G, W, Z of src/families2/WRITEUP.md, rebuilt from the text alone.
For each L: build the final line and the chain as written, check every chain line graceful and every new dot a leaf,
find all A-ports and B-ports of the final line, check that a pair is in two-port position, then grow random words
of x's and y's at the tracked ports (every line checked graceful from scratch)."""
import sys, random
from common import *

def tree_with_x(L, a=0, b=0): return T_edges(a, b, L)

# ---------------- F ----------------
def F(L):
    r = (L - 3) // 2 if L % 2 else (L - 4) // 2
    left = [P(i) for i in range(r - 1, -1, -2)]                   # p_{r-1} ... p_2 w
    odd = [j for j in range(r + 2, L + 1) if j % 2 == 1]
    even = [j for j in range(r + 3, L + 1) if j % 2 == 0]
    fold = [P(j) for j in sorted(odd, reverse=True)] + [P(r + 1)] + [P(j) for j in sorted(even)]
    right = [P(i) for i in range(1, r + 1, 2)]
    final = left + fold + ['A', 'B'] + right
    # chain
    order = [(P(r + 1), P(r))]
    nxt = r + 2                                                    # next fold dot (path order)
    for i in range(r - 1, -1, -1):
        if i % 2 == 0: order.append((P(i),)); continue            # even zig dot (w counts as even) alone
        if nxt % 2 == 0: order.append((P(nxt),)); nxt += 1        # even fold dot first, alone
        order.append((P(i), P(nxt))); nxt += 1
    for hub in ('B', 'A'):
        if nxt % 2 == 0: order.append((P(nxt),)); nxt += 1
        order.append((hub, P(nxt))); nxt += 1
    while nxt <= L: order.append((P(nxt),)); nxt += 1             # last even fold dot if L even
    return final, order, (0, 0)

# ---------------- G ----------------
def G(L):
    r = (L - 6) // 2
    left = [P(i) for i in range(r - 1, -1, -2)]
    ev = [j for j in range(r + 3, L - 1) if j % 2 == 0]
    od = [j for j in range(r + 2, L) if j % 2 == 1]
    fold = [P(j) for j in sorted(ev, reverse=True)] + [P(r + 1)] + [P(j) for j in sorted(od)]
    right = [P(i) for i in range(1, r + 1, 2)]
    final = left + [P(L), 'x1'] + fold + ['B', 'A'] + right
    order = [(P(r + 1), P(r))]
    nxt = r + 2
    for i in range(r - 1, -1, -1):
        if i % 2 == 0: order.append((P(i),)); continue
        if nxt % 2 == 1: order.append((P(nxt),)); nxt += 1        # odd fold dot alone
        order.append((P(i), P(nxt))); nxt += 1
    for hub in ('B', 'A'):
        if nxt % 2 == 1: order.append((P(nxt),)); nxt += 1
        order.append((hub, P(nxt))); nxt += 1
    while nxt <= L - 1: order.append((P(nxt),)); nxt += 1          # p_{L-1}
    order.append((P(L), 'x1'))
    return final, order, (1, 0)

# ---------------- core (C), Z, W ----------------
def core(k):
    """outside-in zigzag of (A, w, p1..pk) plus x1 and B; returns list"""
    eB = 2 * (k - 1) // 5; ex = 2 * eB
    assert 5 * eB == 2 * (k - 1) and eB % 2 == 0
    slot = {'A': 0, 'w': k + 1}
    for i in range(1, k + 1): slot[P(i)] = (i + 1) // 2 if i % 2 else k + 1 - i // 2
    base = sorted(slot, key=lambda v: slot[v])
    out = []
    for v in base:
        if v == P(ex): out.append('x1')
        if v == P(eB): out.append('B')
        out.append(v)
    return out

def Z(L):
    final = core(L)
    order = [(P(L), P(L - 1))] + [(P(i),) for i in range(L - 2, -1, -1)] + [('A',), ('x1', 'B')]
    return final, order, (1, 0)

def W(L):
    k = (L - 3) // 2; c = core(k)
    wr = [P(j) for j in range(k + 1, L + 1)]
    R = wr[0::2]; Lf = wr[1::2]                     # p_{k+1}, p_{k+3}, ... right; p_{k+2}, ... left
    final = Lf + c + R[::-1]
    pos = {v: i for i, v in enumerate(final)}
    order = [(P(k), P(k + 1))]
    cores = [P(i) for i in range(k - 1, -1, -1)] + ['A']; ci = 0
    wraps = wr[1:]; wi = 0
    while ci < len(cores):
        cdot = cores[ci]
        if pos[cdot] > pos[P(k)]: order.append((cdot,)); ci += 1; continue
        if wi < len(wraps) and wraps[wi] in Lf: order.append((wraps[wi],)); wi += 1; continue
        order.append((cdot, wraps[wi])); ci += 1; wi += 1
    order.append(('x1', 'B'))
    while wi < len(wraps):
        assert wraps[wi] in Lf, 'remaining wrap dot not on the left'
        order.append((wraps[wi],)); wi += 1
    return final, order, (1, 0)

def two_port_pairs(line, E):
    m = len(line); out = []
    PA = [g for g in range(m + 1) if is_port(line, E, g, 'A')]
    PB = [g for g in range(m + 1) if is_port(line, E, g, 'B')]
    for gA in PA:
        for gB in PB:
            kA, kB = len(shadow(line, E, gA)), len(shadow(line, E, gB))
            if kA == kB: continue
            hA, hB = line.index('A'), line.index('B')
            (gi, hi), (go, ho) = ((gA, hA), (gB, hB)) if kA > kB else ((gB, hB), (gA, hA))
            pos = (go < gi and ho >= gi and hi >= go) or (m - go < m - gi and m - 1 - ho >= m - gi and m - 1 - hi >= m - go)
            if pos: out.append((gA, gB))
    return PA, PB, out

def grow(line, E, gA, gB, word, a0, b0):
    g = {'A': gA, 'B': gB}; cnt = {'A': a0, 'B': b0}; E = set(E)
    for c in word:
        hub = c; other = 'B' if c == 'A' else 'A'; hs = line.index(hub); gc = g[c]
        cnt[c] += 1; v = ('x%d' if c == 'A' else 'y%d') % cnt[c]
        line = insert(line, gc, v); E.add(frozenset((hub, v)))
        if not graceful(line, E): return False
        g[c] = gc if gc <= hs else gc + 1
        if g[other] > gc: g[other] += 1
    return True

if __name__ == '__main__':
    fam, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    nwords = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    rng = random.Random(7)
    cls = {'F': lambda L: L % 4 in (1, 2) and L >= 5, 'G': lambda L: L % 12 == 4 and L >= 16,
           'Z': lambda L: L % 15 == 1 and L >= 16, 'W': lambda L: L % 30 == 25}[fam]
    fn = {'F': F, 'G': G, 'Z': Z, 'W': W}[fam]
    for L in range(lo, hi + 1):
        if not cls(L): continue
        final, order, (a0, b0) = fn(L)
        E = T_edges(a0, b0, L)
        assert sorted(final) == sorted({v for e in E for v in e}), 'final line has wrong vertex set'
        ok, msg = check_chain(order, final, E)
        PA, PB, pairs = two_port_pairs(final, E)
        wok = None
        if pairs:
            gA, gB = pairs[0]; wok = True
            for t in range(nwords):
                n = rng.randint(1, 12); word = ''.join(rng.choice('AB') for _ in range(n))
                for w in (word, 'A' * 6, 'B' * 6, 'AB' * 3):
                    wok = wok and grow(final, E, gA, gB, w, a0, b0)
        print('%s L=%d n=%d chain %s, steps %d, A-ports %s B-ports %s two-port pairs %s words %s'
              % (fam, L, len(final), msg, len(order) - 1, PA, PB, pairs, wok), flush=True)
