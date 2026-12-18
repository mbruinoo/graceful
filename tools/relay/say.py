#!/usr/bin/env python3
"""Post one status line to the progress relay and leave the card open.

    python3 tools/relay/say.py "Card title" "What I am doing now, in one sentence"
    python3 tools/relay/say.py "Card title" "Testing: two-block insert, legs 3,3,4" --edges '[[0,7,1],[7,2],[2,5]]'
    python3 tools/relay/say.py "Card title" "Result: fails at legs 2,2,4,4" --done 3 --total 5
    python3 tools/relay/say.py "Card title" "Stopped: no surviving rule" --end done

Use this for thinking work (proofs, small experiments, reading), where there is no long job to pipe through
relay_tail.py.  Unlike relay_tail.py it does NOT add a "Run ended" line afterwards, and it marks the card "keep", so the
page keeps showing it (with its age) until a later call passes --end (built | done | cap | stranded | ended).
--edges draws a placement on the bracket line: a JSON list of [label, label] or [label, label, 1] (1 = highlight).
Reads RELAY_URL and WRITE_TOKEN from ~/.relay/env (not in the repo).  Post no personal information."""
import sys, os, json, argparse, urllib.request
p = argparse.ArgumentParser(); p.add_argument("run"); p.add_argument("msg")
p.add_argument("--edges"); p.add_argument("--done", type=int); p.add_argument("--total", type=int); p.add_argument("--end")
a = p.parse_args()
env = dict(l.strip().split("=", 1) for l in open(os.path.expanduser("~/.relay/env")) if "=" in l)
o = {"msg": a.msg, "keep": True}
if a.edges: o["edges"] = json.loads(a.edges)
if a.done is not None and a.total: o["done"] = a.done; o["total"] = a.total
if a.end: o["end"] = a.end
req = urllib.request.Request(env["RELAY_URL"] + "/in", data=json.dumps({"run": a.run, "text": json.dumps(o)}).encode(),
                             headers={"Authorization": "Bearer " + env["WRITE_TOKEN"], "Content-Type": "application/json"})
try: urllib.request.urlopen(req, timeout=10).read()
except Exception as e: sys.exit("relay post failed: %s" % e)
