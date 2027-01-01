"""Second search, no use of the counting rule: put every node of the rest on distinct numbers
(itertools), give the pile what is left, look at the lengths.  Counts must equal `scan count`.
usage: check.py DIR count-file"""
import sys, json, itertools
from rests import excepted, carries, name

d = sys.argv[1]
rs = {c["id"]: c for c in json.load(open(d + "/rests.json"))}
want = {(int(p[1]), int(p[2])): int(p[3]) for p in (l.split() for l in open(d + "/" + sys.argv[2])) if p[0] == "C"}
done = diff = zeros = 0
for (i, k), n in sorted(want.items()):
    c = rs[i]; r, par, v, prev = c["r"], c["par"], c["v"], c["prev"]
    if k > {2: 25, 3: 20, 4: 13}[r]: continue
    m = r + k; got = 0; full = set(range(1, m + 1))
    for f in itertools.permutations(range(m + 1), r + 1):
        if f[v] != 0 or (v == 0 and False): continue
        if any(prev[j] and f[j] <= f[prev[j]] for j in range(1, r + 1)): continue
        x = f[0]; L = {abs(f[j] - f[par[j]]) for j in range(1, r + 1)}
        if len(L) != r: continue
        pile = {abs(z - x) for z in range(m + 1) if z not in f}
        if len(pile) == k and pile | L == full: got += 1
    # scan takes p on 0 only (its mirror p on N is not counted) when v = p
    done += 1; diff += got != n
    if v:
        e = excepted(par, v, k); bad = bool(e) and not carries(e[0], e[1])
        zeros += got == 0
        if (got == 0) != bad: print("zero not as the divisor rule says:", name(c), k); diff += 1
    if got != n: print("differs:", name(c), k, got, n)
print("(rest, v, k) counted twice:", done, " without a labelling:", zeros, " disagreements:", diff)
sys.exit(diff > 0)
