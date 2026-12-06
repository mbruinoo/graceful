import itertools
from kk_L3 import *
cnt=mism=0
for alpha in (5,):
    for P in itertools.combinations_with_replacement(range(1,5),alpha):
        sP=sum(P)
        for q1 in range(0,9):
            for q2 in range(0,9):
                for q3 in range(0,9):
                    if q1+q2+q3==0 or q1+q2+q3>7 or sP!=q1+2*q2+3*q3: continue
                    cnt+=1
                    s=skew_exists(P,(q1,q2,q3)); l=L3_exists(P,(q1,q2,q3))
                    if s!=l: mism+=1; print("MISMATCH",P,(q1,q2,q3),s,l)
print("alpha=5 sum-zero cases",cnt,"mismatches",mism)
