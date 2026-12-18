#!/usr/bin/env python3
"""Post one status line to the progress relay and leave the card open.

    python3 tools/relay/say.py "Card title" "What I am doing now, in one sentence"
    python3 tools/relay/say.py "Card title" "Testing: two-block insert, legs 3,3,4" --edges '[[0,7,1],[7,2],[2,5]]'
    python3 tools/relay/say.py "Card title" "Result: fails at legs 2,2,4,4" --done 3 --total 5
    python3 tools/relay/say.py "Card title" "Testing: which leg lengths fit" --expected "long legs always fit" --panels @panels.json
    python3 tools/relay/say.py "Card title" "Stopped: no surviving rule" --end done

Use this for thinking work (proofs, small experiments, reading), where there is no long job to pipe through
relay_tail.py.  Unlike relay_tail.py it does NOT add a "Run ended" line afterwards, and it marks the card "keep", so the
page keeps showing it (with its age) until a later call passes --end (built | done | cap | stranded | ended).
--edges draws a placement on the bracket line: a JSON list of [label, label] or [label, label, c]
  (c = 1 red highlight, 2.. one colour per group, e.g. per spider leg).
--panels draws several small placements side by side, for comparing cases: a JSON list (or @file.json) of
  {"t": title, "edges": [...], "chips": [["3","ok"],["4","no"]], "c": "chips caption", "n": "note"}.
  tools/relay/panels.py builds these for spiders.  Up to 24 panels; keep the whole post under about 24,000 characters.
--state working (default) | done | waiting sets the badge beside the title: "Working" pulses (and turns to "Quiet N min"
  after 15 minutes without a post), "Done" is green and the card stays on the page (unlike --end, which hides it).
--done K --total N fills the bar: use it for "step K of N" of the plan for this card, or cases checked so far.
--expected / --result add "Expected: ..." and "Result: ..." lines under the message (write Expected before running).
Reads RELAY_URL and WRITE_TOKEN from ~/.relay/env (not in the repo).  Post no personal information."""
import sys, os, json, argparse, urllib.request
p = argparse.ArgumentParser(); p.add_argument("run"); p.add_argument("msg")
p.add_argument("--edges"); p.add_argument("--panels"); p.add_argument("--expected"); p.add_argument("--result"); p.add_argument("--done", type=int); p.add_argument("--total", type=int); p.add_argument("--end"); p.add_argument("--small", action="store_true"); p.add_argument("--state", choices=["working", "done", "waiting"], default="working")
a = p.parse_args()
env = dict(l.strip().split("=", 1) for l in open(os.path.expanduser("~/.relay/env")) if "=" in l)
def load(x): return json.load(open(x[1:])) if x.startswith("@") else json.loads(x)
msg = a.msg + ("\nExpected: " + a.expected if a.expected else "") + ("\nResult: " + a.result if a.result else "")
o = {"msg": msg, "keep": True, "state": a.state}
if a.edges: o["edges"] = load(a.edges)
if a.panels: o["panels"] = load(a.panels)
if a.small: o["small"] = True
if a.done is not None and a.total: o["done"] = a.done; o["total"] = a.total
if a.end: o["end"] = a.end
req = urllib.request.Request(env["RELAY_URL"] + "/in", data=json.dumps({"run": a.run, "text": json.dumps(o)}).encode(),
                             headers={"Authorization": "Bearer " + env["WRITE_TOKEN"], "Content-Type": "application/json"})
try: urllib.request.urlopen(req, timeout=10).read()
except Exception as e: sys.exit("relay post failed: %s" % e)
