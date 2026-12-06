import sys, random
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/pk'); sys.path.insert(0,'/home/user/graceful/src/attack2/explore/a4even')
from chk import *
import pk
ks=[k for k in range(1,6001) if tableT(k)]
print(len(ks),[k for k in ks][:14])
bad=0
for k in ks:
    P=P_of(k)
    if not checkP(k,P): print("P fail",k); bad+=1
    if k<=1500 and P!=pk.pairs(k): print("differs from pk.py",k); bad+=1
print("P checks done, bad",bad)
# which k in 1..80 are not covered
print("uncovered k<=60 (even/odd):",[k for k in range(4,61) if not tableT(k)])
# trees on sample incl. smallest of each class and big
sample=[8,12,14,16,17,18,20,25,26,30,33,41,42,49,50,57,66,73,89,90,105,113,122,201,258,300]
for k in sample:
    if not tableT(k): print("skip",k); continue
    st=core(k,P_of(k))
    for M in (2,3,4,9): verify(2*k,M,st)
print("trees ok",sample)
# negative control
random.seed(1); rej=0
for _ in range(200):
    k=random.choice([8,14,17,18,25,26]); st=core(k,P_of(k)); s=random.choice(st); 
    i=random.randrange(4); key=random.choice(['b2','b4','u1','u3'])
    s2=dict(s); 
    j=random.randrange(len(st)); st2=[dict(x) for x in st]; st2[j][key]+=random.choice([-1,1,2])
    try: verify(2*k,2,st2)
    except AssertionError: rej+=1
print("neg ctl rejected",rej,"/200")
