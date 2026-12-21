"""Families F, G, W, Z built from the text of src/families2/WRITEUP.md sections 2-4 (not from its code)."""
def P(i): return 'w' if i == 0 else 'p%d' % i
def F_line(L):
    r = (L - 3) // 2 if L % 2 else (L - 4) // 2
    left = [P(i) for i in range(r - 1, -1, -2)]                      # p_{r-1} ... p_2 w
    odd = [j for j in range(r + 2, L + 1) if j % 2 == 1]; even = [j for j in range(r + 3, L + 1) if j % 2 == 0]
    fold = [P(j) for j in sorted(odd, reverse=True)] + [P(r + 1)] + [P(j) for j in even]
    right = [P(i) for i in range(1, r + 1, 2)]
    return left + fold + ['A', 'B'] + right, r
def fold_steps(L, r, pair_parity, fold_lo, fold_hi, hubs_extra=()):
    """generic chain of F/G: start p_{r+1} p_r; zig dots p_{r-1}..p_1, w; an odd zig dot is paired with the next
    fold dot of parity pair_parity (fold dots of the other parity before it go in alone); then B and A each paired
    likewise; then the rest of the fold alone."""
    steps = [[P(r + 1), P(r)]]; nf = r + 2
    def next_pair():
        nonlocal nf
        while nf <= fold_hi and nf % 2 != pair_parity:
            steps.append([P(nf)]); nf += 1
        assert nf <= fold_hi, 'ran out of fold dots'
        f = nf; nf += 1; return P(f)
    for i in range(r - 1, -1, -1):
        if i % 2 == 0: steps.append([P(i)])
        else: steps.append([P(i), next_pair()])
    for h in ('B', 'A'): steps.append([h, next_pair()])
    while nf <= fold_hi: steps.append([P(nf)]); nf += 1
    return steps
def F_chain(L):
    line, r = F_line(L); return line, fold_steps(L, r, 1, r + 2, L)
def G_line(L):
    r = (L - 6) // 2
    left = [P(i) for i in range(r - 1, -1, -2)]
    even = [j for j in range(r + 3, L - 1) if j % 2 == 0]; odd = [j for j in range(r + 2, L) if j % 2 == 1]
    fold = [P(j) for j in sorted(even, reverse=True)] + [P(r + 1)] + [P(j) for j in odd]
    right = [P(i) for i in range(1, r + 1, 2)]
    return left + [P(L), 'x1'] + fold + ['B', 'A'] + right, r
def G_chain(L):
    line, r = G_line(L); st = fold_steps(L, r, 0, r + 2, L - 1); st.append([P(L), 'x1']); return line, st
def core_C(k):
    """outside-in zigzag of (A, w, p_1..p_k) with x and B as in (C); returns list or None"""
    if (2 * (k - 1)) % 5: return None
    eB = 2 * (k - 1) // 5; ex = 2 * eB
    if eB % 2: return None
    slots = {'A': 0, 'w': k + 1}
    for i in range(1, k + 1): slots[P(i)] = (i + 1) // 2 if i % 2 else k + 1 - i // 2
    line = sorted(slots, key=lambda v: slots[v])
    line.insert(line.index(P(ex)), 'x1'); line.insert(line.index(P(eB)), 'B')
    return line
def Z_chain(L):
    line = core_C(L)
    steps = [[P(L), P(L - 1)]] + [[P(i)] for i in range(L - 2, -1, -1)] + [['A'], ['x1', 'B']]
    return line, steps
def W_chain(L):
    k = (L - 3) // 2; core = core_C(k); assert core
    leftw = [P(j) for j in range(k + 2, L + 1, 2)]                  # leftmost first
    rightw = [P(j) for j in range(k + 1, L + 1, 2)][::-1]          # ..., p_{k+3}, p_{k+1}
    line = leftw + core + rightw
    pos = {v: i for i, v in enumerate(line)}; pk = pos[P(k)]
    corder = [P(i) for i in range(k - 1, -1, -1)] + ['A']; worder = [P(j) for j in range(k + 2, L + 1)]
    steps = [[P(k), P(k + 1)]]; wi = 0
    for c in corder:
        if pos[c] > pk: steps.append([c]); continue
        while wi < len(worder) and pos[worder[wi]] < pk: steps.append([worder[wi]]); wi += 1
        assert wi < len(worder); steps.append([c, worder[wi]]); wi += 1
    steps.append(['x1', 'B'])
    while wi < len(worder):
        assert pos[worder[wi]] < pk, 'remaining wrap dot on the right'
        steps.append([worder[wi]]); wi += 1
    return line, steps
