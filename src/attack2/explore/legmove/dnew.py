# dnew.py FILE... : in found builds, count D steps that are NOT two single-leaf insertions in either
# order (neither new leaf alone gives a graceful placement), and tag those by gap/receiver type.
import sys, collections
def graceful(E, N): return sorted(abs(a - b) for a, b in E) == list(range(1, N))
C = collections.Counter(); per = []
for fn in sys.argv[1:]:
    for line in open(fn):
        if 'status=found' not in line: continue
        F = dict(t.split('=', 1) for t in line.split()[1:] if '=' in t)
        E = [tuple(map(int, e.split('-'))) for e in F['start'].split(':', 1)[1].split(',')]
        m = len(E); new = 0
        for step in F['steps'].split(','):
            k, gs, es = step.split(':'); gaps = list(map(int, gs.split('/')))
            newE = [tuple(map(int, p.split('-'))) for p in es.split(';') if not p.startswith('-')]
            sh2 = lambda z: z + sum(1 for g in gaps if z >= g)
            if k == 'D':
                X, Y = gaps[0], gaps[1] + 1
                dec = False
                for (t, p), g in zip(newE, gaps):          # this leaf alone, at gap g
                    old = t - (t > X) - (t > Y) + (0)       # old label of receiver
                    o = t - sum(1 for q in (X, Y) if t > q)
                    E1 = [(a + (a >= g), b + (b >= g)) for a, b in E] + [(o + (o >= g), g)]
                    if graceful(E1, m + 2): dec = True
                C['D'] += 1
                if not dec:
                    C['D_new'] += 1; new += 1
                    C['new ' + ('end+int' if 0 in gaps or m + 1 in gaps else 'int+int') + (' samegap' if gaps[0] == gaps[1] else '')] += 1
            E = [(sh2(a), sh2(b)) for a, b in E] + newE
            m += 2 if k in 'PD' else 1
        per.append(new)
print(dict(C)); print('builds:', len(per), ' with >=1 new D:', sum(1 for x in per if x), ' max new D in one build:', max(per))
