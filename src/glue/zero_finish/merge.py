#!/usr/bin/env python3
"""One file with one complete entry per kernel (the one with fewest small leaves, then fewest rows).   python3 merge.py OUT FILE..."""
import sys, json
from coverage import canon
best = {}
for fn in sys.argv[2:]:
    for l in open(fn):
        d = json.loads(l)
        if d['left']: continue
        A0 = d['mode'] in ('V', 'P') and len(d['qs']) > 3; k = (canon(d['par'], d['v'], d['s'], d['qs']), A0); c = (len(d.get('Z') or []), len(d['rows']))
        if k not in best or c < best[k][0]: best[k] = (c, d)
with open(sys.argv[1], 'w') as o:
    for c, d in best.values():
        for r in d['rows']: r.pop('res', None)
        o.write(json.dumps({k: d[k] for k in ('name', 'mode', 'par', 'qs', 'v', 's', 'left', 'Z', 'm') if k in d} | {'rows': d['rows']}, separators=(',', ':'))+'\n')
print(len(best), 'kernels', sum(len(d['rows']) for _, d in best.values()), 'rows')
