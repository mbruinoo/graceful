#!/usr/bin/env python3
"""Post a heartbeat for long jobs to the progress relay, so the page shows what is running, what each job last wrote,
and when a job stopped or died.  Usage: python3 tools/relay/watch.py jobs.json
jobs.json: [{"name": ..., "files": glob, "proc": optional pgrep -f pattern, "count": optional regex, "total": optional int}]
Reads RELAY_URL and WRITE_TOKEN from ~/.relay/env.  Posts counters and file tails only; nothing personal."""
import sys, os, re, glob, json, time, subprocess, urllib.request
env = dict(l.strip().split("=", 1) for l in open(os.path.expanduser("~/.relay/env")) if "=" in l)
jobs = json.load(open(sys.argv[1])); t0 = time.time()
def post(run, obj):
    req = urllib.request.Request(env["RELAY_URL"] + "/in", data=json.dumps({"run": run, "text": json.dumps(obj)}).encode(),
                                 headers={"Authorization": "Bearer " + env["WRITE_TOKEN"], "Content-Type": "application/json"})
    try: urllib.request.urlopen(req, timeout=10).read()
    except Exception: pass
def age(s): return "%ds" % s if s < 90 else "%d min" % (s // 60)
live = {j["name"]: True for j in jobs}; seen = {}
while any(live.values()):
    for j in jobs:
        if not live[j["name"]]: continue
        fs = sorted(glob.glob(j["files"]), key=os.path.getmtime)
        last = ""; text = ""
        if fs:
            text = "".join(open(f, errors="replace").read() for f in fs if os.path.getsize(f) < 2_000_000)
            ls = [l for l in open(fs[-1], errors="replace").read().splitlines() if l.strip()]
            last = ls[-1][:140] if ls else ""
        alive = bool(subprocess.run(["pgrep", "-f", j["proc"]], capture_output=True).stdout.strip()) if j.get("proc") else None
        if alive: seen[j["name"]] = True
        quiet = int(time.time() - os.path.getmtime(fs[-1])) if fs else 0
        o = {"msg": ("running" if alive else "stopped" if alive is False else "helper at work") + " | %d output file(s), last written %s ago | last line: %s" % (len(fs), age(quiet), last)}
        if j.get("count") and j.get("total"): o["done"] = len(re.findall(j["count"], text, re.M)); o["total"] = j["total"]
        if alive is False and (seen.get(j["name"]) or time.time() - t0 > 60):
            o["end"] = "done" if (not j.get("total") or o.get("done", 0) >= j["total"]) else "stranded"; live[j["name"]] = False
        if j.get("stopfile") and os.path.exists(j["stopfile"]): o["end"] = "done"; live[j["name"]] = False
        post(j["name"], o)
    time.sleep(20)
