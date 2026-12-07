"""Round-robin over all still-missing class blocks of phase 2 (heavy-tailed solve times):
each round tries every missing (e, T) once with a short limit and a new random seed.
usage: python3 roundrobin.py m L1 Lm1 L3 timelimit workers rounds   -> p2_<m>_<e>_rr.json"""
import sys, os, json, glob
from solve5 import solve
import tb5
m = int(sys.argv[1]); L = {1: int(sys.argv[2]), -1: int(sys.argv[3]), 3: int(sys.argv[4])}
TL, W, R = float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
def status(e, T):
    if str(T) in tb5.BASES.get(f"{m}:{e}", {}): return 'found'
    for f in glob.glob(os.path.join(tb5.HERE, f"p2_{m}_{e}*.json")):
        d = json.load(open(f)).get(str(T))
        if d and d['status'] in ('found', 'UNSAT'): return d['status']
    return None
todo = []
for e in (1, -1, 3):
    p = tb5.partner(e)
    for T in range(L[e], 3*L[p] + p - 1):
        if T % 3 != (-e) % 3 or status(e, T): continue
        ep, Tp, s = tb5.source(m, e, T)
        if Tp >= L[ep]: continue
        todo.append((e, T))
REV = os.environ.get('RR_REV') == '1'      # second process: reverse order, own output file, other seeds
if REV: todo.reverse()
SUF = '_rr2' if REV else '_rr'
print("missing:", todo, flush=True)
for rnd in range(R):
    for e, T in list(todo):
        if status(e, T): todo.remove((e, T)); continue      # done by another process meanwhile
        k = tb5.kof(m, e, T)
        r, dt = solve(m, k, splits=[T], time=TL, workers=W, seed=(2000 if REV else 1000) + rnd)
        st = 'found' if isinstance(r, list) else ('UNSAT' if r is None else 'timeout')
        if st == 'found': assert len(r) == k and tb5.check(m, r) and tb5.replay(m, r) and tb5.is_split(r, T)
        if st != 'timeout':
            OUT = os.path.join(tb5.HERE, f"p2_{m}_{e}{SUF}.json")
            try: D = json.load(open(OUT))
            except Exception: D = {}
            D[str(T)] = dict(status=st, k=k, sec=round(dt, 1), limit=TL, workers=W, seed=(2000 if REV else 1000) + rnd, legs=r if st == 'found' else None)
            json.dump(D, open(OUT, 'w')); todo.remove((e, T))
        print(f"round {rnd} {m}:{e}:{T} k {k} {st} {dt:.1f}", flush=True)
    print(f"after round {rnd} missing:", todo, flush=True)
    if not todo: break
