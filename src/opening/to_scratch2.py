#!/usr/bin/env python3
"""Second batch of scratch-store rows from src/opening/out (the set agreed with the helm session, 21 Dec 2026).
   python3 to_scratch2.py MODE > rows.jsonl, MODE one of
   samplelive  live (L, Li) and undecided (U) sampled openings, out/sample_{N,A}_{30,50}.txt      kind line
   startdead   every dead start edge (2-dot opening) in the exact tables                           kind dead
   dead34      every dead 3- and 4-dot opening in the exact tables                                 kind dead
   summary     one row per tree and table: live/dead counts by size s, split by Q                  kind opening_summary
   sample12    uniform sample (seed 1) of 200,000 dead and 200,000 live openings at 12 dots        kind opening
   mreach      every line reachable under chain rule M, class A, n = 9..11, one row per tree     kind mreach
   tables      the feature/tournament/leaf-adding text tables, one row per file                   kind stat
   leaffail    (tree, leaf) pairs with no M-chain ending in that leaf, out/leaflast_*.txt          kind kill
Q = some vertex of largest demand (vertices of T - S hanging on it) sits on an end dot of the line."""
import sys, json, glob, re, random
from feat import TreeInfo
EXACT = {"out/opsmall_T.txt": "T", "out/opsmall_N.txt": "N", "out/opsmall_B.txt": "B", "out/opsmall_A.txt": "A",
         "out/op12_T.txt": "T", "out/op12_N.txt": "N", "out/op12_B.txt": "B", "out/op12_A.txt": "A",
         "out/op13_N.txt": "N", "out/op13_N_tail.txt": "N", "out/op14_N.txt": "N"}
def trees(path):
    """yield (tag, n, edges, header, rows) with rows = (s, live, line string)"""
    cur = None
    for l in open(path):
        p = l.split()
        if not p: continue
        if p[0] == "T":
            if cur: yield cur
            k = p.index("buildable") if "buildable" in p else len(p)
            cur = (p[1], int(p[2]), " ".join(p[3:k]), " ".join(p[k:]), [])
        elif p[0] == "O": cur[4].append((int(p[2]), int(p[3]), p[4]))
    if cur: yield cur
def adj_of(n, edges):
    a = [[] for _ in range(n)]
    for e in edges.split(): x, y = map(int, e.split("-")); a[x].append(y); a[y].append(x)
    return a
def qflag(line, ti):
    S = set(line); dem = [sum(ti.sub(y, v) for y in ti.adj[v] if y not in S) for v in line]
    return int(max(dem[0], dem[-1]) == max(dem))
def cmd(path): return "src/opening: ./op CLASS --opening 8 < out/treesN.txt > " + path
def samplelive():
    for f in sorted(glob.glob("out/sample_*_*.txt")):
        cl = re.match(r"out/sample_(\w)_", f)[1]; T = {}; seen = set()
        for l in open(f):
            p = l.split()
            if p[0] == "T": T[p[1]] = " ".join(p[3:])
            elif p[0] == "S" and p[5] != "D" and (p[1], p[3], p[4]) not in seen:
                seen.add((p[1], p[3], p[4]))
                yield {"kind": "line", "tree": T[p[1]], "n": int(p[2]), "data": {"class": cl, "tag": p[1], "walk": int(p[3]),
                       "size": int(p[4]), "line": p[6], "verdict": {"L": "live", "Li": "live (earlier line of a live walk)", "U": "undecided"}[p[5]],
                       "why": "sampled opening (op --sample), contrast to the dead rows"}}
def deadsizes(sizes):
    for f, cl in EXACT.items():
        for tag, n, e, h, rows in trees(f):
            for s, live, line in rows:
                if not live and s in sizes:
                    yield {"kind": "dead", "tree": e, "n": n, "data": {"class": cl, "size": s, "line": line,
                           "reason": "exact: no chain of the class extends it", "file": f}}
def summary():
    for f, cl in EXACT.items():
        for tag, n, e, h, rows in trees(f):
            ti = TreeInfo(adj_of(n, e)); c = {}
            for s, live, line in rows:
                q = qflag([int(x) for x in line.split(",")], ti) if s < n else 1
                c.setdefault(s, [0, 0, 0, 0])[(0 if live else 1) + (0 if q else 2)] += 1
            yield {"kind": "opening_summary", "tree": e, "n": n, "data": {"class": cl, "header": h,
                   "by_size": {str(s): dict(zip(["live_Q", "dead_Q", "live_notQ", "dead_notQ"], v)) for s, v in sorted(c.items())}}}
def sample12():
    rnd = random.Random(1); K = 200000; res = {0: [], 1: []}; seen = {0: 0, 1: 0}
    for f in sorted(x for x in EXACT if "op12" in x):
        for tag, n, e, h, rows in trees(f):
            for s, live, line in rows:
                seen[live] += 1; r = res[live]; item = (EXACT[f], e, s, line)
                if len(r) < K: r.append(item)
                else:
                    j = rnd.randrange(seen[live])
                    if j < K: r[j] = item
    tis = {}
    for live in (0, 1):
        for cl, e, s, line in res[live]:
            if e not in tis: tis[e] = TreeInfo(adj_of(12, e))
            yield {"kind": "opening", "tree": e, "n": 12, "data": {"class": cl, "size": s, "line": line, "live": live,
                   "Q": qflag([int(x) for x in line.split(",")], tis[e]), "sample": "uniform, seed 1, %d of %d" % (K, seen[live])}}
def mreach():
    for n in (9, 10, 11):
        for tag, nn, e, h, rows in trees("out/opM%d.txt" % n):
            P = 40000; parts = max(1, -(-len(rows) // P))   # split so one row stays near 1.5 MB (store request limit 6 MB)
            for k in range(parts):
                yield {"kind": "mreach", "tree": e, "n": nn, "data": {"class": "A", "rule": "opening=%d:maxend" % n, "header": h,
                       "part": k, "parts": parts, "lines": ";".join("%d:%d:%s" % r for r in rows[k * P:(k + 1) * P]), "format": "size:live:line;..."}}
def tables():
    for f in sorted(glob.glob("out/mine1*.txt") + glob.glob("out/tourney*.txt") + glob.glob("out/leaflast_*.txt") + ["out/livefrac.txt"]):
        yield {"kind": "stat", "data": {"what": "text table " + f[4:], "value": open(f).read(), "command": "see src/opening/WRITEUP.md §8"}}
def leaffail():
    for f in sorted(glob.glob("out/leaflast_*.txt")):
        hdr = None
        for l in open(f):
            if not l.startswith(" "): hdr = l.strip(); continue
            m = re.match(r"\s*\('([^']*)', (\d+), 'NONE'\)", l)
            if m:
                cl, n = re.match(r"(\w) n=(\d+)", hdr).groups()
                yield {"kind": "kill", "tree": m[1], "n": int(n), "data": {"class": cl, "rule": "leaf-adding under M: some M-chain has leaf x in its last move",
                       "counterexample": {"tree": m[1], "leaf": int(m[2])}, "checked_to": hdr,
                       "note": ("star: tool artefact of the start-edge reduction (WRITEUP §6)" if len({x for x in m[1].replace("-", " ").split()}) == 1 + len(m[1].split()) and len({v for v in m[1].replace("-", " ").split() if m[1].replace("-", " ").split().count(v) == len(m[1].split())}) == 1 else "")}}
modes = {"samplelive": samplelive, "startdead": lambda: deadsizes({2}), "dead34": lambda: deadsizes({3, 4}),
         "summary": summary, "sample12": sample12, "mreach": mreach, "tables": tables, "leaffail": leaffail}
for r in modes[sys.argv[1]](): print(json.dumps(r))
