import sys, itertools, subprocess, os
sys.path.insert(0, "/home/user/graceful/src/attack2/explore/jumps")
from gsplit import Q
from collections import Counter
def jmset(cands, ordm):
    if not cands: return set()
    inp = "".join(f"{len(c)} " + " ".join(map(str, c)) + "\n" for c in cands)
    env = dict(os.environ); 
    if ordm: env["ORD"] = "1"
    out = subprocess.run(["/home/user/graceful/src/attack2/explore/jumps/jm"], input=inp, capture_output=True, text=True, env=env).stdout.split("\n")
    return {c for c, o in zip(cands, out) if o.startswith("YES")}
def splits(O):
    c = Q(O); half = sum(O); vals = sorted(c); ys = []
    for t in itertools.product(*[range(c[v] + 1) for v in vals]):
        if sum(t) != half: continue
        y = Counter({v: n for v, n in zip(vals, t) if n})
        if sum(v * n for v, n in y.items()) != 0: continue
        ys.append((tuple(sorted(y.elements())), tuple(sorted((c - y).elements()))))
    return ys
fams = [("T",(a,b)) for b in range(2,8) for a in range(1,b)] + [("W",(a,b,c)) for c in range(3,7) for b in range(2,c) for a in range(1,b)] + [("L",(b,c,c)) for c in range(1,5) for b in range(1,6) if (b,c)!=(1,1)]
for name, O in fams:
    if sum(O) > 11: continue
    ys = splits(O)
    allc = sorted(set(a for a,b in ys)|set(b for a,b in ys))
    sk = jmset(allc, True)
    good = [(a,b) for a,b in ys if a in sk and b in sk]
    sym = [(a,b) for a,b in good if tuple(sorted(-x for x in a)) == b]
    print(name, O, "sum S parity", sum(sum(range(1,x+1)) for x in O) % 2, "skew-skew splits", len(good), "symmetric", len(sym), good[:1])
