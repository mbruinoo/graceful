#!/usr/bin/env python3
"""save2.py > rows.jsonl: the later kills (kind kill), each re-run here: chain.cpp must answer NONE on the tree, or the row is not written.   Rows for tools/scratch."""
import subprocess, json, sys
from concurrent.futures import ThreadPoolExecutor
from universal import U, spider
D = {k: t for k, t in U}
def es(t): return " ".join("%d-%d" % e for e in t.E)
J = [("A", r, k) for r, ks in {"Q": ["S(4,12,12)", "S(3,13,13)", "S(4,9,19)", "S(5,14,14)", "S(6,14,14)", "S(13,18,22)"], "Q/Qstar": ["S(4,12,12)", "S(4,9,19)"], "Q/Qshort": ["S(4,12,12)", "S(4,9,19)"],
     "port": ["S(4,9,19)"], "portless=1": ["S(4,9,19)", "S(5,9,11,24)"], "endpc=25": ["S(4,9,19)"], "bur=1": ["S(4,4,4)"], "bur=2": ["S(5,5,5)"], "bur=3": ["S(5,9,11,24)"], "burdem=4": ["S(5,5,5)"],
     "portlessdem=2": ["Star3(5,5,4)", "S(5,9,11,24)"], "bigport=3": ["Star3(5,5,4)", "S(5,9,11,24)"], "offdem=2": ["S(5,5,5)", "Star3(5,5,4)"], "offdem=3": ["S(5,9,11,24)"], "Q+portless=1+bigport=3": ["S(5,5,5)"],
     "burone=2": ["S(12,12,12,17)", "Sep4"], "inwait=2": ["S(12,12,12,17)"], "offwait=2": ["S(12,12,12,17)"], "waiting=3": ["Sep4"], "waiting=4": ["Sep4"]}.items() for k in ks]
J += [("N", r, k) for r, ks in {"Q": ["S(3,10,11)", "BIG17"], "Q/Qshort": ["S(3,10,11)"], "port": ["BIG17", "S(3,10,11)"], "waiting=3": ["Hub2(8)"], "offwait=2": ["BIG17", "S(4,4,4,4)"], "burone=2": ["BIG17"]}.items() for k in ks]
D["S(12,12,12,17)"] = spider(12, 12, 12, 17)
def run(j):
    c, r, k = j; o = subprocess.run(["./chain", c, r, "100"], input=es(D[k]) + "\n", capture_output=True, text=True).stdout; return o.startswith("NONE")
with ThreadPoolExecutor(4) as P:
    for (c, r, k), ok in zip(J, P.map(run, J)):
        if ok: print(json.dumps({"kind": "kill", "tree": es(D[k]), "n": D[k].n, "data": {"rule": "line rule on every line of a chain: " + r + " (names in src/mine/chain.cpp)", "class": c, "name": k, "counterexample": {"tree": k, "line": None},
              "checked_to": "not known to be the smallest failure", "source": "src/mine/save2.py"}}))
        else: print("NOT CONFIRMED", c, r, k, file=sys.stderr)
