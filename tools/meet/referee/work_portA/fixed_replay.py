"""Replay the fixed bases of families2 WRITEUP section 5 (copied as text from src/families2/gen2.py) with own code."""
import re, random
from core import *
random.seed(2)
BASE4 = [['B', 'w'], ['B', 'p1', 'w'], ['B', 'p1', 'p2', 'w'], ['B', 'p1', 'p3', 'p2', 'w'],
         ['B', 'p1', 'A', 'p3', 'p2', 'p4', 'w']]
CH = {(4, 1, 19): "p3-p2 p4@2 p5@0 D(p1@1,p6@4) w@4 p7@1 D(A@2,p8@7) p9@2 D(B@8,p10@6) D(p11@6,y@7) p12@8 D(p13@7,x@12) "
                  "p14@9 D(p15@8,x@14) p16@10 D(p17@9,x@17) p18@11 D(p19@10,x@21)",
      (3, 2, 19): "p8-p7 p9@2 p6@1 p5@2 p10@0 p11@6 p4@3 p3@4 p2@4 D(p1@2,p12@4) p13@6 D(w@8,p14@5) B@7 D(p15@8,y@9) "
                  "D(A@7,y@11) x@9 p16@9 D(p17@11,x@10) D(p18@9,x@14) p19@11",
      (1, 2, 19): "p8-p7 p9@1 p10@1 p6@0 p11@3 p5@6 p12@3 p4@0 p13@5 p3@10 p2@0 p14@6 p15@7 p16@7 p17@8 p18@8 p1@17 "
                  "w@0 B@19 A@19 D(p19@18,y@6) D(x@8,y@18)"}
def parse(text):
    tok = text.split(); lines = [tok[0].split('-')]; c = {'x': 0, 'y': 0}
    for t in tok[1:]:
        ins = []
        for v, s in re.findall(r'([A-Za-z]+\d*)@(\d+)', t):
            if v in c: c[v] += 1; v = v + str(c[v])
            ins.append((int(s), v))
        ln = list(lines[-1])
        for s, v in sorted(ins): ln.insert(s, v)
        lines.append(ln)
    return lines
def check_lines(lines, E):
    adj = adj_of(E)
    for i, ln in enumerate(lines):
        assert is_graceful_tree_line(ln, adj), (i, ln)
        if i:
            new = [v for v in ln if v not in lines[i - 1]]
            assert [v for v in ln if v in lines[i - 1]] == lines[i - 1] and 1 <= len(new) <= 2
            for v in new: assert len([u for u in adj[v] if u in lines[i - 1]]) == 1
    return adj
def two_port_test(line, E, a0, b0, n=60):
    adj = adj_of(E); PA, PB = ports(line, adj, 'A'), ports(line, adj, 'B')
    pr = [(ga, gb) for ga in PA for gb in PB if two_port_position(line, adj, ga, gb)]
    words = ['x' * 30, 'y' * 30] + [''.join(random.choice('xy') for _ in range(n)) for _ in range(20)]
    ok = bool(pr) and all(grow_tracked(line, E, w, pr[0][0], pr[0][1], a0, b0) is not None for w in words)
    return PA, PB, pr, ok
E4 = tree_TabL(0, 0, 4); check_lines(BASE4, E4)
print('L=4 base: 5 lines graceful; ports', two_port_test(BASE4[-1], E4, 0, 0))
for (a, b, L), t in CH.items():
    ls = parse(t); E = tree_TabL(a, b, L); check_lines(ls, E)
    assert sorted(ls[-1]) == sorted({v for e in E for v in e})
    res = two_port_test(ls[-1], E, a, b) if (a, b) != (1, 2) else 'direct chain'
    print('T(%d,%d,%d): %d lines, every line graceful, each step 1-2 new leaves; ports %s' % (a, b, L, len(ls), res))
