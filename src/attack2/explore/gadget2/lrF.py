# Is F(p,q) = (Y + s) u (Y' - r), |Y| = r, |Y'| = s, with Y, Y' jump multisets?  (inflation of 21)
import sys, itertools, subprocess
from collections import Counter
def F(p, q): return Counter([2*s*v for v in range(1, p+1) for s in (1, -1)] + [s*(2*v-1) for v in range(1, q+1) for s in (1, -1)])
def jm_batch(lists):
    if not lists: return []
    inp = "".join("%d %s\n" % (len(X), " ".join(map(str, X))) for X in lists)
    out = subprocess.run(["./jm"], input=inp, capture_output=True, text=True, timeout=600).stdout.split("\n")
    return [o.startswith("YES") for o in out[:len(lists)]]
def major(X):
    n = len(X)
    if sum(X) != 0: return False
    for sgn in (1, -1):
        xs = sorted((sgn*x for x in X), reverse=True); s = 0
        for j in range(1, n):
            s += xs[j-1]
            if s > j*(n-j): return False
    return True
def search(p, q):
    f = F(p, q); N = 2*(p+q); res = []
    for r in range(1, N):
        s = N - r
        vals = sorted(f)
        cands = []
        for take in itertools.product(*[range(f[v]+1) for v in vals]):
            if sum(take) != r: continue
            Yp = [v for v, t in zip(vals, take) for _ in range(t)]  # these are Y + s
            Y = [v - s for v in Yp]
            if sum(Y) != 0: continue
            rest = list((f - Counter(Yp)).elements())
            Y2 = [v + r for v in rest]
            if sum(Y2) != 0: continue
            if major(Y) and major(Y2): cands.append((tuple(sorted(Y)), tuple(sorted(Y2)), r, s))
        flat = [x for c in cands for x in c[:2]]
        ok = jm_batch(flat)
        for i, c in enumerate(cands):
            if ok[2*i] and ok[2*i+1]: res.append(c)
    return res
if __name__ == "__main__":
    for p in range(0, 5):
        for q in range(1, 5):
            r = search(p, q)
            print(p, q, len(r), r[:3], flush=True)
