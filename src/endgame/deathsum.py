"""deathsum.py FILE... : summary of death walks (death.sh). Per walk: dots of the deepest line, first live ancestor
(missing dots r), or the oldest line decided dead when the node cap stopped the walk (a lower bound on r at death)."""
import sys
rows = []
for f in sys.argv[1:]:
    for ln in open(f):
        if not ln.startswith("death"): continue
        t = ln.split(); tag, n, deep = t[1], int(t[3]), int(t[5])
        path = ln.split("path:")[1].split("firstlive_r")[0].split()
        fl = int(ln.split("firstlive_r")[1].split()[0])
        deadr = [int(x[:-1]) for x in path if x.endswith("D")]
        rows.append((tag, n, deep, fl, max(deadr) if deadr else None))
dec = [r for r in rows if r[3] >= 0]; cap = [r for r in rows if r[3] < 0]
print("walks: %d; decided (first live ancestor found): %d; stopped by the node cap: %d" % (len(rows), len(dec), len(cap)))
if dec:
    v = sorted(r[3] for r in dec); print("first live ancestor, r missing: min %d median %d max %d  (as share of n: %.2f to %.2f)" % (v[0], v[len(v)//2], v[-1], v[0]/dec[0][1], v[-1]/dec[0][1]))
if cap:
    v = sorted(r[4] for r in cap if r[4] is not None); print("capped walks, oldest line decided dead, r missing: min %d median %d max %d" % (v[0], v[len(v)//2], v[-1]))
print("deepest line reached, dots short: median %d" % sorted(r[1] - r[2] for r in rows)[len(rows)//2])
