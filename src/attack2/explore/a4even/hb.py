# B2 = evens[2,2J-4] + {J-1, 2J-1}; H = odds[J+1,3J-1] minus {2J-1, 2J-1+s} plus {2J-2+s', ...} (3-rotation of reversal)
import sys
sys.path.insert(0, '../a4family')
from leafpair import pair
def sets(J, var):
    B2 = set(range(2, 2*J-3, 2)) | {J-1, 2*J-1}
    odd = set(range(J+1, 3*J, 2))
    if var == 'a': H = odd - {2*J-1, 2*J-5} | {2*J-2, 2*J-4}
    else: H = odd - {2*J+3, 2*J-1} | {2*J, 2*J+2}
    return B2, H
if __name__ == "__main__":
    for J in map(int, sys.argv[1:]):
        out = []
        for var in 'b':
            B2, H = sets(J, var)
            assert not (B2 & H) and sum(H) == 2*J*J and sum(B2) == J*J
            F = sorted(set(range(1, 4*J+1)) - B2 - H)
            r = pair(sorted(H), F, 2, secs=30)
            out.append((var, r if isinstance(r, str) else 'ok'))
        print(J, out, flush=True)
