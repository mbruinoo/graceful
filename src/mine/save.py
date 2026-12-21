#!/usr/bin/env python3
"""save.py MODE > rows.jsonl for the scratch store.  MODE: kill (tournament kills: out/ty_{N,A}_{13,15}.txt, out/kill_*.txt)
| universal (kind universal: the counterexample trees)."""
import sys, json, glob, re
from universal import U
name = {}
if sys.argv[1] == "universal":
    for k, t in U: print(json.dumps({"kind": "universal", "tree": " ".join("%d-%d" % e for e in t.E), "n": t.n, "data": {"name": k, "use": "test any chain rule on these first: src/mine/kill.sh CLASS RULE"}}))
else:
    for f in sorted(glob.glob("out/ty_[NA]_1[35].txt")):
        for l in open(f):
            m = re.match(r"(\w) (\S+) FAILS n=(\d+) trees=(\d+) undec=(\d+) :: (.*)", l)
            if m:
                trees = [x.strip() for x in m[6].split(";") if x.strip()]
                print(json.dumps({"kind": "kill", "tree": trees[0], "n": int(m[3]), "data": {"rule": "line rule on every line of a chain: " + m[2] + " (names in src/mine/chain.cpp)", "class": m[1],
                      "counterexample": {"tree": trees[0], "line": None}, "all_failing_trees_at_this_n": trees, "undecided_at_this_n": int(m[5]), "checked_to": "smallest: holds on all trees n = 7..%d" % (int(m[3]) - 1), "source": "src/mine/tourney.sh"}}))
