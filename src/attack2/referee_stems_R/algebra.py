# Exact-rational check of the algebra on a grid (all expressions are polynomials of degree <=4 in a,q,J, so a grid of >=5 values per variable proves identity)
from fractions import Fraction as F
S=lambda lo,hi:F((lo+hi)*(hi-lo+1),2)
bad=0;cnt=0
for a in range(0,9):
  for q in range(0,7):
    for J in range(1,12):
      # even A=2a
      A=2*a; N=A*J; H=a*J*J; Pbot=F(a*(a+1)*J*J,2)
      L=S(1,(a+q)*J)-Pbot
      dn=(S(1,q*J)-L+q*H)/2
      assert dn==F(A*J*(J-1),8),(a,q,J)
      # hole bound even (needs q>=1)
      if q>=1 and a>=1:
        sh=S(1,(a+1)*J-1)-Pbot; wl=(a-1)*J+1
        slack=dn-((J-1)*wl-sh)
        assert slack*8==((12-A)*J-8)*(J-1),(a,q,J,slack)
      # odd A=2a+1
      A=2*a+1;N=A*J;H=J*((a+1)*J-1);Pb=S(1,a*J)
      Pt=(S(0,N-1)+H)/2-Pb
      T=(a+1+q)*J;L=S(0,T-1)-Pt
      dn=(S(1,q*J)-L+q*H)/2
      assert dn==F(A*J*(J-1),8),(a,q,J,dn)
      if q>=1:
        hi=(a+2)*J-2; sh=S(0,hi)-Pt; wl=a*J
        slack=dn-((J-1)*wl-sh)
        assert slack*8==((12-A)*J-8)*(J-1),(a,q,J,slack)
      # layer claim odd A: alternating sum of full layers vs (P)
      lay=sum((-1)**(A-k)*(F((k-1)*J*J)+F(J*(J-1),2)) for k in range(1,A+1))
      assert lay==a*J*J+F(J*(J-1),2)
      assert (lay==J*((a+1)*J-1))==(J==1)
      cnt+=1
print('grid points ok',cnt)
# closed form vs direct sums A<=40,J<=300
for A in range(1,41):
  for J in range(2,301):
    a=A//2
    if A%2==0:
        sh=S(1,(a+1)*J-1)-F(a*(a+1)*J*J,2); wl=(a-1)*J+1
    else:
        H=J*((a+1)*J-1);Pt=(S(0,A*J-1)+H)/2-S(1,a*J);sh=S(0,(a+2)*J-2)-Pt;wl=a*J
    ok=F(A*J*(J-1),8)>=(J-1)*wl-sh
    assert ok==(((12-A)*J-8)*(J-1)>=0),(A,J)
print('closed form matches direct sums, A<=40, J<=300')
for A in (9,10,11,12): print(A,[J for J in range(2,30) if ((12-A)*J-8)*(J-1)>=0][:1])
