import sys; sys.dont_write_bytecode=True
from refL import *
# 1. bases + seam + U0
bad=0; cnt=0
Js=[3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,23,24,25,27,28,29,31]
for J in Js+list(range(32,81)):
    if J%4==2 and J!=6: continue
    for M in range(1,8):
        if J%4==3 and J>=7 and M<2: continue
        st=base(J,M)
        ok=is_growth(st)
        sm=seams(st)
        hubs=sorted(s[1]-J for s in st)
        if not ok or (2*J,J) not in sm or hubs!=interval(J):
            print("BASE FAIL",J,M,ok,(2*J,J) in sm,hubs[:5]); bad+=1
        # first leaves/ edges within [0,2J]
        for p,tau in sm:
            q=sum(1 for s in st if s[0]<=p)
            if J-q!=p-tau: print("U0 FAIL",J,M,p,tau,q); bad+=1
            cnt+=1
print("bases done bad",bad,"seams checked",cnt)
# J=7 with 20.3 formula: seam?
st=[[21,10,[6+7*t for t in range(1,2)]]]
# U3 bijection
for r in range(0,400):
    for sh in (interval(2*r+1), interval(2*r) if r>0 else []):
        if not sh: continue
        sg,pp=U3(sh); k=len(sh)
        assert sorted(sg)==list(range(1,k+1)) and sorted(pp)==list(range(1,k+1))
        assert all(b-a==t for a,b,t in zip(sg,pp,sh))
print("U3 ok r<400")
