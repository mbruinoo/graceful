"""Run exc.cpp and summarise.  python3 run.py BIN OUTDIR steps 6 13 | share 6 13   (BIN: the built exc)
Writes merged lists to OUTDIR (scratch, not the repository)."""
import subprocess, sys, os, time
from concurrent.futures import ThreadPoolExecutor

BIN, OUT, mode, lo, hi = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
os.makedirs(OUT, exist_ok=True)
NAMES = ["one leaf", "two leaves", "leg of 2", "three nodes", "leaf, v left with 2", "leaf, p left a leaf"]

START = time.time()
for n in range(lo, hi + 1):
    t0 = time.time()
    if mode == "steps":
        parts = 1 if n < 12 else 3 if n < 14 else 60
        def one(i):                                   # each part is kept, so a stopped run can go on
            path = f"{OUT}/part{n}_{i}of{parts}"
            if not os.path.exists(path):
                if time.time() - START > float(os.environ.get("BUDGET", 1e9)):
                    return None
                out = subprocess.run([BIN, "steps", str(n), str(i), str(parts)], capture_output=True, text=True,
                                     check=True).stdout
                open(path + ".tmp", "w").write(out)
                os.rename(path + ".tmp", path)
            return open(path).read()
        req = {}
        with ThreadPoolExecutor(3) as ex:
            done = list(ex.map(one, range(parts)))
            if None in done:
                print(f"n={n}: {sum(x is not None for x in done)} of {parts} parts done; run again to go on")
                break
            for out in done:
                for line in out.split("\n"):
                    if not line:
                        continue
                    k, m, s, h, name = line.split()
                    a = req.setdefault(k, [0, 0, 0, name])
                    m = int(m)
                    if m & (64 | 128):
                        m |= 2                                # two leaves, either kind
                    a[0] |= m; a[1] |= int(s); a[2] |= int(h)
        R = list(req.values())
        inscope = [r for r in R if r[1]]
        stuck = [r for r in inscope if not r[0] & 1]
        print(f"n={n}: {len(R)} requests ({len(R)-len(inscope)} with no leaf to remove in scope), "
              f"no ready labelling {sum(not r[2] for r in R)}; stuck {len(stuck)} of {len(inscope)} "
              f"= {100*len(stuck)/max(1,len(inscope)):.2f}%  ({time.time()-t0:.0f}s)")
        print(f"  two leaves on stuck requests: same node {sum(r[0]>>6&1 for r in stuck)}, different nodes "
              f"{sum(r[0]>>7&1 for r in stuck)}")
        base = stuck + [r for r in R if not r[1]]
        for label, S in (("stuck", stuck), ("stuck or nothing to remove", base)):
            line = ", ".join(f"{NAMES[b]} {sum(r[0]>>b&1 for r in S)}" for b in range(1, 6))
            left = lambda mask: sum(1 for r in S if not r[0] & mask)
            print(f"  {label}: {len(S)}; cleared by {line}")
            print(f"    left after +two leaves {left(2)}, +leg of 2 {left(2|4)}, +three nodes {left(2|4|8)},"
                  f" +v to 2 {left(2|4|8|16)}, +p to leaf {left(2|4|8|16|32)}")
        with open(f"{OUT}/steps{n}.txt", "w") as f:
            for r in sorted(base, key=lambda r: r[3]):
                f.write(f"{r[3]} mask={r[0]} structural={r[1]}\n")
    else:
        out = subprocess.run([BIN, "share", str(n)], capture_output=True, text=True, check=True).stdout
        rows = [(float(a), float(t), int(m), c) for a, t, m, c in (l.split() for l in out.split("\n") if l)]
        live = [r for r in rows if r[0] > 0]
        free = [r for r in live if not r[2]]          # no leaf on v or on p to put back
        low = min(live)
        print(f"n={n}: {len(rows)} requests with a removable leaf, stuck {len(rows)-len(live)}; leaf on v or p available: "
              f"{sum(r[2] for r in rows)}, of which share 1: {sum(r[2] and r[0] >= 1 for r in rows)}; others not stuck: "
              f"{len(free)}, of which share 1: {sum(r[0] >= 1 for r in free)}; least best-leaf share {low[0]:.4f} at {low[3]}")
        print(f"  among labellings ready at p and at the leaf's node: requests (not stuck) with a leaf of share 1: "
              f"{sum(r[1] >= 1 for r in live)} of {len(live)}, least {min(r[1] for r in live):.4f}  ({time.time()-t0:.0f}s)")
    sys.stdout.flush()
