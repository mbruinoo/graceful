"""Each control must FAIL; this script exits 0 only if all of them do."""
import random, sys, math
from lib import *
import layout, step, constants

def must_fail(name, f):
    try: f()
    except AssertionError as e:
        print(f'control fails as it should: {name}  [{str(e)[:60]}]'); return
    print(f'CONTROL PASSED (bad): {name}'); sys.exit(1)

must_fail('pairing chunks whatever their colour difference',
          lambda: layout.check('random', 20000, 4, 20, 1, balanced=False))
must_fail('pairing two chunks joined by an edge',
          lambda: layout.check('path', 20000, 2, 20, 1, allow_adjacent=True))
must_fail('mean step without the factor P/(P-1)', lambda: step.mean_step([3, 3, 3], 8 / 9))
must_fail('g = 10^12 in the local lemma (too small)', lambda: constants.check(3, 1, g_override=10 ** 12))

def bad_order():
    """same count bound, but units placed by hand: partners of a matching M/2 slots apart"""
    rng = random.Random(2); n, D, s = 96000, 4, 12
    adj = tree('random', n, D, rng); col = colours(adj)
    ch, parts, rem, par = chunks(adj, s); U, lone, sp = units(adj, ch, col); M = len(U)
    unit = {v: u for u, (lo, hi) in enumerate(U) for v in lo + hi}
    used, match = set(), []
    for v in range(1, n):
        A, B = unit.get(v), unit.get(par[v])
        if A is not None and B is not None and A != B and A not in used and B not in used:
            used |= {A, B}; match.append((A, B, v))
    h = M // 2; slot = [None] * M
    for i, (A, B, v) in enumerate(match[:h]): slot[A] = i; slot[B] = i + h
    free = iter(sorted(set(range(M)) - {x for x in slot if x is not None}))
    slot = [next(free) if x is None else x for x in slot]
    lab = number(n, s, U, slot); assert sorted(lab) == list(range(n))
    Ls = [abs(lab[v] - lab[par[v]]) for A, B, v in match[:h]]
    have = max(sum(1 for x in Ls if a <= x < a + 2 * s) for a in ((h - 1) * s, h * s - s))
    bound = 2 * 8.0 * (2 + 2 + 4 * 4)        # section 6 count with the densities step.py measures (sup f <= 8)
    assert have <= bound, f'{have} matching edges in 2s lengths, bound {bound:.0f}'
must_fail('units placed adversarially instead of dealt', bad_order)
