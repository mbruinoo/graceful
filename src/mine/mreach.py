#!/usr/bin/env python3
"""mreach.py > out/xr_uM.tsv: every line reachable under chain rule M (class A, n = 9..11), from the store's mreach rows, as feature rows."""
import sys, json, subprocess, os; big = False
S = "../../tools/scratch/scratch.py"; last = 0
while True:
    r = subprocess.run([sys.executable, S, "query", "select id::text id, tree, n, data->>'lines' l from scratch where kind='mreach' and id > %s order by id limit %d" % (last, 1 if last and big else 12)], capture_output=True, text=True)
    if r.returncode: big = True; r = subprocess.run([sys.executable, S, "query", "select id::text id, tree, n, data->>'lines' l from scratch where kind='mreach' and id > %s order by id limit 1" % last], capture_output=True, text=True); assert r.returncode == 0, r.stderr
    else: big = False
    rows = [json.loads(x) for x in r.stdout.splitlines()]
    if not rows: break
    for q in rows:
        last = q["id"]
        for x in q["l"].split(";"):
            s, live, line = x.split(":")
            if int(s) < q["n"]: print("\t".join(("A", live, s, line, str(q["n"]), q["tree"])))
