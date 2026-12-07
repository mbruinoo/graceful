import re, ast, sys
from ref import *
MM = 300
# Rot3 offsets at c(m)
rot_eq = set(); cnt = 0; maxgap = 0; fails = 0
for m in range(3, MM+1):
    ns = [n for n in range(1, m+1) if 7*n >= 6*m+3]
    for n in ns:
        legs = rot3(m, n); cnt += 1
        if check_block(m, legs): fails += 1
    if 2*ns[0] == cm(m): rot_eq.add(m)
    maxgap = max(maxgap, 2*ns[0]-cm(m))
print("Rot3 m<=300: blocks", cnt, "fails", fails, "offsets at c(m):", len(rot_eq), "max gap", maxgap, "largest", max(rot_eq))
# stored CP-SAT blocks
stored = []
for line in open('../mix23/framescan_opt.out'):
    mt = re.match(r'\s+block (\d+) (\d+) (\d+) (\[.*\])\s*$', line)
    if mt:
        m = int(mt.group(1)); legs = [list(t) for t in ast.literal_eval(mt.group(4))]
        stored.append((m, legs))
print("stored blocks parsed:", len(stored))
good = []
for m, legs in stored:
    assert check_block(m, legs) is None
    try: frame_data(m, legs)
    except AssertionError as e: print("not frame", m); continue
    k = len(legs); O = sum(len(l) == 3 for l in legs); E = k-O
    assert k == cm(m), (m, k, cm(m))
    if E-m <= 2: good.append((m, legs))
print("stored blocks in frame, k=c(m), E-m<=2:", len(good), "distinct m:", len({m for m, _ in good}))
LIM = 20000
orbit = {}   # m -> True
for m, legs in good + [(b[0], b[1]) for b in BASES.values()]:
    mm, ll = m, legs
    if mm >= 1 and mm <= LIM and len(ll) == cm(mm): orbit[mm] = 1
    while True:
        mm, ll = lift(mm, ll)
        if mm > LIM: break
        assert check_block(mm, ll) is None
        assert len(ll) == cm(mm), (m, mm)
        orbit[mm] = 1
allm = set(orbit) | rot_eq
print("offsets with c(m) from explicit families (stored 3..40 + lifts + Rot3), m<=300:", len({x for x in allm if x <= 300}),
      " m<=20000 (Rot3 only counted <=300):", len(allm))
print("without stored catalogue (4 bases + Rot3) m<=300:", len({x for x in (set(orbit) if False else rot_eq)}))
