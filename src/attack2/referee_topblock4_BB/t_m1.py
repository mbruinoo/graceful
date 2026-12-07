import sys
from rec import *
K = int(sys.argv[1]); m = int(sys.argv[2])
bad = []; viaclass = 0
for k in range(2*m + 1, K + 1):
    try: L = build(m, k)
    except Exception as ex: bad.append((k, 'exc', str(ex)[:60])); continue
    if not valid(m, L, k): bad.append((k, 'invalid')); continue
    if k not in direct(m):
        e = [e for e in classes(m) if (k + (m - e)//2) % 3 == (-e) % 3]
        assert len(e) == 1
        T = k + (m - e[0]) // 2
        if not is_split(L, T): bad.append((k, 'split'))
        viaclass += 1
print(f"m={m}, k={2*m+1}..{K}: failures {bad[:20]} ({len(bad)}); blocks via class/recursion {viaclass}")
