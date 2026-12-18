#!/usr/bin/env python3
"""Progress for the 'build with 0 held fixed' batches (src/attack2/explore/zerobuild/out): one bar per batch of 80 trees,
green = built, blue = undecided at the time limit, red = no build exists with those moves.  Posts counts only."""
import os, re, glob, json, time, collections, urllib.request
env = dict(l.strip().split("=", 1) for l in open(os.path.expanduser("~/.relay/env")) if "=" in l)
D = "/home/user/graceful/src/attack2/explore/zerobuild"; MV = {"L": "single leaves only", "LD": "one or two leaves at a time", "LDP": "leaves, pairs of leaves, pendant pairs", "LDPT": "all four moves"}
def post(run, obj):
    req = urllib.request.Request(env["RELAY_URL"] + "/in", data=json.dumps({"run": run, "text": json.dumps(obj)}).encode(),
                                 headers={"Authorization": "Bearer " + env["WRITE_TOKEN"], "Content-Type": "application/json"})
    try: urllib.request.urlopen(req, timeout=10).read()
    except Exception: pass
sent = {}
while True:
    groups = collections.defaultdict(list)
    for f in glob.glob(D + "/out/*.out*"): groups[os.path.basename(f).split(".out")[0]].append(f)
    for b, fs in sorted(groups.items()):
        m = re.match(r"([a-z]+)(\d+)_(\w+)$", b)
        if not m: continue
        fam, n, mv = m.groups(); rows = [l.split() for f in fs for l in open(f, errors="replace") if l.strip()]
        c = collections.Counter(r[4] for r in rows if len(r) > 4)
        instf = "%s/inst/%s%s.txt" % (D, fam, n); total = sum(1 for _ in open(instf)) if os.path.exists(instf) else 80
        merged = any(f.endswith(".out") for f in fs)
        quiet = int(time.time() - max(os.path.getmtime(f) for f in fs))
        o = {"msg": "%d built, %d undecided at the time limit, %d with no build possible." % (c["built"], c["cap"], c["exhausted"]) + ("" if merged or quiet < 120 else " No new result for %d min." % (quiet // 60)),
             "done": len(rows), "total": max(total, len(rows)), "cum": [c["built"], c["cap"], c["exhausted"]], "legend": ["built", "undecided at the time limit", "no build possible with these moves"]}
        if merged: o["end"] = "done"
        key = json.dumps(o)
        if sent.get(b) != key:
            post("0 held fixed: %s trees, %s vertices, %s" % ("random" if fam == "r" else fam, n, MV.get(mv, mv)), o); sent[b] = key
    if os.path.exists(D + "/REPORT.md"): break
    time.sleep(15)
