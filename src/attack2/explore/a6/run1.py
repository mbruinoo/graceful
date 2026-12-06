# run1.py J q n T -- one long run of mixed.py's model; saves a core to certs_A6.jsonl if found.
import sys, json, time, mixed
from ortools.sat.python import cp_model
J, q, n, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
t = time.time(); st, sol = mixed.solve(J, q, n, T)
print(J, q, n, st, round(time.time() - t, 1), flush=True)
if sol:
    C = mixed.to_core(J, q, n, sol); print(json.dumps(C))
    with open("certs_A6.jsonl", "a") as f: f.write(json.dumps(C) + "\n")
