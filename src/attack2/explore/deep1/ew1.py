import sys, collections, edgewalk
E = eval(sys.argv[1]); e = eval(sys.argv[2])
n = len(E) + 1; adjT = collections.defaultdict(list)
for a, b in E: adjT[a].append(b); adjT[b].append(a)
for walk, mu, mv in ((True, 1, 'LD'), (True, 2, 'LD'), (True, 100, 'LD'), (False, 1, 'LD'), (False, 0, 'L'), (False, 100, 'LD')):
    ok = edgewalk.search(n, adjT, e[0], e[1], walk, mu, 'D' in mv, 'L' in mv) or edgewalk.search(n, adjT, e[1], e[0], walk, mu, 'D' in mv, 'L' in mv)
    print('walk' if walk else 'free', 'mu<=%d' % mu, mv, ok)
