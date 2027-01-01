# Skolem table of 6.1 for all q=(3^k-1)/2, k<=13 (and all q=0,1 mod 4 up to 3000); constants of 6.2, 3.1, 4
import math
def pairs(q):
    s=q//4
    if q%4==0:
        return [(4*s+r-1,8*s-r+1) for r in range(1,2*s+1)]+[(r,4*s-r-1) for r in range(1,s-1)]+[(s+r+1,3*s-r) for r in range(1,s-1)]+[(s-1,3*s),(s,s+1),(2*s,4*s-1),(2*s+1,6*s)]
    return [(4*s+r+1,8*s-r+3) for r in range(1,2*s+1)]+[(r,4*s-r+1) for r in range(1,s+1)]+[(s+r+2,3*s-r+1) for r in range(1,s-1)]+[(s+1,s+2),(2*s+1,6*s+2),(2*s+2,4*s+1)]
def ok(q):
    p=pairs(q); return sorted(x for t in p for x in t)==list(range(1,2*q+1)) and sorted(b-a for a,b in p)==list(range(1,q+1))
qs=[(3**k-1)//2 for k in range(2,14)]
print("q=(3^k-1)/2, k=2..13, table right:",{k+2:ok(q) for k,q in enumerate(qs)})
bad=[q for q in range(8,3001) if q%4<2 and not ok(q)]
print("all q=0,1 mod 4, 8..3000, failures:",bad[:10])
# h and R
for D in (3,4,10,100,10**6):
  for lnN in (40,100,1000,10**5):
    k=int(lnN/math.log(3)); K=40*k*k+2
    if k<8: continue
    u=144000*D**3
    fan=u+k*(2*u+K+3)+(12*D*D+2*k*D*D+2*k+4+1)*(K+3)
    h=160*D*D*k**3+306000*k*D**3
    lam=1e12*D*D*lnN**3+2e15*D**3*lnN
    assert fan<=h, ("height",D,lnN,fan/h)
    assert lam/6000-2.24*h>=1e6*h, ("R",D,lnN,lam/6000/h)
print("height sum <= h and R>=10^6 h: right for the sample")
print("'(ln N)^(3A+2)' against the theorem's own bound:")
for A in (0,0.5,1,1.5,2):
  for lnN in (1e3,1e30):
    D=lnN**A if A else 3
    need=1e12*D*D*lnN**3+2e15*D**3*lnN
    print("  A=",A,"lnN=%g"%lnN,"stretch (lnN)^(3A+2) >= bound:",lnN**(3*A+2)>=need)
