"""Check the explicit CP families (cpfam.py) end to end: build the top blocks via unified.py and
check each with topblock2/check.py and the deal replay. Prints, per m, the k covered explicitly."""
import sys
sys.path.insert(0, "../topblock2")
from check import check
from deal_check import replay
from unified import blocks_from_cp
from cpfam import explicit

M = int(sys.argv[1]) if len(sys.argv) > 1 else 60
for m in range(1, M+1):
    ks = set()
    for s in range(0, m+2):
        sig = explicit(m, s)
        if sig is None: continue
        for k, L in blocks_from_cp(m, s, sig).items():
            assert check(m, k, L) is True and replay(m, L) is True, (m, s, k)
            ks.add(k)
    band = range(2*m+2, 4*m+3)
    print(f"m={m}: explicit k = {sorted(ks)}; missing in 2m+2..4m+2: {[k for k in band if k not in ks]}", flush=True)
