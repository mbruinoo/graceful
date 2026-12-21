#!/usr/bin/env python3
"""Scratch store: keep the scratch paper of a search (chains, dead lines, killed rules) and query it later.

    ./prog | python3 tools/scratch/scratch.py save RUN         # stdin: one JSON object per line
    python3 tools/scratch/scratch.py save RUN --file rows.jsonl
    python3 tools/scratch/scratch.py query "select kind, count(*)::int c from scratch group by kind"
    python3 tools/scratch/scratch.py query "select tree, data from scratch where kind = $1 and n = $2 limit 20" chain 12

One table, `scratch`: id, t (time saved), kind, run, tree, n, data (jsonb).
A row to save is {"kind": ..., "tree": ..., "n": ..., "data": {...}}; kind is required, the rest optional.
  kind  what the row is. Shared kinds (see tools/scratch/README.md): chain, dead, kill, line, stat.  New kinds are fine.
  tree  the tree, as edges "0-1 1-2 ..." or a family name such as "S(3,4,5)" or "T(1,2,79)".
  n     number of dots.
  data  anything else, as JSON: the moves, the line, the rule, the counterexample.
RUN names the run that made the rows: say which folder and command, e.g. "whyend: ./mchain 13 A", so a number
found here can be traced to a command in the repo.  Queries are read-only: one SELECT or WITH statement.
Reads SCRATCH_URL from the environment, else from ~/.relay/env (not in the repo).  No key is needed in a cloud
session of the "graceful" environment: the network proxy adds it.
Trees, lines and counters only; nothing personal."""
import sys, os, json, urllib.request
def env():
    e = {}
    p = os.path.expanduser("~/.relay/env")
    if os.path.exists(p): e = dict(l.strip().split("=", 1) for l in open(p) if "=" in l)
    e.update({k: os.environ[k] for k in ("SCRATCH_URL", "SCRATCH_TOKEN") if k in os.environ})
    e.setdefault("SCRATCH_TOKEN", "proxy-injected")   # in the cloud environment the network proxy adds the real key
    if "SCRATCH_URL" not in e: sys.exit("set SCRATCH_URL")
    return e
def post(path, obj):
    e = env()
    req = urllib.request.Request(e["SCRATCH_URL"] + path, data=json.dumps(obj).encode(),
                                 headers={"Authorization": "Bearer " + e["SCRATCH_TOKEN"], "Content-Type": "application/json"})
    try: return json.loads(urllib.request.urlopen(req, timeout=60).read())
    except urllib.error.HTTPError as x: sys.exit("scratch: %s %s" % (x.code, x.read().decode()[:400]))
def save(run, src):
    batch, size, total = [], 0, 0
    def flush():
        nonlocal batch, size, total
        if batch: total += post("/db/save", {"run": run, "rows": batch})["saved"]; batch, size = [], 0
    for l in src:
        l = l.strip()
        if not l: continue
        r = json.loads(l)
        if "kind" not in r: sys.exit("every row needs a kind")
        batch.append(r); size += len(l)
        if len(batch) >= 5000 or size > 2_000_000: flush()
    flush(); print("saved", total)
if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "save":
        save(a[1], open(a[3]) if len(a) >= 4 and a[2] == "--file" else sys.stdin)
    elif len(a) >= 2 and a[0] == "query":
        for r in post("/db/query", {"sql": a[1], "params": a[2:]})["rows"]: print(json.dumps(r))
    else: sys.exit(__doc__)
