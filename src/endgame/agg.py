"""agg.py FILE... : read feature rows (tag=..\tkey=val..) and print the dead/live x static decomposition by r."""
import sys, collections
def rows(files):
    for f in files:
        for ln in open(f):
            if not ln.startswith("tag="): continue
            d = {}
            for kv in ln.rstrip("\n").split("\t"):
                k, _, v = kv.partition("="); d[k] = v
            yield d
if __name__ == "__main__":
    C = collections.Counter()
    for d in rows(sys.argv[1:]):
        C[(int(d["r"]), d["live"], d["ext"])] += int(d.get("count", 1))
    print("| r | live | dead | dead, not extendable (static) | dead, extendable (dynamic) | live but not extendable (must be 0) | ext capped |")
    print("|---|---|---|---|---|---|---|")
    for r in sorted({k[0] for k in C}):
        live = sum(v for k, v in C.items() if k[0] == r and k[1] == "1")
        dead = sum(v for k, v in C.items() if k[0] == r and k[1] == "0")
        print("| %d | %d | %d | %d | %d | %d | %d |" % (r, live, dead, C[(r, "0", "0")], C[(r, "0", "1")], C[(r, "1", "0")], C[(r, "0", "-1")] + C[(r, "1", "-1")]))
