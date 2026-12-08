# Explicit staircase seam walk for D(beta; s_1..s_k): centre c with beta leaves and k arms, arm i a
# vertex with s_i >= 1 leaves.  Builds the tree from the band star (c at 0) by Lemma IC insertions
# only, each at a gap beside the previous new point.  See REPORT.md section 2.
#
# Walk model: pointers (b, t) = (left receiver's bottom label, right receiver's top index).
#   H = feed the top receiver t, then b += +-1 ;  V = feed the bottom receiver b, then t += +-1.
# Staircase: b goes up, t goes down.  Turns alternate C (top arm, H-run) / R (bottom arm, V-run),
# starting with C at t = p+1.  Odd arms turn with run 1, even "turn" arms with run 2, the last turn
# with run 1 (odd) or 0 (even).  A run of 2 passes one "straight" label of the other block, filled by
# an even arm or a centre leaf.  All other leaves come from excursions (H+ H-, or V- V+).
import sys

def plan(sizes, beta, maxspecial=2):
    """Choose the skeleton (depends only on counts).  A turn is (arm, run); the last turn may also have
    run 0 (even arm) and only its first e passed labels are inside the block (filled), the rest
    overshoot.  Non-last turn with run a passes a-1 labels of the other block (straight slots).
    Cost in centre leaves = (#slots left for centre leaves) + |rows used + 1 - columns used|."""
    odd = sorted((a for a, s in enumerate(sizes) if s % 2), key=lambda a: sizes[a])
    even = sorted((a for a, s in enumerate(sizes) if s % 2 == 0), key=lambda a: sizes[a])
    O, E = len(odd), len(even)
    o3 = sum(1 for a in odd if sizes[a] >= 3); e4 = sum(1 for a in even if sizes[a] >= 4)
    best = None
    R = range(maxspecial + 1)
    E_all = E
    for g in (0, 1):
      if g and E_all < 3: continue
      E = E_all - g
      for x in sorted(set(range(max(0, E // 2 - 3), min(E, E // 2 + 3) + 1)) | {0, E}):
          T = O + x
          if T == 0: continue
          nC = (T + 1) // 2; nR = T // 2; lastC = (T - 1) % 2 == 0
          nlC = nC - (1 if lastC else 0); nlR = nR - (0 if lastC else 1)
          for lastkind in ('odd', 'even'):
              if (lastkind == 'odd' and O == 0) or (lastkind == 'even' and x == 0): continue
              sL = [sizes[a] for a in (odd if lastkind == 'odd' else even)]
              for aL in range(0 if lastkind == 'even' else 1, min(max(sL), 4) + 1, 2):
                  if aL > max(sL): continue
                  for e in range(0, max(aL - 1, 0) + 1):
                      for r3C in R:
                          for r3R in R:
                              for e4C in R:
                                  for e4R in R:
                                      nodd_nl = O - (1 if lastkind == 'odd' else 0); nev_nl = x - (1 if lastkind == 'even' else 0)
                                      if r3C + r3R > nodd_nl or e4C + e4R > nev_nl: continue
                                      # odd arms with s >= 3 / even with s >= 4 needed (last one may take the biggest)
                                      if r3C + r3R + (1 if lastkind == 'odd' and aL >= 3 else 0) > o3: continue
                                      if e4C + e4R + (1 if lastkind == 'even' and aL >= 4 else 0) > e4: continue
                                      # distribute: non-last C positions get oddC odd + evC even, etc.
                                      for evC in range(0, nev_nl + 1):
                                          evR = nev_nl - evC; oC = nlC - evC; oR = nlR - evR
                                          if oC < 0 or oR < 0 or oC + oR != nodd_nl: continue
                                          if r3C > oC or r3R > oR or e4C > evC or e4R > evR: continue
                                          srow = 2 * r3C + (evC - e4C) + 3 * e4C + (e if lastC else 0)
                                          scol = 2 * r3R + (evR - e4R) + 3 * e4R + (0 if lastC else e)
                                          fill = E - x; cf = srow + scol - fill
                                          if cf < 0: continue
                                          if g and (fill < 1 or not ((T >= 2 and evC - e4C >= 1) or (T == 1 and aL == 2 and e >= 1))): continue
                                          cost = cf + abs(nR + srow + 1 - nC - scol)
                                          if cost <= beta and (best is None or cost < best[0]):
                                              best = (cost, dict(g=g, x=x, lastkind=lastkind, aL=aL, e=e, r3C=r3C, r3R=r3R,
                                                                 e4C=e4C, e4R=e4R, evC=evC, evR=evR, oC=oC, oR=oR))
    if best is None: return None
    cost, P = best
    x = P['x']; T = O + x; lastC = (T - 1) % 2 == 0
    oddl = list(odd); evl = list(even)
    G = evl.pop(0) if P['g'] else None           # gadget arm: top label p+2, all leaves by excursions
    # last turn: an arm of the right class with size >= aL (take the largest)
    cls = oddl if P['lastkind'] == 'odd' else evl
    last = min((a for a in cls if sizes[a] >= max(P['aL'], 1)), key=lambda a: sizes[a]); cls.remove(last)
    # even turns: take the largest remaining evens (need e4C+e4R of size >= 4); fillers = the rest
    nev_nl = x - (1 if P['lastkind'] == 'even' else 0)
    evturn = evl[len(evl) - nev_nl:] if nev_nl else []; fillers = evl[:len(evl) - nev_nl]
    big_e = evturn[len(evturn) - (P['e4C'] + P['e4R']):] if P['e4C'] + P['e4R'] else []
    small_e = evturn[:len(evturn) - len(big_e)]
    big_o = oddl[len(oddl) - (P['r3C'] + P['r3R']):] if P['r3C'] + P['r3R'] else []
    small_o = oddl[:len(oddl) - len(big_o)]
    Cq = [(a, 4) for a in big_e[:P['e4C']]] + [(a, 2) for a in small_e[:P['evC'] - P['e4C']]] + \
         [(a, 3) for a in big_o[:P['r3C']]] + [(a, 1) for a in small_o[:P['oC'] - P['r3C']]]
    Rq = [(a, 4) for a in big_e[P['e4C']:]] + [(a, 2) for a in small_e[P['evC'] - P['e4C']:]] + \
         [(a, 3) for a in big_o[P['r3C']:]] + [(a, 1) for a in small_o[P['oC'] - P['r3C']:]]
    assert len(Cq) == P['evC'] + P['oC'] and len(Rq) == P['evR'] + P['oR'], (P, Cq, Rq)
    turns = []
    if P['g'] and T >= 2:                        # first turn: an even arm with run 2
        i0 = next(i for i, (a, r) in enumerate(Cq) if r == 2 and sizes[a] % 2 == 0); Cq.append(Cq.pop(i0))
    for j in range(T - 1): turns.append(Cq.pop() if j % 2 == 0 else Rq.pop())
    turns.append((last, P['aL']))
    nslots = sum(a - 1 for _, a in turns[:-1]) + P['e']
    fillers = fillers + [None] * (nslots - len(fillers))
    return dict(turns=turns, fillers=fillers, e=P['e'], cost=cost, gadget=G)

def walk(sizes, beta):
    P = plan(sizes, beta)
    if P is None: return None
    turns, fillers = P['turns'], list(P['fillers'])
    rows = {}; cols = {}; steps = []      # steps: (kind, arm, move) ; move = +1/-1 on the other pointer
    b, tc = 0, 0                         # tc = relative column index; top index t = p+1-tc
    T = len(turns)
    for j, (X, run) in enumerate(turns):
        last = (j == T - 1); s = sizes[X]
        inside = run - 1 if not last else P['e']
        if j % 2 == 0:                   # C-turn at column tc
            cols[tc] = X
            for _ in range((s - run) // 2): steps += [('H', X, +1), ('H', X, -1)]
            for st in range(run):
                steps.append(('H', X, +1)); b += 1
                if st < inside:          # straight row b
                    F = fillers.pop(0); rows[b] = F
                    nexc = sizes[F] // 2 if F is not None else 0
                    if j == 0 and st == 0 and P['gadget'] is not None:
                        Gm = P['gadget']; cols[-1] = Gm; nexc -= 1
                        steps.append(('V', F, -1))                       # t up to p+2
                        for _ in range(sizes[Gm] // 2): steps += [('H', Gm, +1), ('H', Gm, -1)]
                        steps.append(('V', F, +1))                       # back to p+1
                    for _ in range(nexc): steps += [('V', F, +1), ('V', F, -1)]   # tc+1, tc-1
        else:                            # R-turn at row b
            rows[b] = X
            for _ in range((s - run) // 2): steps += [('V', X, +1), ('V', X, -1)]
            for st in range(run):
                steps.append(('V', X, +1)); tc += 1
                if st < inside:
                    F = fillers.pop(0); cols[tc] = F
                    if F is not None:
                        for _ in range(sizes[F] // 2): steps += [('H', F, +1), ('H', F, -1)]
    assert not fillers
    Gm = cols.pop(-1, None)
    rows_used = max(rows) if rows else 0; cols_used = (max(cols) + 1) if cols else 0
    assert sorted(rows) == list(range(1, rows_used + 1)) and sorted(cols) == list(range(cols_used))
    p = max(rows_used, cols_used - 1)
    bot = [rows.get(r) for r in range(1, p + 1)]
    low = p + 1 - cols_used                                       # unused top indices 1..low
    nonecount = sum(1 for a in bot if a is None) + low + sum(1 for v in cols.values() if v is None)
    extra = beta - nonecount
    assert extra >= 0, (P['cost'], beta)
    top = [None] * low + [cols[tc] for tc in range(cols_used - 1, -1, -1)] + ([Gm] if Gm is not None else []) + [None] * extra
    return p, bot, top, steps

def simulate(sizes, beta):
    """Replay the walk by Lemma IC insertions from the band star.  Returns (labels, edges, leaves)."""
    W = walk(sizes, beta)
    if W is None: return None
    p, bot, top, steps = W
    order = ['c']; E = []
    name = lambda blk, i, a: ('A', a) if a is not None else ('X', blk, i)
    for i, a in enumerate(bot, 1): order.append(name('b', i, a)); E.append(('c', order[-1]))
    for i, a in enumerate(top, 1): order.append(name('t', i, a)); E.append(('c', order[-1]))
    g = p + 1; leaves = []
    for n, (kind, arm, mv) in enumerate(steps):
        pos = {v: i for i, v in enumerate(order)}; m = len(E)
        C = sorted(abs(pos[a] - pos[b]) for a, b in E if min(pos[a], pos[b]) <= g - 1 and max(pos[a], pos[b]) >= g)
        r = m + 1 - len(C)
        assert C == list(range(r, m + 1)), 'gap not usable at step %d' % n
        recv = order[g - r] if kind == 'V' else order[g + r - 1]
        assert recv == ('A', arm), 'receiver %s is not arm %s (step %d)' % (recv, arm, n)
        v = ('L', n); order.insert(g, v); E.append((recv, v)); leaves.append(v)
        # next gap: V: move t by mv (t-1 = left gap g, t+1 = right gap g+1); in tc terms mv=+1 means t-1
        #           H: move b by mv (b+1 = right gap g+1, b-1 = left gap g)
        if kind == 'V': g = g if mv == +1 else g + 1
        else: g = g + 1 if mv == +1 else g
    lab = {v: i for i, v in enumerate(order)}
    return lab, E, leaves

if __name__ == '__main__':
    from bandlib import verify
    beta = int(sys.argv[1]); sizes = list(map(int, sys.argv[2].split()))
    R = simulate(sizes, beta)
    if R is None: print('no plan'); sys.exit()
    lab, E, L = R
    print('verify:', verify(lab, E, L, beta, sizes))
    print(' '.join('%d-%d' % tuple(sorted((lab[a], lab[b]))) for a, b in E))
