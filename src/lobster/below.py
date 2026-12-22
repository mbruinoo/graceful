# below.py : one arm each, up to 5 leaves: just below the bound of Theorem 2 (one leaf too few on one node, up to 2 more than needed on the other) no ring exists. Exact.
import two
from math import gcd
from multiprocessing import Pool
def j(a):
    L1,L2=a;g=gcd(L1,L2);A,B=L2//g-1,L1//g-1
    return a,[two.line(k,(L1,L2),4)[0] for k in [(A-1,b) for b in range(B+3)]+[(a,B-1) for a in range(A+3)] if min(k)>=0]
if __name__=='__main__':
    with Pool(4) as P:R=P.map(j,[(a,b) for a in range(1,6) for b in range(a,6)])
    c=[x for _,r in R for x in r];print('below the bound of Theorem 2, arms to 5 leaves:',{x:c.count(x) for x in set(c)})
