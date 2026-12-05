import sys; sys.dont_write_bytecode=True
from refL import *
for J,p,t in ((3,5,2),(6,10,4)):
    for M in range(1,12):
        assert (p,t) in seams(base(J,M)),(J,M)
print("J=3 seam (5,2), J=6 seam (10,4) ok M<=11")
# 20.3 J=7 formula
def b7(M):
    m=7*M+14; R=lambda a,lo,hi:[a+7*t for t in range(lo,hi+1)]
    return [[m,10,R(6,1,M)],[m-1,11,[12]+R(3,2,M)],[m-2,7,R(8,1,M)],[m-3,5,[3]+R(7,1,M-1)],[m-4,2,R(2,1,M)],[m-5,6,[1]+R(4,2,M)],[m-7,8,[4]+R(5,2,M)]]
for M in range(1,6):
    s=b7(M); print("J=7 formula M",M,is_growth(s),[x for x in seams(s)])
# Theorem A exhaustive-ish
import itertools
tot=0
def multisets(J,top):
    return itertools.combinations_with_replacement(range(1,top+1),J)
lim={3:12,4:7,5:6,6:5,7:5,8:4,9:4,10:3,11:3,12:3,13:3}
for J,top in lim.items():
    cnt=0; skipped=0
    for ms in multisets(J,top):
        ms=list(ms); st=theorem_A(J,ms)
        vals=sorted(set(ms),reverse=True); n=[ms.count(v) for v in vals]
        N=list(itertools.accumulate(n))
        # predicted eligibility by report rule
        if J%2==1: elig= sum(x%2 for x in n)==1 
        else: elig= all(x%2==0 for x in n)
        rangeok = (J==3 or J==6 or (J%4 in (0,1) and J>=4) or (J%4==3 and J>=7)) and min(ms)>=(2 if (J%4==3 and J>=7) else 1)
        pred = elig and rangeok
        if (st is not None)!=pred: print("ELIG MISMATCH",J,ms)
        if st is not None:
            assert is_growth(st),(J,ms)
            # sizes per tree
            assert sorted(len(s[2]) for s in st)==sorted(ms)
            cnt+=1
        else: skipped+=1
    print("J",J,"sizes<=",top,"built&verified",cnt,"ineligible",skipped); tot+=cnt
print("total",tot)
