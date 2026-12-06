# pairs.py: print the fibres (b, leaves, shift, images) of a shift string
import sys
def fibres(s):
    sh = [int(v) for v in s.split()]
    P = {}
    for x, t in enumerate(sh, 1): P.setdefault(t, []).append(x)
    return sorted((p[0], p[1:], t) for t, p in P.items())
if __name__ == "__main__":
    for line in sys.stdin:
        J, dt, s = line.split(None, 2)
        print("J", J)
        for b, L, t in fibres(s):
            print(f"  b={b:3d} L={str(L):10s} t={t:4d} img={[b+t]+[l+t for l in L]}")
