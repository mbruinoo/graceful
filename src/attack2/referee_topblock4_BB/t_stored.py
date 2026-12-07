import json
from tb import *
U = json.load(open(DATA + '/bases_unified.json')); Ev = json.load(open(DATA + '/bases_even.json'))
cnt = 0; bad = []
for key, d in U.items():
    m, e = key.split(':')
    m = int(m)
    for t, legs in d.items():
        legs = [tuple(x) for x in legs]; t = int(t); cnt += 1
        if e == 'direct':
            ok = valid(m, legs) and len(legs) == t
        else:
            e_ = int(e); ok = valid(m, legs) and is_split(legs, t) and m + 2*len(legs) - 2*t == e_ and (t + e_) % 3 == 0
        if not ok: bad.append((key, t))
for m, d in Ev.items():
    m = int(m)
    for n, legs in d['C'].items():
        legs = [tuple(x) for x in legs]; n = int(n); cnt += 1
        if not (valid(m, legs) and is_split(legs, n) and m + 2*len(legs) == 2*n): bad.append(('even C', n))
    for k, legs in d['direct'].items():
        legs = [tuple(x) for x in legs]; cnt += 1
        if not (valid(m, legs) and len(legs) == int(k)): bad.append(('even direct', k))
print("stored blocks checked:", cnt, "bad:", bad)
# also: multiple splits of stored blocks differ by multiples of 3 (L1)
viol = 0
for key, d in U.items():
    m, e = key.split(':')
    if e == 'direct': continue
    for t, legs in d.items():
        legs = [tuple(x) for x in legs]; m_ = int(m)
        sp = all_splits(m_, legs)
        for T in sp:
            ee = m_ + 2*len(legs) - 2*T
            if (T + ee) % 3: viol += 1
print("L1 residue violations over all splits of stored blocks:", viol)
