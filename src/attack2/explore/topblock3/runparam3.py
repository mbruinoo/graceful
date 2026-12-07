import sys, json
sys.path.insert(0, "../topblock2")
from check import check
from param3 import build, realise, show
R = int(sys.argv[1]); inst = eval(sys.argv[2]); tests = list(eval(sys.argv[3]))
tm = int(sys.argv[4]) if len(sys.argv) > 4 else 300
out = sys.argv[5] if len(sys.argv) > 5 else None
r = build(inst, R, time=tm)
print("R", R, inst, "->", r if not isinstance(r, tuple) else "found opt=%s" % r[1], flush=True)
if isinstance(r, tuple):
    sol = r[0]; show(sol); bad = []
    for (m, k, u, w) in tests:
        try: ok = check(m, k, realise(sol, m, k, u, w)) is True
        except Exception: ok = False
        if not ok: bad.append((m, k))
    print("tests", len(tests), "bad", bad[:30])
    if out: json.dump(sol, open(out, "w"))
