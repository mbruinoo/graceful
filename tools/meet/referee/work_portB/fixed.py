"""Item 1: replay of the fixed bases (L = 4, L = 19) with my own parser and checker.  Chain text copied from
src/families2/gen2.py (data only)."""
import re, random
from common import *
from families import two_port_pairs, grow
CH = {(4, 1, 19): "p3-p2 p4@2 p5@0 D(p1@1,p6@4) w@4 p7@1 D(A@2,p8@7) p9@2 D(B@8,p10@6) D(p11@6,y@7) p12@8 D(p13@7,x@12) "
                  "p14@9 D(p15@8,x@14) p16@10 D(p17@9,x@17) p18@11 D(p19@10,x@21)",
      (3, 2, 19): "p8-p7 p9@2 p6@1 p5@2 p10@0 p11@6 p4@3 p3@4 p2@4 D(p1@2,p12@4) p13@6 D(w@8,p14@5) B@7 D(p15@8,y@9) "
                  "D(A@7,y@11) x@9 p16@9 D(p17@11,x@10) D(p18@9,x@14) p19@11",
      (1, 2, 19): "p8-p7 p9@1 p10@1 p6@0 p11@3 p5@6 p12@3 p4@0 p13@5 p3@10 p2@0 p14@6 p15@7 p16@7 p17@8 p18@8 p1@17 "
                  "w@0 B@19 A@19 D(p19@18,y@6) D(x@8,y@18)"}
def replay(text):
    tok = text.split(); u, v = tok[0].split('-'); line = [u, v]; cnt = {'x': 0, 'y': 0}; lines = [list(line)]; steps = [(u, v)]
    for t in tok[1:]:
        st = re.findall(r'([A-Za-z]+\d*)@(\d+)', t); new = []
        for nm, p in st:
            if nm in cnt: cnt[nm] += 1; nm = '%s%d' % (nm, cnt[nm])
            new.append((nm, int(p)))
        for nm, p in sorted(new, key=lambda q: q[1]): line.insert(p, nm)
        lines.append(list(line)); steps.append(tuple(nm for nm, _ in new))
    return lines, steps
rng = random.Random(3)
def check(a, b, L, lines, steps, base):
    E = T_edges(a, b, L); final = lines[-1]
    assert sorted(final) == sorted({v for e in E for v in e})
    ok, msg = check_chain(steps, final, E)
    ok2 = all(restrict(final, set(lines[i])) == lines[i] for i in range(len(lines)))   # chain lines consistent
    out = '(%d,%d,%d): chain %s, lines consistent %s' % (a, b, L, msg, ok2)
    if base:
        PA, PB, pairs = two_port_pairs(final, E)
        wk = all(grow(final, E, pairs[0][0], pairs[0][1], ''.join(rng.choice('AB') for _ in range(rng.randint(1, 15))), a, b)
                 for _ in range(30)) if pairs else None
        out += ', A-ports %s, B-ports %s, two-port pairs %s, 30 random words %s' % (PA, PB, pairs, wk)
    print(out)
# L = 4 base, from the WRITEUP text: line B p1 A p3 p2 p4 w; chain B-w, p1, p2, p3, D(A, p4)
final4 = ['B', 'p1', 'A', 'p3', 'p2', 'p4', 'w']
steps4 = [('B', 'w'), ('p1',), ('p2',), ('p3',), ('A', 'p4')]
E4 = T_edges(0, 0, 4); print('L=4 chain', check_chain(steps4, final4, E4))
check(0, 0, 4, [restrict(final4, set().union(*steps4[:i + 1])) for i in range(len(steps4))], steps4, True)
for (a, b, L), t in CH.items():
    ls, st = replay(t); check(a, b, L, ls, st, (a, b) != (1, 2))
