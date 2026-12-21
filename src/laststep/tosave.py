# tosave.py: rows for tools/scratch (JSON lines): chains found by climbbig (re-checked here), universal lines of the tight family, killed candidates.
import json, sys
from tight import line, ok
T = [l.split() for l in open('out/r30.txt')]
for l in open('out/ch30.txt'):
    i, c = l.split(); t = T[int(i)]; E = [tuple(map(int, e.split('-'))) for e in t[2:]]; Ls = [[int(x) for x in q.split(',') if x] for q in c.split(';') if q]; mv = []
    for a, b in [([], Ls[0])] + list(zip(Ls, Ls[1:])):
        new = [x for x in b if x not in a]; pos = {x: k for k, x in enumerate(b)}; assert [x for x in b if x in a] == a and len(new) <= 2 and b[0] == int(t[0])
        assert sorted(abs(pos[p] - pos[q]) for p, q in E if p in pos and q in pos) == list(range(1, len(b)))
        mv.append([[x, pos[x], next((q if p == x else p for p, q in E if x in (p, q) and (q if p == x else p) in pos), None)] for x in new])
    print(json.dumps(dict(kind='chain', tree=' '.join(t[2:]), n=len(E) + 1, data=dict(**{'class': 'A'}, rule='v on slot 0 throughout; last line is par-universal (static peels)', v=int(t[0]), moves=mv, line=Ls[-1]))))
for b in [3] + list(range(5, 31)):
    n, E, *_ = line(b); assert ok(n, E); print(json.dumps(dict(kind='line', tree='F(2;1,%d)' % b, n=n, data=dict(why='explicit universal line', line=' '.join('%d-%d' % e for e in E)))))
K = [('from one line every leaf-carrying dot other than v (2 spares) has a leaf that peels last', '(()()((())(())(())(())))', 12, 'A'), ('from one line every single leaf peels last, 2 spares', '(()()((())(()()()())))', 11, 'A'),
 ('from one line every leaf peels alone, any number of spares', '(()()(())(()))', 7, 'A'), ('leaves peel in any order of parents (hereditary), 2 spares', '(()()(((())))(((()))))', 11, 'A'), ('the same, 3 spares', '(()()()((())(()())))', 10, 'A'),
 ('some leaf y such that every universal line of T-y extends, 2 spares', '(()()((())))', 6, 'A'), ('a chain on which every line is universal, 2 spares', '(()()((()())(()()())))', 11, 'A'), ('every leaf y joins a universal line of T-y to one of T, 2 spares', '(()()((()()())((()))))', 11, 'A'),
 ('y last and a single insert, 2 spares', '(()()(([])((()()))))', 10, 'A'), ('y last with a spare on the far end, 2 spares', '(()()(([])(()()()()()())))', 13, 'A'), ('y and a spare are the last two dots, 2 spares', '(([](())(()()()()))()())', 12, 'A'),
 ('last move is y with a spare as a true pair', '([]()())', 4, 'A'), ('one line has a port for every dot, 3 spares', '(()()()(()()))', 7, 'A'), ('one line takes any next leaf alone or with a spare, 2 spares', '(()()(()(()())))', 8, 'A'),
 ('last two dots prescribed (leaves), 2 spares', '(()()((((((1(2))(())))))))', 14, 'A'), ('last three dots prescribed (leaves), 2 spares', '(1()()((3())(2)))', 10, 'A'), ('last two dots prescribed, the second hanging on the first, 2 spares', '((1(2)(()))()())', 8, 'A'),
 ('online game: leaves shown one at a time in any order', 'lost at 5 dots', 5, 'any graceful insert'), ('online game, depth-first order', 'lost at 6 dots', 6, 'any graceful insert'), ('online game, breadth-first order', 'lost at 5 dots', 5, 'any graceful insert')]
for r, c, n, k in K: print(json.dumps(dict(kind='kill', tree=c, n=n, data=dict(rule=r, counterexample=c, **{'class': k}, checked_to=n))))
