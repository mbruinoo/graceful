"""Check the slide construction against the CP definition (frame.is_cp from topblock3, an
independent checker) for every h <= H and every s it claims: s <= h-1 and n >= p + r,
i.e. 3s >= h-1 (h+1-s even) or 3s >= h+2 (h+1-s odd)."""
import sys
sys.path.insert(0, "../topblock3")
from frame import is_cp
from slide import params, find

H = int(sys.argv[1]); bad = cnt = 0; claimed_ok = True
for h in range(1, H+1):
    for s in range(0, h+2):
        n, q = 2*h+1-s, h+1-s
        if q < 2: continue
        Q, e, r, p = params(q)
        claim = n >= p + r
        assert claim == ((3*s >= h-1) if q % 2 == 0 else (3*s >= h+2)), (h, s)
        if not claim: continue
        how, sig = find(n, q)
        if sig is None: claimed_ok = False; print("NOT BUILT", h, s); continue
        cnt += 1
        if not is_cp(h, s, sig): bad += 1; print("FAIL", h, s, how)
print(f"h<={H}: slide instances {cnt}, failures {bad}, all claimed built: {claimed_ok}")
