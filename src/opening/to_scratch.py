#!/usr/bin/env python3
"""Rows for the scratch store (tools/scratch) from what src/opening left on disk.
   python3 to_scratch.py kill  > kill.jsonl     killed rules, smallest counterexample (from WRITEUP.md)
   python3 to_scratch.py dead  > dead.jsonl     sampled dead openings, out/sample_{N,A}_{30,50}.txt (op --sample)
   python3 to_scratch.py stat  > stat.jsonl     per-tree benchmark outcomes, out/h_*.res (runbench.sh)"""
import sys, json, glob, re
def kills():
    K = [  # rule, class, tree, n, line, checked_to
     ("an opening with Q (a vertex of largest demand on an end dot) is live", "N", "0-1 0-3 0-5 1-2 3-4", 6, "3 1 5 0", "smallest"),
     ("an opening with Q is live", "A", "0-1 0-3 0-5 0-6 1-2 3-4", 7, "5 3 1 2 0", "smallest"),
     ("a live opening has Q", "N,A", "4-3 3-0 0-1 1-2", 5, "3 1 0 4", "smallest"),
     ("demands monotone along the line implies live", "A", "0-1 0-5 0-7 1-2 1-3 1-4 5-6", 8, "5 1 3 7 2 0", "smallest"),
     ("demand valley (decreasing to the middle) implies live", "A", "0-1 0-4 0-7 1-2 2-3 4-5 4-6", 8, "4 3 1 2 5 0", "smallest"),
     ("largest remaining component on an end dot implies live", "A", "0-1 0-4 0-7 1-2 2-3 4-5 4-6", 8, "4 3 1 2 5 0", "smallest"),
     ("end port implies live", "A", "0-1 0-4 0-6 1-2 2-3 4-5", 7, "4 1 6 0", "smallest"),
     ("every waiting vertex has a T2 slot implies live", "N,A", "3-2 2-1 1-0 0-4 4-5 5-6", 7, "1 4 2 3 0", "smallest"),
     ("an opening containing a centroid, centre or max-degree vertex is live", "N,A", "0-1 0-3 0-4 1-2", 5, "3 1 4 0", "smallest"),
     ("restriction of a one-run growth placement implies live", "N,A", "0-1 0-4 1-2 1-3 4-5", 6, "1 2 0 3", "smallest"),
     ("live implies restriction of a growth placement (any number of runs)", "N,A", "3-2 2-1 1-0 0-4 4-5", 6, "4 2 1 5 0", "smallest"),
     ("chain rule M: some chain has Q on every line", "N", "1-0 1-2 0-8 2-3 3-4 3-6 4-5 6-7 8-9 9-10 9-12 10-11 12-13", 14, None, "holds N n<=13; B,A n<=17"),
     ("chain rule: demands monotone along every line", "N", "1-0 1-2 0-4 0-7 2-3 4-5 5-6 7-8", 9, None, "smallest"),
     ("chain rule: demands monotone along every line", "A", "1-0 1-2 1-5 0-7 2-3 2-4 5-6 7-8 8-9", 10, None, "smallest"),
     ("chain rule: demand valley on every line", "N,A", "1-0 1-2 1-3 0-4 0-7 4-5 4-6 7-8 7-9", 10, None, "smallest"),
     ("leaf-adding under M: for every leaf x some M-chain has x in its last move", "N", "1-0 1-2 1-3 1-4 1-5 0-6 0-8 6-7", 9, "leaf 8", "holds A n<=13"),
     ("every anchor lies on a live start edge", "N", "1-0 1-2 0-6 2-3 3-4 4-5 6-7 7-8 7-11 8-9 8-10 11-12", 13, "anchor 12, start edge 11-12 dead", "holds N,B,A n<=12"),
     ("every anchor lies on a live start edge", "A", "S(5,9,11,24)", 50, "tip of the 9-leg; its only start edge dead (61,216 nodes)", "holds n<=12"),
     ("a start edge at a vertex of maximum degree is live", "N", "1-0 1-2 0-6 2-3 3-4 4-5 6-7 7-8 7-11 8-9 8-10 11-12 11-13", 14, "start edge 8-9 dead", "smallest"),
     ("M as a hard search rule helps the builder", "A", "benchmark 100 dots", 100, "32 of 60 built vs 40 baseline", "benchmark seed 1"),
     ("M or the soft Q bonus helps the builder in class N", "N", "benchmark 50 dots", 50, "M 41, qw 48 of 60 vs 58 baseline", "benchmark seed 1"),
    ]
    for rule, cl, tree, n, line, chk in K:
        yield {"kind": "kill", "tree": tree, "n": n, "data": {"rule": rule, "class": cl,
               "counterexample": {"tree": tree, "line": line}, "checked_to": chk, "source": "src/opening/WRITEUP.md"}}
def dead():
    for f in sorted(glob.glob("out/sample_*_*.txt")):
        cl, dots = re.match(r"out/sample_(\w)_(\d+)", f).groups(); trees = {}; seen = set()
        for l in open(f):
            p = l.split()
            if p[0] == "T": trees[p[1]] = " ".join(p[3:])
            elif p[0] == "S" and p[5] == "D":
                key = (p[1], p[3], p[4])
                if key in seen: continue
                seen.add(key)
                yield {"kind": "dead", "tree": trees[p[1]], "n": int(p[2]),
                       "data": {"class": cl, "tag": p[1], "walk": int(p[3]), "size": int(p[4]),
                                "line": [int(x) for x in p[6].split(",")], "reason": "exhaustive search from the line failed"}}
def stat():
    for f in sorted(glob.glob("out/h_*.res")):
        cfg = f[6:-4]
        for l in open(f):
            m = re.search(r"tree (\S+) n (\d+) result (\S+) time (\S+).*?nodes (\d+)(?: maxdots (\d+))?", l)
            if m: yield {"kind": "stat", "tree": m[1], "n": int(m[2]), "data": {"what": "benchmark build", "config": cfg,
                         "result": m[3], "time": float(m[4]), "nodes": int(m[5]), "maxdots": int(m[6]) if m[6] else None,
                         "command": "src/opening/runbench.sh"}}
for r in {"kill": kills, "dead": dead, "stat": stat}[sys.argv[1]](): print(json.dumps(r))
