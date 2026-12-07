"""Feasibility map of GF(m,t,P) for P = [1,a] U comb U [2m+2-a,2m+1]:
comb = t-2a values centred at m+1, step 2.  Prints, per (m,t), the a values that work."""
import sys
from gframe import g1, g2, g3, legs
sys.path.insert(0, "../topblock2")
from check import check
def Pmix(m, t, a):
    c = t - 2*a
    if c < 0: return None
    P = set(range(1, a+1)) | set(range(2*m+2-a, 2*m+2)) | set(range(m+2-c, m+1+c, 2))
    return P if len(P) == t and min(P) >= 1 and max(P) <= 2*m+1 else None
if __name__ == "__main__":
    for m in range(int(sys.argv[1]), int(sys.argv[2])+1):
        out = []
        for t in range(1, 2*m+2):
            ok = []
            for a in range(0, t//2+1):
                P = Pmix(m, t, a)
                if P is None: continue
                r1 = g1(m, t, P)
                if r1 in (None, "?"): continue
                r2 = g2(m, t, P)
                if r2 in (None, "?"): continue
                r3 = g3(m, t, P)
                if r3 in (None, "?"): continue
                assert check(m, 2*m+1+t, legs(m, t, P, r1, r2, r3)) is True
                ok.append(a)
            out.append(f"{t}:{','.join(map(str, ok)) if ok else '-'}")
        print("m", m, " ".join(out), flush=True)
