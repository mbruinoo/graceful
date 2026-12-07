import sys, time
sys.dont_write_bytecode = True
from exh import search
from ww import valid, split_ok
m = int(sys.argv[1]); cases = []
for e, Ts in [(1, sys.argv[2]), (-1, sys.argv[3]), (3, sys.argv[4])]:
    for T in map(int, filter(None, Ts.split(','))): cases.append((e, T))
for e, T in cases:
    k = T + (e - m)//2; t = time.time(); r = search(m, k, T)
    if r: assert valid(m, r) and split_ok(r, T)
    print(f"m={m} e={e} T={T} k={k}:", 'SAT' if r else 'UNSAT', f"{time.time()-t:.1f}s", flush=True)
