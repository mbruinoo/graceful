"""tailtest.py LO HI COUNT SEED : random caterpillar X (at most 3 edges per node, ending with a leafed spine node) of LO..HI nodes, bare tail of k nodes, v = its end; only stuck cases: v's side R odd and larger than the other side, v in the middle, tail more than half.
For each: is there a shorter tail k - 4c whose tree has a labelling with v in the middle and an edge xy of the tail (or at its start) with place(x)+place(y) = |side of y| - 1, place(x) < c?  Labellings from out/request, inserted by tailinsert.insert, result checked from the definition."""
import sys, random, subprocess
from tailinsert import insert, ok
LO, HI, C, sd = map(int, sys.argv[1:5]); R = random.Random(sd); TRY = 60
def tree(w):
    L = len(w); lv = [i for i in range(L) if w[i] == "1"]; return [(i, i + 1) for i in range(L - 1)] + [(i, L + k) for k, i in enumerate(lv)], [i % 2 for i in range(L)] + [1 - i % 2 for i in lv]
jobs = []
while len(jobs) < C:
    m = R.randrange(LO, HI + 1); X = ""
    p1 = R.choice((.2, .5, .8, 1.0))
    while len(X) + X.count("1") < m - 2: X += "1" if R.random() < p1 else "0"
    X += "1"; m = len(X) + X.count("1")
    for k in range(m, m + 9):
        w = X + "0" * k; E, S = tree(w); v = len(w) - 1; r = S.count(S[v])
        if r % 2 and r > len(S) - r: jobs.append((X, k)); break
req = []; key = []
for j, (X, k) in enumerate(jobs):
    for c in range(1, k // 4 + 1):
        k0 = k - 4 * c
        if k0 < 1: break
        w = X + "0" * k0; E, S = tree(w); v = len(w) - 1; r = S.count(S[v])
        for _ in range(TRY): req.append("%s %d %d 0 0 5 -1 -1" % (w, v, (r - 1) // 2)); key.append((j, c, w))
out = subprocess.run(["out/request", "3000", "30"], input="\n".join(req) + "\n", capture_output=True, text=True).stdout.split("\n"); out = [l for l in out if " :" in l]
assert len(out) == len(req), (len(out), len(req))
good = {}; feas = set()
D = {}
for q, l in zip(range(len(req)), out): D.setdefault(l.split(" :")[0], []).append(l.split(" :")[1].split())
cnt = {}
for q, (j, c, w) in enumerate(key):
    h = req[q]; i = cnt.get(h, 0); cnt[h] = i + 1; a = D[h][i % len(D[h])]
    if a[0] in ("open", "none"): continue
    if j in good: continue
    pl = list(map(int, a)); E, S = tree(w); lx = len(jobs[j][0])
    for e in E:
        if not (max(e) < len(w) and max(e) >= lx): continue
        for x, y in (e, e[::-1]):
            if pl[x] + pl[y] == S.count(S[y]) - 1 and pl[x] < c <= 12:
                z = insert(E, S, pl, x, y, c)
                if z and z != "nopath":
                    assert ok(*z); n = len(z[1]); f = z[1].count(z[1][len(w) - 1]); assert z[2][len(w) - 1] * 2 == f - 1; good[j] = (c, pl[x])
rest = [(X, k) for j, (X, k) in enumerate(jobs) if j not in good]; req = []
for X, k in rest:
    w = X + "0" * k; E, S = tree(w); v = len(w) - 1; r = S.count(S[v]); req.append("%s %d %d 0 0 5 -1 -1" % (w, v, (r - 1) // 2))
out = subprocess.run(["out/request", "3000", "4000"], input="\n".join(req) + "\n", capture_output=True, text=True).stdout.split("\n") if req else []; D = {l.split(" :")[0]: l.split(" :")[1].split() for l in out if " :" in l}
direct = 0; op = set()
for q, (X, k) in zip(req, rest):
    a = D[q]; E, S = tree(X + "0" * k)
    if a[0] in ("open", "none"): op.add((X, k, len(S), a[0])); continue
    pl = list(map(int, a)); assert ok(E, S, pl) and pl[len(X) + k - 1] * 2 == S.count(S[len(X) + k - 1]) - 1; direct += 1
print("X of", LO, "to", HI, "nodes: stuck cases", len(jobs), "built by insertion", len(good), "of the rest found directly", direct, "neither", len(op), sorted(op, key=lambda t: t[2])[-6:])
