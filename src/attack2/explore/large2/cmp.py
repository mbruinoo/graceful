# compare wfind least-runs-found with exact cvsearch least runs (same tags)
import sys, collections
ex = {l.split()[0]: int(l.split()[1].split('=')[1].split('(')[0]) for l in open(sys.argv[1])}
c = collections.Counter(); slow = 0
for l in open(sys.argv[2]):
    f = l.split(); r = int(f[3].split('=')[1]); c[(ex[f[0]], r)] += 1
    slow = max(slow, float(f[5].split('=')[1]))
print(sys.argv[2], 'pairs (exact, found):', dict(sorted(c.items())), 'max time %.2f s' % slow)
