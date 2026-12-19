import sys
from peelt import peelable
Lp = int(sys.argv[1]); M = int(sys.argv[2]); k = int(sys.argv[3]) if len(sys.argv) > 3 else None
for b in range(1, M+1):
    for a in range(1, b+1):
        o = peelable(a, b, Lp, k, 30)
        print(a, b, Lp, a+b+Lp+4, [d for d in o if o[d] != "?"], "TIMEOUT %s" % [d for d in o if o[d]=="?"] if "?" in o.values() else "", flush=True)
        with open(f"lines_t_{a}_{b}_{Lp}.txt", "w") as f:
            for d, s in o.items():
                if s != "?": f.write(f"{d} {s}\n")
