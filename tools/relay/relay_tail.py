#!/usr/bin/env python3
"""Pipe a program's output to the progress relay, at most one line a second (the latest line wins).
Usage:  some_search ... | python3 tools/relay/relay_tail.py "run name"
Reads RELAY_URL and WRITE_TOKEN from ~/.relay/env (not in the repo). Passes stdin through to stdout unchanged.
Post counters and tree names only; nothing personal."""
import sys, os, time, json, threading, urllib.request
env = dict(l.strip().split("=", 1) for l in open(os.path.expanduser("~/.relay/env")) if "=" in l)
run = sys.argv[1] if len(sys.argv) > 1 else "run"
latest = [None]; done = [False]; lastjson = [None]
def post(text):
    req = urllib.request.Request(env["RELAY_URL"] + "/in", data=json.dumps({"run": run, "text": text}).encode(),
                                 headers={"Authorization": "Bearer " + env["WRITE_TOKEN"], "Content-Type": "application/json"})
    try: urllib.request.urlopen(req, timeout=10).read()
    except Exception: pass
def pump():
    while True:
        if latest[0] is not None:
            t, latest[0] = latest[0], None; post(t)
        elif done[0]: return
        time.sleep(float(os.environ.get("RELAY_GAP", "1")))
th = threading.Thread(target=pump); th.start()
for line in sys.stdin:
    sys.stdout.write(line); sys.stdout.flush()
    if line.strip():
        latest[0] = line.strip()
        if line.lstrip().startswith("{"): lastjson[0] = line.strip()
done[0] = True; th.join()
# Final line: repeat the last JSON state with an "end" word (built | done | cap | stranded | ended) so the page can
# tell a completed check from one that hit its time cap.  The program may set "end" itself in its last JSON line.
try:
    j = json.loads(lastjson[0]); j.setdefault("end", "ended"); post(json.dumps(j))
except Exception:
    post(json.dumps({"msg": "", "end": "ended"}))
