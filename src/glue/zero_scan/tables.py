"""Counts for rests of 2 to 4 nodes, and which (rest, v) have no labelling with p on N.
usage: tables.py DIR"""
import sys, json, collections
from rests import excepted, carries, name

d = sys.argv[1]
rs = {c["id"]: c for c in json.load(open(d + "/rests.json"))}
C = collections.defaultdict(dict)
for l in open(d + "/cnt4.txt"):
    p = l.split()
    if p[0] == "C": C[int(p[1])][int(p[2])] = int(p[3])
print("number of labellings (identical branches not told apart) at k = 10, 11, 20, 21, 40:")
for i in sorted(C):
    print("  %-14s" % name(rs[i]), [C[i][k] for k in (10, 11, 20, 21, 40)])
top = set(); seen = set()
for k in (40, 41):
    for l in open(d + "/list5_%d.txt" % k):
        p = l.split(); i, x = int(p[1]), int(p[4])
        seen.add((i, k))
        if x == rs[i]["r"] + k: top.add((i, k))
none = []; near = [c for c in rs.values() if c["r"] <= 5 and c["v"] > 0 and c["par"][c["v"]] == 0]
# the length N joins the numbers 0 and N, so p on N needs v next to p
assert all(rs[i]["v"] == 0 or rs[i]["par"][rs[i]["v"]] == 0 for i, k in top)
for c in near:
    i = c["id"]
    ok = [k for k in (40, 41) if not (e := excepted(c["par"], c["v"], k)) or carries(*e[:2])]
    miss = [k for k in ok if (i, k) not in top]
    if miss: none.append((name(c), miss))
print("rests to 5 nodes, v next to p: %d cases; no labelling with p on N at k = 40 or 41 (though v can carry 0): %d"
      % (len(near), len(none)))
for x in none: print("  ", x[0], x[1])
