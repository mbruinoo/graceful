"""k = 6m+3: fattening (width K = 2m+1) of the offset-0 block with three sum legs
1 -> 2 (inner 3), 2 -> 4 (inner 6), 4 -> 1 (inner 5).  Pairing inside a pair of blocks:
the rotation phi of [-m, m] with i + phi(i) a permutation of [-m, m]."""
from core import check

def phi(m):
    # rotation on c = i+m+1 in [1, 2m+1]: c -> c+m+1 (c <= m), c-m (c > m)
    out = {}
    for c in range(1, 2*m+2):
        out[c-m-1] = (c+m+1 if c <= m else c-m) - m - 1
    return out

def R3_legs(m):
    K = 2*m+1; f = phi(m); legs = []
    for i in range(-m, m+1):
        legs.append((3*K + i + f[i], K + i))      # outer K+i,  d 2K+f(i)
        legs.append((6*K + i + f[i], 2*K + i))    # outer 2K+i, d 4K+f(i)
        legs.append((5*K + i + f[i], 4*K + i))    # outer 4K+i, d K+f(i)
    return legs

if __name__ == '__main__':
    import sys
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    bad = [m for m in range(1, M+1) if not check(m, 6*m+3, R3_legs(m))]
    print(f"R3 (k = 6m+3): checked m = 1..{M}, failures: {bad}")
