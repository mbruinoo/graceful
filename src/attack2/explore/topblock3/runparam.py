import sys, json
sys.path.insert(0, "../topblock2")
from check import check
from param import build, realise, show
# usage: runparam.py "<types>" "<instances python expr: list of (m,P,nl,u,v)>" "<test expr: generator of (m,P,nl,u,v)>" [time]
types = sys.argv[1]
inst = eval(sys.argv[2])
tests = eval(sys.argv[3])
tm = int(sys.argv[4]) if len(sys.argv) > 4 else 300
r = build(inst, types, time=tm)
print(types, "->", r if not isinstance(r, tuple) else "found opt=%s" % r[1], flush=True)
if isinstance(r, tuple):
    sol = r[0]; show(sol, types)
    bad = []
    for (m, P, nl, u, v) in tests:
        try:
            legs = realise(sol, types, m, P, nl, u, v)
            ok = check(m, 2*P-nl, legs) is True
        except Exception as e: ok = False
        if not ok: bad.append((m, P, nl))
    print("tests", len(list(eval(sys.argv[3]))), "bad", bad[:20])
    print(json.dumps({"types": types, "sol": sol}))
