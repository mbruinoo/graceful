import sys, time
from peeld import peelable
M = int(sys.argv[1]); t0 = time.time()
for b in range(1, M+1):
    for a in range(1, b+1):
        o = peelable(a, b, 30)
        ds = [d for d in o if o[d] != "?"]; q = [d for d in o if o[d] == "?"]
        print(a, b, a+b+4, ds, "timeouts" if q else "", q or "", flush=True)
        with open("lines_%d_%d.txt" % (a, b), "w") as f:
            for d in ds: f.write(f"{d} {o[d]}\n")
