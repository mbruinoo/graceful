# Worked examples, drawn step by step (labels on a line, one row per bracket, longest on top).
from lib3 import draw, insert, norm, catalogue, adj
from three import t3_plan
from threearm import s2r_prime, s2r, row_seed

def show_run(E, g, r, word, names):
    print(f'  run at gap {g} (between labels {g-1} and {g}), length r = {r}, word {word}')
    for ch in word:
        t = g - r if ch == 'a' else g + r - 1
        assert (g, t, r) in catalogue(E)
        print(f'    {ch}: gap {g}, receivers {g-r} ({names.get(g-r, "-")}) and {g+r-1} ({names.get(g+r-1, "-")}); feed {t} ({names[t]})')
        E = insert(E, g, t)
        nn = {}
        for lbl, nm in names.items(): nn[lbl + 1 if lbl >= g else lbl] = nm
        nn[g] = ('new child of ' if names[t] == 'c' else 'leaf of ') + names[t]; names = nn
        if ch == 'b': g += 1
    return E, names

def label_names(E, roles):
    return dict(roles)

print('Example 1 (Theorem 3A, two runs, S2R\'): centre with 1 leaf, arms with 4, 4, 4 leaves (n = 16).')
E, runs = s2r_prime(1, 4, 4, 4)
names = {0: 'leaf of u3', 1: 'leaf of u3', 2: 'leaf of u3', 3: 'leaf of u3', 4: 'c', 5: 'u1', 6: 'leaf of c', 7: 'u2', 8: 'u3'}
print('  seed (caterpillar u3 - c, all of c\'s neighbours in a row): ' + ' '.join(f'{a}-{b}' for a, b in E))
print(draw(E))
for g, r, w in runs:
    E, names = show_run(E, g, r, w, names)
    print(draw(E)); print('  ' + ', '.join(f'{k}={v}' for k, v in sorted(names.items()) if not v.startswith('leaf')))
print('  final:', ' '.join(f'{a}-{b}' for a, b in E))
print()
print('Example 2 (T3, one run): centre with 1 leaf, arms with 3, 3, 3 leaves (n = 13).')
p = t3_plan(1, 3, 3, 3)
print(f"  parameters d={p['d']} t3={p['t3']} t1={p['t1']} g={p['g']} i={p['i']} z={p['z']} j={p['j']} c={p['c']} r={p['r']}")
E = p['seed']; print('  seed: ' + ' '.join(f'{a}-{b}' for a, b in E))
names = {0: 'u1', 1: 'leaf of c', 2: 'u3', 3: 'leaf of u3', 4: 'c', 5: 'leaf of u1'}
print(draw(E))
E, names = show_run(E, p['g'], p['r'], p['word'], names)
print(draw(E)); print('  final:', ' '.join(f'{a}-{b}' for a, b in E))
print('  (the first b gives c a new child; it enters the left queue and is reached after r = 3 pops: it is u2)')
