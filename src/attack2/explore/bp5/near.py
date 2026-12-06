# near.py: look for an even-K family "next to" the odd-K family: candidate blocks are the odd family's
# blocks evaluated half a step later (K -> K+1), rounded and perturbed by small amounts, keeping slopes.
# usage: python3 near.py fam.json K0 steps R secs [extra] [obj]  (extra=1: add all stretch candidates; obj=1: fewest blocks)
import sys, json, math
from ortools.sat.python import cp_model
from stretch5 import candidates, build_model, block_ok

F = json.load(open(sys.argv[1])); K0 = int(sys.argv[2]); steps = int(sys.argv[3]); R = int(sys.argv[4])
secs = float(sys.argv[5]); extra = int(sys.argv[6]) if len(sys.argv) > 6 else 0
D = F["D"]
Ks, data, allc = candidates(K0, D, steps, 30) if extra else (None, None, None)
if not extra:
    from idx import sets
    Ks = [K0 + i * D for i in range(steps)]
    data = {}
    for K in Ks:
        U, Vo, Do, Ve, De = sets(K)
        data[K] = (set(U), {"o": set(Vo), "e": set(Ve)}, {"o": set(Do), "e": set(De)}, U, {"o": Vo, "e": Ve}, {"o": Do, "e": De})
t = Fraction = None
fam = set()
h = (K0 - F["K0"]) / D
for p, s, v, n, a, b, c in F["blocks"]:
    for a2 in {a, a - 1, a + 1} if R > 2 else {a}:
        for b2 in {b, b - 1, b + 1} if R > 2 else {b}:
            for ds in range(-R, R + 1):
                for dv in range(-R, R + 1):
                    for dn in range(-1, 2):
                        s2 = math.floor(s + a * h) + ds; v2 = math.floor(v + b * h) + dv; n2 = math.floor(n + c * h) + dn
                        for c2 in {c, max(c - 1, 0), c + 1}:
                            if n2 < 1 or a2 < 0 or b2 < 0: continue
                            if all(block_ok(p, s2 + i * a2, v2 + i * b2, n2 + i * c2, *data[K][:3]) for i, K in enumerate(Ks)):
                                fam.add((p, s2, v2, n2, a2, b2, c2))
fam = sorted(fam | (set(allc) if allc else set()))
print("candidates", len(fam), flush=True)
obj = int(sys.argv[7]) if len(sys.argv) > 7 else 0
md, x = build_model(Ks, data, fam, obj)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 4
st = sv.Solve(md); print(K0, D, steps, sv.StatusName(st), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    sol = [f for f, v in zip(fam, x) if sv.Value(v)]
    for f in sorted(sol): print("  ", f)
    json.dump(dict(kind=__import__('os').environ.get('BP5KIND', 'J3'), K0=K0, D=D, steps=steps, blocks=sol), open(f"near_{K0}_{D}_{steps}.json", "w"))
    from prove import certify
    print("certify", certify([tuple(f) for f in sol], K0, D, __import__('os').environ.get('BP5KIND', 'J3')))
