# dccaff.py: DCC pairing; maximise the number of consecutive class members whose shifts follow a
# per-class slope (t(X_{m+1}) = t(X_m) + alpha_X), the slopes being chosen by the solver.
import sys, json
from ortools.sat.python import cp_model
from chain import solve
from dcc import pairs, classify

SLOPES = (-3, -2, -1, 1, 2, 3)


def extra_aff(store):
    def f(md, a, Pp, J):
        idx = {}
        for i, p in enumerate(Pp):
            c, m = classify(*p)
            if c in "DLS": idx[c, m] = i
        Tf = sorted({t for (_, t) in a})
        obj = []
        for c in "DLS":
            ch = {s: md.NewBoolVar("") for s in SLOPES}
            md.AddExactlyOne(ch.values()); store[c] = ch
            for (cc, m), i in idx.items():
                if cc != c or (c, m + 1) not in idx: continue
                i2 = idx[c, m + 1]
                for s, cs in ch.items():
                    g = md.NewBoolVar("")
                    md.AddImplication(g, cs)
                    # g -> for all t: a[i,t] -> a[i2,t+s]
                    for t in Tf:
                        if (i, t) in a:
                            if (i2, t + s) in a: md.AddBoolOr([g.Not(), a[i, t].Not(), a[i2, t + s]])
                            else: md.AddBoolOr([g.Not(), a[i, t].Not()])
                    obj.append(g)
        md.Maximize(sum(obj))
    return f


if __name__ == "__main__":
    for J in [int(x) for x in sys.argv[1].split(",")]:
        store = {}
        r, dt = solve(J, float(sys.argv[2]), pairs_fn=pairs, extra=extra_aff(store))
        if isinstance(r, str): print(J, r); continue
        rows = {}
        for t, p in r.items():
            if len(p) != 2: continue
            c, m = classify(*p); rows.setdefault(c, []).append((m, t))
        print(J, round(dt, 1))
        for c in "DLS":
            print("  ", c, " ".join(f"{t}" for m, t in sorted(rows.get(c, []))))
        json.dump({str(k): v for k, v in r.items()}, open(f"dccaff_{J}.json", "w"))
