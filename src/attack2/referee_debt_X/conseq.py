from fractions import Fraction
from math import isqrt
def violated(k,D):  # inequality k <= 4D+5+sqrt(4(D+1)(2k-1)+4) fails, exact integers
    t=k-4*D-5
    if t<=0: return False
    return t*t > 4*(D+1)*(2*k-1)+4
bad=[]
for k in range(1,2000000):
    Dmax=(k-1)//16   # integers D < k/16
    # claim: D<k/16 impossible, i.e. violated for all D<=Dmax; hardest is Dmax (monotone), check also D=0..Dmax sample
    if k>=1 and not violated(k,Dmax) and Dmax>=0: bad.append(k)
print("k where integer D=ceil(k/16)-1 is NOT excluded:",[b for b in bad if b>=200][-5:], "largest:",max(bad))
print([k for k in range(220,232) if k in bad])
# monotone in D: check violated(k,D) => violated(k,D-1)
print(all((not violated(k,D)) or violated(k,D-1) for k in range(1,400) for D in range(1,k//4+2)))
print("k=225,D=14 violated?",violated(225,14),"k=226,D=14",violated(226,14))
