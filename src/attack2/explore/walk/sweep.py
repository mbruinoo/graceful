# Coarse sweep: for each random leafy tree, does ANY (X, r, Ds, prio) give a one-run build with walk.py?
# Usage: python3 sweep.py FAMILY N COUNT SEED [prios]
import sys, random, collections
from gen import leafy
from walk import build, PRIOS
fam, N, C, sd = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
prios = list(PRIOS)
import os
S = int(os.environ.get('CONST','0'))
R = random.Random(sd); ok = 0; why = collections.Counter()
for i in range(C):
    adj, tag, w = leafy(fam, N, R, kmax=N//(S+1), counts=(lambda v, R: S)) if S else leafy(fam, N, R)
    found = None; reasons = collections.Counter()
    for X in sorted(adj, key=lambda v: -len(adj[v]))[:3]:
        if len(adj[X]) < 3: continue
        for r in range(2, (len(adj[X]) + 1) // 2 + 1):
            for Ds in range(2 * r - 1, len(adj[X]) + 1):
                for p in prios:
                    res, _ = build(adj, X, Ds, r, p, verify=False)
                    if res == 'ok':
                        res, _ = build(adj, X, Ds, r, p, verify=True)
                        assert res == 'ok', res
                        found = (X, r, Ds, p); break
                    reasons[res.split('@')[0]] += 1
                if found: break
            if found: break
        if found: break
    ok += bool(found)
    if not found: why[reasons.most_common(1)[0][0] if reasons else 'none'] += 1
    print(tag, 'leaves', w, 'FOUND' if found else 'none', found or dict(reasons))
print(f'{fam} n={N}: {ok}/{C} have a one-run walk build; failures mostly: {dict(why)}')
