#!/usr/bin/env python3
"""Race several random seeds of a searcher on each tree and keep the first decisive answer.

    python3 tools/race.py [-k 4] BINARY MOVES CAP [extra args...] < instances > results

Why: the searchers are randomised and the time to a build varies by orders of magnitude between seeds (the same
75-vertex tree: 0.02 s with one seed, undecided after 40 s with another).  Running K seeds side by side and stopping
at the first one that finishes is far more reliable than one long run, and uses the idle cores.

For each input line ("tag r u v u v ...") this starts K copies of `BINARY MOVES CAP SEED [extra args]` (SEED = 1..K,
or the list in the SEEDS environment variable), each fed that one line.  The first copy to print "built" or
"exhausted" wins and the others are stopped.  "exhausted" from any seed is final: it means the whole search space was
covered.  If every copy stops at the time cap, the line with the furthest progress is printed.  The winning line is
printed unchanged with " seed=S racers=K" appended, so tools/runsdb.py still reads it.

Only the first racer keeps its stderr (the live view, if LIVE is set); the others run silently.
"""
import sys, os, subprocess, selectors

def main():
    a = sys.argv[1:]; k = os.cpu_count() or 4
    if a and a[0] == "-k": k = int(a[1]); a = a[2:]
    if len(a) < 3: sys.exit(__doc__)
    binary, moves, cap, extra = a[0], a[1], a[2], a[3:]
    seeds = [int(x) for x in os.environ["SEEDS"].split(",")] if os.environ.get("SEEDS") else list(range(1, k + 1))
    quiet = dict(os.environ); quiet.pop("LIVE", None)
    for line in sys.stdin:
        if not line.strip(): continue
        procs = {}; sel = selectors.DefaultSelector()
        for i, s in enumerate(seeds):
            p = subprocess.Popen([binary, moves, cap, str(s)] + extra, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                 stderr=None if i == 0 else subprocess.DEVNULL, env=os.environ if i == 0 else quiet, text=True)
            p.stdin.write(line); p.stdin.close(); procs[p.stdout] = (s, p); sel.register(p.stdout, selectors.EVENT_READ)
        best = None; won = False
        while procs and not won:
            for key, _ in sel.select():
                out = key.fileobj; s, p = procs[out]; res = out.readline()
                if not res: sel.unregister(out); del procs[out]; continue
                f = res.split()
                if len(f) < 9: continue                                  # not a result line (e.g. DUMP detail)
                if f[4] in ("built", "exhausted"): best = (s, res); won = True; break
                if best is None or int(f[8]) > int(best[1].split()[8]): best = (s, res)
        for s, p in procs.values(): p.kill()
        for s, p in procs.values(): p.wait()
        sel.close()
        if best: print(best[1].rstrip("\n") + " seed=%d racers=%d" % (best[0], len(seeds)), flush=True)

if __name__ == "__main__": main()
