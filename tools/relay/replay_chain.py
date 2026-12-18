#!/usr/bin/env python3
"""Replay finished builds (src/attack2/explore/zerobuild/chains/*.chain) on the progress page as moving bracket pictures:
one frame per move, new brackets in red, label 0 never moves.  Usage: replay_chain.py chainfile [minutes] [seconds per frame]"""
import sys, os, json, time, urllib.request
env = dict(l.strip().split("=", 1) for l in open(os.path.expanduser("~/.relay/env")) if "=" in l)
def post(run, o):
    req = urllib.request.Request(env["RELAY_URL"] + "/in", data=json.dumps({"run": run, "text": json.dumps(o)}).encode(),
                                 headers={"Authorization": "Bearer " + env["WRITE_TOKEN"], "Content-Type": "application/json"})
    try: urllib.request.urlopen(req, timeout=10).read()
    except Exception: pass
def builds(path):
    cur = None
    for l in open(path):
        t = l.split()
        if not t: continue
        if t[0] == "TREE":
            if cur: yield cur
            nums = list(map(int, t[4:])); cur = {"name": t[1], "n": int(t[2]), "E": list(zip(nums[0::2], nums[1::2])), "steps": []}
        elif t[0] == "START": cur["start"] = (int(t[1]), int(t[2]))
        elif cur is not None and t[0] in "LDPT": cur["steps"].append((t[0], [tuple(map(int, x.split(":"))) for x in t[1:]]))
    if cur: yield cur
def frames(b):
    order = list(b["start"]); out = [(order[:], set(), "start: one bracket, 0 on the chosen vertex")]
    names = {"L": "one leaf", "D": "two leaves", "P": "a pendant pair", "T": "three leaves"}
    for mv, pts in b["steps"]:
        for p, v in sorted(pts): order.insert(p, v)
        out.append((order[:], {v for p, v in pts}, "added " + names.get(mv, mv)))
    return out
def ok(b):
    try:
        o = frames(b)[-1][0]; lab = {v: i for i, v in enumerate(o)}
        return len(o) == b["n"] and lab[b["start"][0]] == 0 and sorted(abs(lab[x] - lab[y]) for x, y in b["E"]) == list(range(1, b["n"]))
    except Exception: return False
path = sys.argv[1]; mins = float(sys.argv[2]) if len(sys.argv) > 2 else 20; dt = float(sys.argv[3]) if len(sys.argv) > 3 else 1.2
B = [b for b in builds(path) if ok(b)]; print(len(B), "verified builds"); t0 = time.time(); i = 0
run = "Replay of finished builds: %d-vertex random trees, 0 held fixed" % B[0]["n"]
while time.time() - t0 < mins * 60:
    b = B[i % len(B)]; i += 1; F = frames(b)
    for k, (order, newv, what) in enumerate(F):
        lab = {v: j for j, v in enumerate(order)}
        post(run, {"msg": "tree %d of %d, %s" % ((i - 1) % len(B) + 1, len(B), what), "done": len(order), "total": b["n"],
                   "edges": [[lab[x], lab[y], 1 if (x in newv or y in newv) else 0] for x, y in b["E"] if x in lab and y in lab]})
        time.sleep(dt)
    time.sleep(3)
post(run, {"msg": "Replay stopped.", "end": "ended"})
