# pairmine.py STEPFILE: for case A, how often a single insert is not enough, by features of (T, v, y)
import sys, collections
from rules_lib import parse
C = collections.defaultdict(lambda: [0, 0, 0]); 
for l in open(sys.argv[1]):
    m, t, j, k, f, n = l.split(); f = int(f)
    if k != 'A': continue
    P, y = parse(t); N = len(P); ch = [[] for _ in P]; [ch[p].append(i) for i, p in enumerate(P) if p >= 0]
    w = P[y]; c = P[w]; leg = lambda q: len(ch[q]) == 1 and not ch[ch[q][0]]; star = lambda q: len(ch[q]) >= 1 and all(not ch[r] for r in ch[q])
    sib = sum(leg(q) for q in ch[c] if q != w); st = sum(star(q) and not leg(q) for q in ch[c]); other = len(ch[c]) - 1 - sib - st - sum(not ch[q] for q in ch[c]); br = [q for q in ch[0] if ch[q]]
    where = 'at v' if c == 0 else 'below v'
    for key in [('all', ''), ('w hangs', where), ('w hangs %s, other length-2 legs beside it' % where, min(sib, 3)), ('w hangs %s, stars of 2+ beside it' % where, min(st, 3)), ('w hangs %s, neither beside it' % where, sib + st == 0), ('branches at v that are not leaves', min(len(br), 4)), ('spares', min(int(j), 6)), ('w has no sibling at all', len(ch[c]) == 1)]:
        a = C[key]; a[0] += 1; a[1] += not f & 1; a[2] += not f & 3
print('%-55s %6s %8s %14s' % ('case A, 5 to 14 dots', 'cases', 'no single', 'nor with spare'))
for k in sorted(C, key=str): a = C[k]; print('%-55s %6d %8.3f %14.3f' % ('%s: %s' % k, a[0], a[1] / a[0], a[2] / a[0]))
