"""One pattern for all large k: write every number of a found labelling as c or N-c (N the top
number, N = rest size + k) and test the same expressions at other k.
usage: patterns.py DIR file...    writes DIR/patterns.json"""
import sys, json
from rests import excepted, carries, name
from verify import full_check

d = sys.argv[1]
rs = {c["id"]: c for c in json.load(open(d + "/rests.json"))}
TEST = list(range(30, 61)) + [100, 101, 999, 1000, 1001, 1002]

def value(e, m): return e[1] if e[0] == "lo" else m - e[1]
def show(e): return str(e[1]) if e[0] == "lo" else ("N" if e[1] == 0 else "N-%d" % e[1])

best, tried = {}, set()
for fn in sys.argv[2:]:
    for ln in open(d + "/" + fn):
        p = ln.split()
        if p[0] == "R" and p[3] == "found": i, k, vals = int(p[1]), int(p[2]), p[4:]
        elif p[0] == "S": i, k, vals = int(p[1]), int(p[2]), p[4:]
        else: continue
        c = rs[i]; m = c["r"] + k
        if k < 30: continue
        pat = tuple(("lo", a) if 2 * a <= m else ("hi", m - a) for a in map(int, vals))
        if max(e[1] for e in pat) > 12 or (i, pat) in tried: continue
        tried.add((i, pat))
        # rank: p on the top number first, then small constants
        rank = (pat[0] != ("hi", 0), max(e[1] for e in pat), sum(e[1] for e in pat))
        if i in best and best[i][0] <= rank: continue
        if all(full_check(c, K, value(pat[0], c["r"] + K), [value(e, c["r"] + K) for e in pat[1:]]) for K in TEST):
            best[i] = (rank, pat)

json.dump({i: [show(e) for e in b[1]] for i, b in best.items()}, open(d + "/patterns.json", "w"))
for r in range(2, 8):
    cs = [c for c in rs.values() if c["r"] == r]
    have = [c for c in cs if c["id"] in best]
    top = [c for c in have if c["v"] and best[c["id"]][1][0] == ("hi", 0)]
    lack = [c for c in cs if c["id"] not in best]
    def sometimes(c): return c["v"] and any((e := excepted(c["par"], c["v"], k)) and not carries(*e[:2]) for k in range(30, 61))
    print("r=%d: cases %d, one pattern %d (of the v!=p ones, p on N: %d); none: %d excepted in some classes, %d other"
          % (r, len(cs), len(have), len(top), sum(map(bool, map(sometimes, lack))), sum(not sometimes(c) for c in lack)))
    print("      other cases with no pattern found:", [name(c) for c in lack if not sometimes(c)])
if len(sys.argv) > 2:
    print("\nrests of 2 to 4 nodes (numbers of p, then of nodes 1..r):")
    for c in rs.values():
        if c["r"] <= 4:
            print("  %s  %s" % (name(c), " ".join(show(e) for e in best[c["id"]][1]) if c["id"] in best else "-- none"))
