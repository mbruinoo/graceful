#!/usr/bin/env python3
"""Referee BX extras: §9 examples, large random vectors, adversarial controls.
Expected before running: §9 examples reproduced; random large 0 failures;
reversing the OUTER pair of the gadget's nested excursion breaks Rule F
(the text's 'either order' claim is only for X_H, X_V); dropping the gadget
for O=0, E=3 mod 4 gives kappa=2."""
import random, sys
sys.setrecursionlimit(10000)
from replay import build, make_plan, kappa_formula, edges_str, lines

def eset(sstr):
    return set(tuple(sorted(map(int, e.split('-')))) for e in sstr.split())

EX = {
 'a': (1, [1, 3, 2], 'H+ V- V+ V+ H+ H-', '0-1 0-8 0-9 0-10 1-3 1-6 1-7 2-9 4-8 5-8'),
 'b': (1, [2, 2, 2], 'H+ V- H+ H- V+ H+', '0-1 0-8 0-9 0-10 1-3 1-6 2-9 4-10 5-9 7-10'),
 'c': (1, [3, 3, 3, 3], 'H+ H- H+ V- V+ V+ H+ H- H+ V- V+ V+',
       '0-1 0-2 0-15 0-16 0-17 1-5 1-12 1-13 2-8 2-9 2-10 3-17 4-17 6-16 7-16 11-16 14-17'),
 'd': (1, [1, 2, 2, 4, 3], 'H+ V+ H+ H- H+ H- V+ H+ H- H+ V- V+',
       '0-1 0-2 0-15 0-16 0-17 0-18 1-11 1-14 2-8 2-9 3-17 4-16 5-16 6-15 7-15 10-15 12-16 13-16'),
 'e': (2, [5], 'H+ H- H+ H- H+', '0-6 0-7 0-8 1-6 2-6 3-6 4-6 5-6'),
 'f': (1, [2, 2], 'H+ V- V+ H+', '0-1 0-6 0-7 1-3 1-5 2-7 4-7'),
}
for name, (beta, s, wtxt, etxt) in EX.items():
    hit = False; words = set()
    for seed in range(400):
        w, P, info = build(beta, list(s), random.Random(seed))
        words.add(' '.join(w))
        if ' '.join(w) == wtxt and set(tuple(sorted(map(int, e.split('-')))) for e in edges_str(P).split()) == eset(etxt):
            hit = True; break
    # also check the stated edges are graceful
    E = eset(etxt); L = sorted(b - a for a, b in E)
    print('example', name, 'reproduced' if hit else 'NOT reproduced', 'graceful' if L == list(range(1, len(E) + 1)) else 'NOT graceful',
          '' if hit else words)

# large random
rng = random.Random(7)
fails = 0; maxm = 0; cnt = 0
for prof in ['mixed', 'even', 'odd', 'oneodd', 'E3mod4', 'E1mod4']:
    for k in [7, 8, 9, 10, 23, 40, 41, 42, 43, 60]:
        for beta in (1, 2, 3):
            if prof == 'mixed': s = [rng.randint(1, 25) for _ in range(k)]
            elif prof == 'even': s = [2 * rng.randint(1, 12) for _ in range(k)]
            elif prof == 'odd': s = [2 * rng.randint(0, 12) + 1 for _ in range(k)]
            elif prof == 'oneodd': s = [2 * rng.randint(0, 12) + 1] + [2 * rng.randint(1, 12) for _ in range(k - 1)]
            elif prof == 'E3mod4':
                kk = k - (k % 4) + 3; s = [2 * rng.randint(1, 12) for _ in range(kk)]
            else:
                kk = k - (k % 4) + 1; s = [2 * rng.randint(1, 12) for _ in range(kk)]
            try:
                w, P, info = build(beta, s, rng, ordH=rng.randint(0, 1), ordV=rng.randint(0, 1))
                maxm = max(maxm, len(P.edges)); cnt += 1
            except AssertionError as ex:
                fails += 1; print('FAIL', beta, s, ex)
print('large random: vectors', cnt, 'max m', maxm, 'fails', fails)

# control 1: reverse the OUTER pair of the nested gadget excursion (V+ X_H^j V-)
import replay
orig = replay.word
def word_rev(turns, s, gadget, ordH, ordV):
    w = orig(turns, s, gadget, ordH, ordV)
    if gadget:
        # first 'V-' in W_1' is the outer V-, its matching outer V+ follows the X_H^j block
        i = w.index('V-'); j = i + 1
        while w[j] in ('H+', 'H-'): j += 1
        assert w[j] == 'V+'
        w[i], w[j] = 'V+', 'V-'
    return w
replay.word = word_rev
bad = 0; tot = 0
for s in ([2, 2, 2], [2, 4, 2], [2, 2, 2, 2, 2, 2, 2], [4, 6, 2]):
    tot += 1
    try:
        build(1, s, random.Random(1))
    except AssertionError as ex:
        bad += 1; print('  reversed nested excursion', s, '->', ex.args[0] if ex.args else ex)
print('control nested-reversed: failed', bad, 'of', tot)
replay.word = orig

# control 2: O=0, E=3 mod 4 without gadget
for E in (3, 7, 11):
    plan = make_plan([2] * E, random.Random(0), gadget_ok=False)
    print('no gadget, O=0, E=%d: kappa =' % E, kappa_formula(plan['turns']))

# control 3: random single move flips must be caught or give a legal build
rng = random.Random(3); caught = legal = 0
for _ in range(200):
    s = [rng.randint(1, 5) for _ in range(rng.randint(2, 6))]
    def word_flip(turns, ss, gadget, ordH, ordV, _r=rng):
        w = orig(turns, ss, gadget, ordH, ordV)
        i = _r.randrange(len(w)); w[i] = w[i][0] + ('-' if w[i][1] == '+' else '+')
        return w
    replay.word = word_flip
    try:
        build(1, s, random.Random(0)); legal += 1
    except AssertionError:
        caught += 1
replay.word = orig
print('control flips: caught', caught, 'passed all checks', legal)
