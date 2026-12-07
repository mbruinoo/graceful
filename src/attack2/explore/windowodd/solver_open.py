"""Solver blocks (CP-SAT, W3 frame of wg.py) for the open cells k = 6m-1 (m odd) and k = 6m+1.
Each block is checked from the definition with check.py and stored in open_blocks.json.
Usage: python3 solver_open.py M0 M1 T   (time limit T seconds per cell, 1 worker)"""
import sys, json, os
from wg import wg
from check import is_top_block

def legs(m, t, b, gad):
    base = m+t; R = 3*t+6; L = []
    for p, x in b.items():
        L.append((base+p-x, base+p)); L.append((base+R+1-p+x, x))
    for a, bb, s, c in gad: L.append((base+c, base+a))
    return L

if __name__ == '__main__':
    M0, M1, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    fn = 'open_blocks.json'
    store = json.load(open(fn)) if os.path.exists(fn) else {}
    for m in range(M0, M1+1):
        for k in ([6*m-1] if m % 2 else []) + [6*m+1]:
            t = (k-3)//2
            r = wg(m, t, 3, T)
            if isinstance(r, tuple):
                L = legs(m, t, *r); ok, why = is_top_block(m, k, L)
                print(m, k, 'found', ok, why, flush=True)
                if ok: store[f"{m},{k}"] = L
            else: print(m, k, r, flush=True)
            json.dump(store, open(fn, 'w'))
