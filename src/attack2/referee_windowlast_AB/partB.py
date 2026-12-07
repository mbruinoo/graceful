"""Coverage of the window by the named families (repo code) + the reduction (ladder + hole insertion)."""
import sys, os, json; sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); X = os.path.join(H, '..', 'explore')
for d in ('cpsum', 'topblock3', 'window', 'windowodd', 'topblock2'):
    sys.path.insert(0, os.path.join(X, d))
from cpsum import solve as cp_solve
from unified import blocks_from_cp
from construct import rotation, ladder
from even import E_legs
from r3 import R3_legs
from famg import G_legs
sys.path.insert(0, H)
from partA import Q, P
from defcheck import check, is_split
M2 = {int(k): [tuple(x) for x in v] for k, v in json.load(open(os.path.join(H, 'm2_topblock4.json'))).items()}

def window(m, k):
    """returns (family name, legs) for 2m+1 <= k <= 6m+4"""
    assert 2*m+1 <= k <= 6*m+4
    if k == 2*m+1: return 'rotation', rotation(m)
    if k <= 3*m+2:
        s = k-2*m-1; return 'cpsum-lower s=%d' % s, blocks_from_cp(m, s, cp_solve(m, s))[k]
    if k <= 4*m+2:
        s = 4*m+2-k; return 'cpsum-upper s=%d' % s, blocks_from_cp(m, s, cp_solve(m, s))[k]
    if k % 2 == 0: return 'E u=%d' % ((k-4*m-2)//2), E_legs(m, (k-4*m-2)//2)
    if k == 6*m+3: return 'R3', R3_legs(m)
    if k == 6*m+1: return 'Q', Q(m)
    if m >= 3 and k == 6*m-1: return 'P', P(m)
    if m >= 3 and k <= 6*m-3: return 'G v=%d' % ((k-4*m-3)//2), G_legs(m, (k-4*m-3)//2)
    if m == 2: return 'offset2 (topblock4)', M2[k]
    raise ValueError('uncovered', m, k)

def block(m, k):
    """reduction: k >= 6m+5 -> ladder at offset m (split 2m+1) with block(2m+1, k-2m-2) inserted"""
    if k <= 6*m+4: return window(m, k)[1]
    T = 2*m+1; j = k-2*m-2
    assert j >= 2*T+1
    L = ladder(m); assert is_split(L, T)
    hole = block(T, j)
    sh = lambda z: z + 2*j if z > T else z
    return [(sh(u), sh(v)) for u, v in L] + list(hole)

if __name__ == '__main__':
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    bad = []; cnt = 0; names = {}
    for m in range(1, M+1):
        for k in range(2*m+1, 6*m+5):
            name, L = window(m, k); cnt += 1
            r = check(m, k, [tuple(x) for x in L])
            if r: bad.append((m, k, name, r))
            if m <= 4 or k - 2*m in (1, 2) or k in (4*m+2, 4*m+3, 6*m-1, 6*m+1, 6*m+2, 6*m+3, 6*m+4):
                names.setdefault(m, []).append((k, name.split()[0]))
    print("window: %d blocks m=1..%d, failures %s" % (cnt, M, bad[:5]))
    for m in (1, 2, 3, 4, 5, 6): print(m, names[m])
    bad2 = []; cnt2 = 0
    for m in range(1, 9):
        for k in range(2*m+1, 401):
            r = check(m, k, block(m, k)); cnt2 += 1
            if r: bad2.append((m, k, r))
    print("reduction: %d blocks m=1..8, k=2m+1..400, failures %s" % (cnt2, bad2[:5]))
