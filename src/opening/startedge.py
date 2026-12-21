# startedge.py FILE...: start edges (s = 2) by type -- pendant, contains a max-degree vertex, contains a centroid, contains
# a centre vertex -- live / dead / undecided. Works on exact op files (O rows) and sample files (S rows).
import sys
from collections import defaultdict
from feat import TreeInfo
for f in sys.argv[1:]:
    C = defaultdict(lambda: [0, 0, 0]); ti = None; seen = set(); dead = []
    for l in open(f):
        p = l.split()
        if p[0] == 'T':
            n = int(p[2]); adj = [[] for _ in range(n)]
            for e in p[3:]:
                if '-' not in e: break
                a, b = map(int, e.split('-')); adj[a].append(b); adj[b].append(a)
            ti = TreeInfo(adj); tag = p[1]
        elif (p[0] == 'O' and p[2] == '2') or (p[0] == 'S' and p[4] == '2'):
            if p[0] == 'O': u, w = map(int, p[4].split(',')); st = 'L' if p[3] == '1' else 'D'
            else:
                if (tag, p[3]) in seen: continue
                seen.add((tag, p[3])); u, w = map(int, p[6].split(',')); st = {'L': 'L', 'Li': 'L', 'D': 'D', 'U': 'U'}[p[5]]
            k = 'LDU'.index(st); e = {u, w}
            C['all'][k] += 1
            C['pendant' if ti.leaf[u] or ti.leaf[w] else 'inner'][k] += 1
            C['has maxdeg' if e & ti.maxdeg else 'no maxdeg'][k] += 1
            C['has centroid' if e & ti.centroid else 'no centroid'][k] += 1
            C['has centre' if e & ti.centre else 'no centre'][k] += 1
            if st == 'D' and len(dead) < 4: dead.append((tag, u, w, [len(adj[u]), len(adj[w])]))
    print(f, '  '.join('%s %d/%d/%d' % (k, *v) for k, v in C.items()), '| dead e.g.', dead)
