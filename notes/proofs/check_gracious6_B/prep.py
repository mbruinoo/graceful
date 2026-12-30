"""Certificate -> plain table for avoid.cpp (shapes, cuts, lines).  usage: python3 prep.py K CERT OUT
Env DROP=i,j,...: leave out those lines (1-based). Env ONLY='expr in d,E,c': keep the lines for which expr is true
(d the line, E its edges, c its number of cuts, full = some cut is marked full); used by the controls."""
import os, sys
from cert import read, parse, canon, edges, check_line

k, path, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
drop = {int(x) for x in os.environ.get('DROP', '').split(',') if x}
only = os.environ.get('ONLY')
shapes, order = {}, []


def sid(b):
    if b not in shapes:
        ch = sorted(sid(c) for c in b)
        shapes[b] = len(order)
        order.append(ch)
    return shapes[b]


atoms, one, multi = {}, set(), set()
for i, d in enumerate(read(path), 1):
    assert check_line(d, k) is None, f'line {i} is wrong'
    if i in drop:
        continue
    cuts = [(c, tuple(sorted(sid(canon(b)) for b in parse(f))), full) for c, f, full in d['cuts']]
    if only and not eval(only, {}, dict(d=d, c=len(cuts), E=sum(edges(b) for _, f, _ in d['cuts'] for b in parse(f)),
                                        full=any(u for _, _, u in cuts))):
        continue
    if len(cuts) == 1:
        one.add((cuts[0][2], cuts[0][1]))
    else:
        multi.add(tuple((c, atoms.setdefault((u, f), len(atoms))) for c, f, u in cuts))
with open(out, 'w') as g:
    print(len(order), file=g)
    for ch in order:
        print(len(ch), *ch, file=g)
    print(len(atoms), file=g)
    for u, f in atoms:
        print(u, len(f), *f, file=g)
    print(len(one), file=g)
    for u, f in one:
        print(u, len(f), *f, file=g)
    print(len(multi), file=g)
    for m in multi:
        print(len(m), *(2 * a + c for c, a in m), file=g)
