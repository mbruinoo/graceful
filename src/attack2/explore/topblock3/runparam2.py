import sys, json
sys.path.insert(0, "../topblock2")
from check import check
from param2 import build, realise, show
types = sys.argv[1]; inst = eval(sys.argv[2]); tests = list(eval(sys.argv[3]))
tm = int(sys.argv[4]) if len(sys.argv) > 4 else 300
r = build(inst, types, time=tm)
print(types, "->", r if not isinstance(r, tuple) else "found opt=%s" % r[1], flush=True)
if isinstance(r, tuple):
    sol = r[0]; show(sol, types); bad = []
    for (m, k, u, w) in tests:
        try: ok = check(m, k, realise(sol, types, m, k, u, w)) is True
        except Exception: ok = False
        if not ok: bad.append((m, k))
    print("tests", len(tests), "bad", bad[:20])
    print(json.dumps({"types": types, "sol": sol}))
