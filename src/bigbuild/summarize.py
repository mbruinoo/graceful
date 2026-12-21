"""summarize.py RESFILES... : markdown table of a benchmark (out/CLASS.res from bench.sh).
Cell = found/tried (median seconds over found trees; U = undecided at the cap, X = NONE: search space exhausted)."""
import sys, statistics, collections, os
cols = []; data = collections.defaultdict(dict); fams = ["random", "caterpillar", "spider", "lobster", "tab"]
for f in sys.argv[1:]:
    c = os.path.basename(f).rsplit(".", 1)[0]; cols.append(c)
    for ln in open(f):
        t = ln.split()
        if len(t) < 8 or t[2] != "tree": continue
        size, fam, res, sec, two = int(t[0]), t[1], t[7], float(t[9]), int(t[13])
        data[(size, fam)].setdefault(c, []).append((res, sec, two))
print("| dots | family | " + " | ".join(cols) + " |"); print("|---|---|" + "---|" * len(cols))
tot = collections.defaultdict(lambda: [0, 0])
for size in sorted({k[0] for k in data}):
    for fam in fams:
        if (size, fam) not in data: continue
        cells = []
        for c in cols:
            r = data[(size, fam)].get(c, [])
            if not r: cells.append(""); continue
            fnd = [x for x in r if x[0] == "FOUND"]; none = sum(x[0] == "NONE" for x in r)
            med = "%.1f" % statistics.median(x[1] for x in fnd) if fnd else "–"
            two = " two %.0f" % statistics.median(x[2] for x in fnd) if fnd and c[0] != "T" else ""
            cells.append("%d/%d (%s s%s)%s" % (len(fnd), len(r), med, two, " X%d" % none if none else ""))
            tot[(size, c)][0] += len(fnd); tot[(size, c)][1] += len(r)
        print("| %d | %s | %s |" % (size, fam, " | ".join(cells)))
    print("| %d | **all** | %s |" % (size, " | ".join("**%d/%d**" % tuple(tot[(size, c)]) for c in cols)))
# second table: where the undecided searches stopped (mean and largest number of dots short of the whole tree)
print("\n| dots | " + " | ".join(cols) + " |"); print("|---|" + "---|" * len(cols))
for size in sorted({k[0] for k in data}):
    cells = []
    for c in cols:
        sh = []
        for f in sys.argv[1:]:
            if os.path.basename(f).rsplit(".", 1)[0] != c: continue
            for ln in open(f):
                t = ln.split()
                if len(t) > 17 and int(t[0]) == size and t[7] == "UNDECIDED": sh.append(size - int(t[-1]))
        cells.append("%d undecided, %.1f short (max %d)" % (len(sh), sum(sh) / len(sh), max(sh)) if sh else "none undecided")
    print("| %d | %s |" % (size, " | ".join(cells)))
