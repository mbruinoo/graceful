"""Which (m,k) follow from the explicit pieces and the composition rules?
  R0  k = 2m+1 (rotation), k = 2m+2 (ladder)
  R1  ladder wrapper:   j in K(2m+1)  =>  2m+2+j in K(m)
  R2  BD block/wrapper: 4m+2 in K(m);  j in K(3m+1) => 4m+2+j in K(m)
  R3  stacking:         k1 in K(m), k2 in K(m+2k1) => k1+k2 in K(m)
  R4  fattening by K=2h+1 (Theorem 13A, top-block form): k' in K(m') => K k' in K(K m'+h);
      K(0) = all k >= 1 (length-2 rule)  [optional]
"""
import sys
def closure(KMAX, use_fat=True, use_stack=True, use_bd=True):
    inK = {}  # (m,k) -> True
    def get(m, k):
        if m == 0: return use_fat and k >= 1
        return inK.get((m, k), False)
    for k in range(1, KMAX+1):
        for m in range(1, (k-1)//2 + 1):
            ok = k in (2*m+1, 2*m+2)
            if not ok and k - 2*m - 2 >= 1: ok = get(2*m+1, k-2*m-2)
            if not ok and use_bd:
                ok = k == 4*m+2 or (k-4*m-2 >= 1 and get(3*m+1, k-4*m-2))
            if not ok and use_stack:
                for k1 in range(2*m+1, k):
                    if get(m, k1) and get(m+2*k1, k-k1): ok = True; break
            if not ok and use_fat:
                for K in range(3, k+1, 2):
                    if k % K: continue
                    h = (K-1)//2
                    if (m - h) % K == 0 and m - h >= 0 and get((m-h)//K, k//K): ok = True; break
            if ok: inK[(m, k)] = True
    return inK

if __name__ == "__main__":
    KMAX = int(sys.argv[1]); MMAX = int(sys.argv[2])
    flags = sys.argv[3] if len(sys.argv) > 3 else "fsb"
    inK = closure(KMAX, 'f' in flags, 's' in flags, 'b' in flags)
    for m in range(1, MMAX+1):
        miss = [k for k in range(2*m+1, KMAX+1) if (m, k) not in inK]
        print(m, "missing", len(miss), "of", KMAX-2*m, "first:", miss[:25], "last:", miss[-5:])
