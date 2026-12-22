"""The solver must be able to say NO. (a) drop certificates and compare its answer with a brute count in a box;
(b) skeleton (()()[()]) without the tri files; (c) one million random and awkward leaf-number vectors, plain membership."""
import random
from cover_b import *
random.seed(7)
def brute(C, k, lo, N):
    for x in itertools.product(*[range(l, N) for l in lo]):
        if not any(coef(c, x) is not None for c in C): return x
sk5 = skeletons(5); L = load(5); no = yes = und = wrong = 0
for t in range(120):
    s = random.choice((3, 4, 5, 5)); key = random.choice(list(skeletons(s))); LL = [q for q in load(s) if canon(q[1]['par'], q[1]['p']) == key]
    sub = random.sample(LL, max(1, int(len(LL) * random.choice((.3, .6, .8, .9, 1)))))
    par, p, free, C, out = settle(s, key, sub, cap=20000, Ms=(1, 2, 6))
    N = {1: 200, 2: 40, 3: 16}[len(free)]; b = brute(C, len(free), [least(par, p)[f] for f in free], N)
    if out[0] == 'covered': yes += 1; wrong += b is not None
    elif out[0] == 'UNCOVERED': no += 1
    else: und += 1
print('120 thinned lists: covered', yes, 'uncovered', no, 'undecided', und, '; "covered" but box shows a hole:', wrong)
key = canon([-1, 0, 0, 0, 3], 3)
print('(()()[()]) without tri files:', settle(5, key, [q for q in L if q[0] == 's5'])[4])
tot = miss = 0; vals = [0, 1, 2, 3, 4, 5, 29, 30, 31, 99, 100, 101, 997, 1000, 10**4 + 1, 10**6, 10**9 + 7]
for key in sk5:
    par, p, free, C = cones(5, key, L); lo = [least(par, p)[f] for f in free]; C.sort(key=lambda c: -c['r'])
    X = [x for x in itertools.product(vals, repeat=3) if all(a >= b for a, b in zip(x, lo))]
    X += [tuple(l + int(10 ** random.uniform(0, 6)) - 1 for l in lo) for _ in range(1000)]
    X += [tuple(l + a + b for l, b in zip(lo, random.choice(((0, 0, 0), (0, 2, 4), (1, 3, 2), (2, 0, 1))))) for a in range(0, 400, 3)]
    for a in range(29, 400, 2): X += [q for q in itertools.permutations((a, a + 2, 2 * a - 12))]
    for x in X:
        if any(a < b for a, b in zip(x, lo)): continue
        tot += 1; miss += not any(coef(c, x) is not None for c in C)
print('awkward leaf-number vectors, 5 inner nodes:', tot, 'without a cone:', miss)
