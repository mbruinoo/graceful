# tosave.py: rows for tools/scratch (JSON lines) from out/: found par-universal lines (kind line) with their builds (kind chain), one row per benchmark tree (kind stat),
# exact counts of the two-leg sweeps (kind stat) and the killed rules (kind kill). Lines should have passed check.py first.
import json, glob, os, re, sys
from fwd import parse
def row(kind, tree, n, **d): print(json.dumps(dict(kind=kind, tree=tree, n=n, data=d)))
for f in sorted(glob.glob('out/b_*.txt')):
    fam = os.path.basename(f)[2:-4]
    for l in open(f):
        p = [q.split() for q in l.split('|')]
        if p[0][0] != 'FOUND': continue
        o = list(map(int, p[2])); n = len(o); v = int(p[0][2]); tree = ' '.join(p[1]); par = {int(b): int(a) for a, b in (e.split('-') for e in p[1])}
        row('line', tree, n, why='par-universal line, every rest checked buildable in class A', v=v, line=o, family=fam, index=int(p[0][1]), peels=[dict(dot=int(q[0]), leaf=int(q[1]), partner=None if int(q[2]) < 0 else int(q[2])) for q in p[4:]])
        cur = o[:]; mv = []
        for s in p[3][2:]:
            S = list(map(int, s.split('+'))); mv.append([[x, cur.index(x), par[x]] for x in S]); cur = [x for x in cur if x not in S]
        row('chain', tree, n, **{'class': 'A'}, v=v, start=cur, moves=mv[::-1], line=o, format='each move: [dot, slot after the move, parent]; one or two dots')
for f in sorted(glob.glob('out/b_*.res')):
    fam = os.path.basename(f)[2:-4]; T = [l.split() for l in open('bench/' + fam + '.txt')]
    for l in open(f):
        w = l.split(); g = lambda k: w[w.index(k) + 1]; t = T[int(w[0])]
        row('stat', ' '.join(t[2:]), int(g('n')), what='par-universal benchmark ' + fam, v=int(t[0]), result=w[7], served=int(g('served')), of=int(g('of')), time=float(g('time')), reach=int(g('reach')), command='src/bigpar/bench.sh')
for f in sorted(glob.glob('out/leg*_*.res')) + ['out/fam1215.txt', 'out/fam16.txt', 'out/fam17.txt']:
    for l in open(f):
        w = l.split()
        if 'CAPPED' in l or len(w) < 19: continue
        row('stat', w[0], int(w[2]), what='exact class-A line counts, root on slot 0', lines=int(w[4]), universal=int(w[6]), par_universal=int(w[8]), leaf_classes_with_spare=int(w[16]), classes_that_can_be_last=int(w[18]), command='src/bigpar/fam32')
K = [('with two spares there is a par-universal line', '(()()((())(())(())(())))', 12), ('with two spares there is a universal line (up to symmetry)', '(()()((((((()((())(()()))))))))) '.strip(), 16),
     ('LAST(2): with two spares every other leaf can be the last dot added, v on its end', '(()()' + '(' * 15 + ')' * 15 + '(((())))' + ')', 22), ('with two spares there is a buildable line with v on an end', '(()()' + '(' * 15 + ')' * 15 + '((((()))))' + ')', 23),
     ('LAST(3)', '(()()()' + '(' * 15 + ')' * 15 + '((((()))))' + ')', 24)]
for r, c, n in K: assert len(parse(c)) == n, (r, len(parse(c)), n); row('kill', c, n, rule=r, counterexample=c, **{'class': 'A'}, checked_to=n)
