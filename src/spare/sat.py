# the instances spare.cpp gave up on, by SAT (solver of src/pairs/big.py, a separate program).
# python3 sat.py families.in spare.out seconds [file of finished trees, so a second run goes on]
import sys, time, collections
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/pairs")
import big
inp = {l.split()[0]: l.split() for l in open(sys.argv[1])}
want = collections.defaultdict(list); no = []
for l in open(sys.argv[2]):
    w = l.split()
    if w[0] in ("OPEN", "NO"): want[w[1]].append(int(w[3][2:]))
import os
log = sys.argv[4] if len(sys.argv) > 4 else None
if log and os.path.exists(log):
    for t in open(log).read().split(): want.pop(t, None)
t0 = time.time(); yes = gave = done = 0
for tag, bs in want.items():
    if time.time() - t0 > float(sys.argv[3]): break            # also checked before each length
    m = int(inp[tag][1]); par = [int(x) for x in inp[tag][2:2+m]]
    kids = [[] for _ in range(m+1)]
    for i, p in enumerate(par, 1): kids[p].append(i)
    def rec(x): return tuple(sorted(rec(y) for y in kids[x]))
    L = big.Lab(rec(0))
    for b in bs:
        if time.time() - t0 > float(sys.argv[3]): log = None; break
        r = L.ask(b=b, secs=20); done += 1
        if r is True: yes += 1
        elif r is False: no.append((tag, b)); print("NO", tag, b, flush=True)
        else: gave += 1; print("STILL OPEN", tag, b, flush=True)
    L.sol.delete()
    if log: print(tag, file=open(log, "a"))
print(f"asked {done} of {sum(map(len, want.values()))}: yes {yes}, no {len(no)}, gave up {gave} [{time.time()-t0:.0f}s]")
