import sys, json, time
sys.dont_write_bytecode = True
from framesat import solve
def coin(m,E,O): return 2*m*(E+2*O) <= (E+O-1)*(E+2*O)+E*O
res = {}
mmax = int(sys.argv[1]); T = float(sys.argv[2])
for m in range(int(sys.argv[3]) if len(sys.argv)>3 else 0, mmax+1):
    for v0 in range(0, 4):
        E = m + v0
        for O in range(1, 3*m + 8):
            if not coin(m, E, O): continue
            t = time.time(); st, sol = solve(m, E, O, T)
            res[f"{m},{E},{O}"] = (st, {str(x): v for x, v in sol[0].items()} if sol else None, {str(x): v for x, v in sol[1].items()} if sol else None)
            print(m, E, O, st, round(time.time() - t, 1), flush=True)
json.dump(res, open(f"bases_{mmax}.json", "w"))
