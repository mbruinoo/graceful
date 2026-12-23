"""ends.py CERT : impossible/open demands per size, by (steps from v to nearer end, places from t to nearer extreme)"""
import sys
from collections import Counter, defaultdict
C = defaultdict(Counter); far = {}
for l in open(sys.argv[1]):
    q, a = l.split(" :"); a = a.strip()
    if a not in ("none", "open"): continue
    w, v, t, P, Q, J, pl, pr = q.split(); v = int(v); t = int(t); L = len(w); n = L + w.count("1")
    i = v if v < L else [k for k in range(L) if w[k] == "1"][v - L]; e = min(i, L - 1 - i); C[n, a][min(e, 5), min(t, 6)] += 1
    if e >= 3: far.setdefault(n, []).append(l.strip())
for k in sorted(C): print(k, sum(C[k].values()), sorted(C[k].items()))
for n in far: print(n, len(far[n]), far[n][:3])
