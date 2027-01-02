"""Check every row of the table in theoremZ_B.md: identity, witness, residues, and labellings built from it."""
import random, sys
from fractions import Fraction as F
from common import *

rows = read_rows()
assert [r['id'] for r in rows] == [f'R{i}' for i in range(1, 83)], len(rows)
rng = random.Random(1)
for r in rows:
    par, forms, order, pt = r['parent'], r['forms'], r['order'], r['point']
    nums = [forms[n] for n in order]
    lens = []
    for n in order:
        d = forms[n] - (L() if par[n] == 'p' else forms[par[n]])
        assert d.at(pt) != 0, (r['id'], n)
        lens.append(d if d.at(pt) > 0 else d.scale(-1))
    assert lens == r['lengths'], (r['id'], 'length column')
    assert sorted(f.c for f in lens) == sorted(f.c for f in nums), (r['id'], 'not self-paid')
    assert forms['v'] == L.var('N') and par['v'] == 'p'
    vals = [f.at(pt) for f in nums]
    assert len(set(vals)) == len(vals) and all(0 < a < 1 for a in vals), (r['id'], 'witness')
    if 'u free' in r['cls']:
        assert forms['u'].at(pt) < forms['c'].at(pt), (r['id'], 'u<c')
        diff = forms['c'] - forms['u']
        assert diff not in [forms[n] for n in par], (r['id'], 'c-u repeats a number')
    # residue classes: for every N of the class all numbers are whole
    residues = [n for n in range(48) if (n % 2 == 1 if row_class(r['cls']) == 'odd' else n % 4 == 2)]
    mod = max([c[3] for c in r['cong']], default=1)
    used = [v for v in ('y', 'x', 'q') if pt[v]]
    assert not r['cong'] or [c[0] for c in r['cong']] == used, (r['id'], 'residues listed')
    for res in residues:
        for _ in range(40):
            N = res + 48*rng.randrange(10**3, 10**9)
            vals = {'N': N, 'y': 0, 'x': 0, 'q': 0}
            for v in used:
                a, b, m = next(((c[1], c[2], c[3]) for c in r['cong'] if c[0] == v), (0, 0, 1))
                base = int(pt[v]*N) + rng.randrange(-N//5000 - 1, N//5000 + 1)
                vals[v] = base - (base - a*N - b) % m
            g = {n: forms[n].at(vals) for n in par}
            assert all(x.denominator == 1 for x in g.values()), (r['id'], res)
            own = [g[n] for n in order]
            assert len(set(own)) == len(own) and all(0 < a < N for a in own), (r['id'], 'range', res)
            assert sorted(abs(g[n] - (0 if par[n] == 'p' else g[par[n]])) for n in order) == sorted(own), r['id']
    # one complete labelling with the pile written out
    N = 20000 + (1 if row_class(r['cls']) == 'odd' else 2) + (48*rng.randrange(20))
    vals = {'N': N, 'y': 0, 'x': 0, 'q': 0}
    for v in used:
        a, b, m = next(((c[1], c[2], c[3]) for c in r['cong'] if c[0] == v), (0, 0, 1))
        base = int(pt[v]*N); vals[v] = base - (base - a*N - b) % m
    g = {n: int(forms[n].at(vals)) for n in par}; g['p'] = 0
    pile = set(range(1, N+1)) - set(g.values())
    everything = list(g.values()) + list(pile)
    assert sorted(everything) == list(range(N+1)), r['id']
    assert sorted([abs(g[n] - g[par[n]]) for n in par] + list(pile)) == list(range(1, N+1)), r['id']
print('rows: 82 checked, no failure')
