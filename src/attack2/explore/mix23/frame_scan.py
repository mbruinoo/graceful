"""For each m and (E,O) with E+O = least k allowed by the coin bound, compute the hole position u of the
F-permutation in the 'T3 on top, F on top' frame, and whether the R1 (valley) window admits a compact sum set."""
import math, sys
def kopt(m): 
    k=1
    while True:
        for E in range(0,k+1):
            O=k-E
            if E+2*O>k and 2*m*(E+2*O) <= (k-1)*(E+2*O)+E*O and min(E,O)>=0:
                return k
        k+=1
def frame(m,E,O):
    k=E+O; R=E+2*O
    num = R*m + R*(R+1)//2 - k*R - O*(O-1)//2
    if num % O: return None
    j0 = num//O
    u = j0 - m - 1
    if not (0 <= u <= k): return ('u out', u)
    lo, hi = 1 + j0 - E, k + j0 - E   # window for sums S of a perm of [1,O]
    if O % 2: smin, smax = (O+3)//2, (3*O+1)//2
    else: smin, smax = O//2+1, 3*O//2+1
    return (u, lo <= smin and smax <= hi, lo, hi, smin, smax)
if __name__=="__main__":
    for m in range(3, int(sys.argv[1])+1):
        k=kopt(m)
        res=[]
        for E in range(1,k):
            O=k-E
            if 2*m*(E+2*O) <= (k-1)*(E+2*O)+E*O:
                res.append((E,O,frame(m,E,O)))
        print(m,k,[(E,O,f[:2] if isinstance(f,tuple) else f) for E,O,f in res])
