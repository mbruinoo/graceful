# sorts the "NO" lines of zero.cpp: is the failing node the middle of two stars D(a,b)?
import sys, collections
bad = []; cnt = collections.Counter(); ex = []
for l in open(sys.argv[1]):
    if l.startswith('two stars') or l.startswith('random'): ex.append(l.strip())
    if not l.startswith('NO:'): continue
    p = l.split(); r = int(p[2][5:]); nb = collections.defaultdict(list)
    for x in p[4:]:
        a, b = map(int, x.split('-')); nb[a].append(b); nb[b].append(a)
    if len(nb[r]) == 2 and all(len(nb[w]) == 1 for c in nb[r] for w in nb[c] if w != r):
        cnt[tuple(sorted(len(nb[c])-1 for c in nb[r]))] += 1
    else:
        bad.append(l.strip())
print('\n'.join(ex))
print('failing (tree, node) pairs that are the middle of D(a,b), by (a,b):', dict(cnt))
print('failing pairs that are anything else:', len(bad)); print('\n'.join(bad[:10]))
