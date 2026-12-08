# Usage: python3 mtest.py FAMILY N COUNT SEED [prio]   -> runs used by the greedy multi-run rule
import sys, random, collections, time
from gen import leafy
from multirun import run_rule
fam, N, C, sd = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
prio = sys.argv[5] if len(sys.argv) > 5 else 'deep'
R = random.Random(sd); hist = collections.Counter(); t0 = time.time()
for i in range(C):
    adj, tag, w = leafy(fam, N, R)
    ok, runs, info = run_rule(adj, prio=prio)
    k = sum(1 for v in adj if len(adj[v]) > 1)
    print(tag, 'k', k, 'ok' if ok else f'FAIL({info})', 'runs', runs, flush=True)
    hist[runs if ok else 'fail'] += 1
print(f'{fam} n={N} prio={prio}: runs histogram {dict(sorted(hist.items(), key=str))}  ({time.time()-t0:.0f}s)')
