"""Per-tree summary of out_<n>.txt written by debts.cpp.
Usage: python3 -B summarise.py 7 8 9 10 11 12 13
"""
import sys, collections

def is_caterpillar(code):
    # rebuild tree from canonical parenthesis code(s) and test: removing leaves leaves a path
    import itertools
    adj = collections.defaultdict(list)
    cnt = [0]
    def parse(s, i, parent):
        v = cnt[0]; cnt[0] += 1
        if parent is not None:
            adj[v].append(parent); adj[parent].append(v)
        i += 1
        while s[i] == '(':
            i = parse(s, i, v)
        return i + 1
    parts = code.split('|')
    r0 = cnt[0]; parse(parts[0], 0, None)
    if len(parts) == 2:
        r1 = cnt[0]; parse(parts[1], 0, None)
        adj[r0].append(r1); adj[r1].append(r0)
    n = cnt[0]
    inner = [v for v in range(n) if len(adj[v]) > 1]
    return all(sum(1 for w in adj[v] if len(adj[w]) > 1) <= 2 for v in inner), n

for n in sys.argv[1:]:
    rows = []
    for line in open(f"out_{n}.txt"):
        if not line.startswith("T "):
            continue
        parts = line.split()
        code = parts[1]
        d = dict(p.split("=", 1) for p in parts[2:])
        rows.append((code, d))
    N = len(rows)
    def hist(key):
        return dict(sorted(collections.Counter(int(d[key]) for _, d in rows).items()))
    print(f"n={n} trees={N}")
    for key in ["minMaxDebt", "minTotal", "minMaxSim", "minIndebt", "minRuns", "minSkips", "minTidyA"]:
        print(f"  {key:12s}", hist(key))
    # comparisons
    eq = collections.Counter()
    for code, d in rows:
        md = int(d["minMaxDebt"]); R = int(d["minRuns"]); s = int(d["minSkips"]); td = int(d["minTidyA"]); ind = int(d["minIndebt"])
        eq["md==runs-1"] += md == R - 1
        eq["md==skips"] += md == s
        eq["md==tidyA"] += md == td
        eq["indebt==tidyA"] += ind == td
        eq["md>=runs-1"] += md >= R - 1
        eq["md>=skips"] += md >= s
        cat, _ = is_caterpillar(code)
        eq["md==0 iff caterpillar"] += ((md == 0) == cat)
        eq["md<=1 iff caterpillar"] += ((md <= 1) == cat)
        eq["mdAtMinRuns==md"] += int(d["mdAtMinRuns"]) == md
        eq["mdAtMinSkips==md"] += int(d["mdAtMinSkips"]) == md
    print("  comparisons (number of trees where true):", dict(eq))
    # joint table minMaxDebt x minSkips
    jt = collections.Counter((int(d["minMaxDebt"]), int(d["minSkips"])) for _, d in rows)
    print("  joint (minMaxDebt, minSkips):", dict(sorted(jt.items())))
    jt = collections.Counter((int(d["minMaxDebt"]), int(d["minRuns"])) for _, d in rows)
    print("  joint (minMaxDebt, minRuns):", dict(sorted(jt.items())))
    jt = collections.Counter((int(d["minMaxDebt"]), int(d["minTidyA"])) for _, d in rows)
    print("  joint (minMaxDebt, minTidyA):", dict(sorted(jt.items())))
    top = max(int(d["minMaxDebt"]) for _, d in rows)
    for code, d in rows:
        if int(d["minMaxDebt"]) >= max(3, top):
            print(f"  needs max debt {d['minMaxDebt']}: {code}  example build {d['ex']}")
