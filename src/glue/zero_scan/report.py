"""Reads the search results; splits the failures into the excepted ones (divisor rule) and the rest."""
import sys, json, collections
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from rests import excepted, carries, name

d = sys.argv[1]
rs = {c["id"]: c for c in json.load(open(d + "/rests.json"))}
for f in sys.argv[2:]:
    fails = collections.defaultdict(list); limits = []; got = collections.defaultdict(set)
    for ln in open(d + "/" + f):
        p = ln.split()
        if p[0] != "R": continue
        i, k = int(p[1]), int(p[2]); got[i].add(k)
        if p[3] == "none": fails[i].append(k)
        if p[3] == "limit": limits.append((i, k))
    unexpected, missing, late = [], [], {}
    for i, ks in got.items():
        c = rs[i]
        for k in ks:
            e = excepted(c["par"], c["v"], k) if c["v"] else None
            bad = e is not None and not carries(e[0], e[1])
            failed = k in fails[i]
            if failed and not bad: (unexpected if k >= 10 else late.setdefault(c["r"], [])).append((i, k))
            if bad and not failed: missing.append((i, k))
    print(f, ": cases", len(got), "(case,k) pairs", sum(map(len, got.values())), "failures", sum(map(len, fails.values())), "limit hit", len(limits))
    print("   excepted but labelled (a program error if any):", missing[:10])
    print("   failures at k>=10 outside the exceptions:", [(name(rs[i]), k) for i, k in unexpected[:30]], len(unexpected))
    for r, L in sorted(late.items()):
        top = max(k for _, k in L)
        print("   r=%d: failures outside the exceptions at k<10: %d, largest k=%d:" % (r, len(L), top), [name(rs[i]) for i, k in L if k == top][:5])
    ex = [(i, ks) for i, ks in fails.items() if any(k >= 10 for k in ks)]
    for i, ks in ex:
        c = rs[i]; e = excepted(c["par"], c["v"], ks[-1])
        print("   fails:", name(c), "D'(k,%d,%d)" % (e[1], e[2]) if e else "", "k =", [k for k in ks if k >= 10])
    if limits: print("   limit:", [(name(rs[i]), k) for i, k in limits[:30]])
