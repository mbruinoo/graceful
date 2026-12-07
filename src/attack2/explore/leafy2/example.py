# Worked example of the conveyor (Theorem D): centre c with two leaves and arms with 2, 1, 1 leaves (n = 10).
# Star seed with K = b + k = 5 leaves, gap r = 3 (between labels 2 and 3). Word b^2 a^1 b^1.
from lib import *
from dia4conv import plan
b, s = 2, [2, 1, 1]
r = plan(b, s)[0]
E = norm([(0, i) for i in range(1, b + len(s) + 1)]); g = r
word = ''.join(('b' if i % 2 == 0 else 'a') * si for i, si in enumerate(s))
print('seed: star at 0, conveyor gap', g, 'length', r)
print(draw(E)); print()
for ch in word:
    A, B = g - r, g + r - 1
    C = sorted(bb - aa for aa, bb in E if aa <= g - 1 and bb >= g)
    print(f'gap {g} (between labels {g-1} and {g}), crossing lengths {C}; receivers A = label {A}, B = label {B}; feed {"A" if ch == "a" else "B"}')
    t = A if ch == 'a' else B
    E = insert(E, g, t); g = g if ch == 'a' else g + 1
    print(draw(E, mark=(g - 1,) if False else ())); print()
nb = adj(E)
print('final edges', list(E)); print('centre 0 neighbours', nb[0], '; arms', {w: [x for x in nb[w] if x] for w in nb[0] if len(nb[w]) > 1})
print('buildable (independent check by peeling):', buildable(E))
